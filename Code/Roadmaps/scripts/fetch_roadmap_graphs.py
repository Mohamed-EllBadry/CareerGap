#!/usr/bin/env python3
"""Fetch roadmap.sh graph data (nodes + edges) for every track in extracted_roadmaps.json.

Why this exists
---------------
roadmaps.zip / extracted_roadmaps.json contain topic *content* (nodes) but no
ordering. The ordering (edges) + layout (positions) live in roadmap.sh's own
API, which their public sync scripts also use:

    https://roadmap.sh/api/v1-official-roadmap/<slug>

That endpoint returns plain JSON with `nodes` and `edges`. Every content file's
ID (the hash after `@` in `topic@<id>.md`) matches a graph node `id`, so the
graph joins cleanly to extracted_roadmaps.json.

Output: roadmap_graphs.json (one entry per track, nodes + edges + stats).
No third-party dependencies required.
"""

import json
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INPUT_FILE = DATA_DIR / "extracted_roadmaps.json"
OUTPUT_FILE = DATA_DIR / "roadmap_graphs.json"

API = "https://roadmap.sh/api/v1-official-roadmap/"
USER_AGENT = "roadmap-graph-research/1.0 (+personal project; contact: local)"

# Archive track name -> live site slug.
# - "r": the site slug is "r-programming"
# - "cursor": https://roadmap.sh/cursor redirects to https://roadmap.sh/grok-build
SLUG_OVERRIDES = {
    "r": "r-programming",
    "cursor": "grok-build",
}

# Node types that carry actual learning content. Everything else is structural
# (section headers, legends, buttons, decorative connectors, ...).
CONTENT_NODE_TYPES = {"topic", "subtopic", "todo", "checklist"}

MAX_WORKERS = 4
TIMEOUT_SECONDS = 45


def fetch_json(url, attempts=3):
    last_error = None

    for attempt in range(1, attempts + 1):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
            if error.code in (404, 410):
                break
            time.sleep(1.5 * attempt)
        except Exception as error:  # noqa: BLE001 - report and retry
            last_error = f"{type(error).__name__}: {error}"
            time.sleep(1.5 * attempt)

    raise RuntimeError(f"GET {url} failed after {attempts} attempts ({last_error})")


def node_record(node):
    data = node.get("data") or {}
    legend = data.get("legend") or {}
    position = node.get("position") or {}

    record = {
        "id": node.get("id"),
        "type": node.get("type"),
        "label": data.get("label"),
        "position": {"x": position.get("x"), "y": position.get("y")},
        "size": {"width": node.get("width"), "height": node.get("height")},
        "legend": legend.get("label"),
        "legend_color": legend.get("color"),
        "href": data.get("href"),
        "old_id": data.get("oldId"),
        "is_content": node.get("type") in CONTENT_NODE_TYPES,
    }
    if "checklists" in data:
        record["checklists"] = [
            {"id": item.get("id"), "label": item.get("label")}
            for item in (data["checklists"] or [])
        ]
    return record


def build_track(track):
    archive_name = track["track"]
    graph_slug = SLUG_OVERRIDES.get(archive_name, archive_name)

    raw = fetch_json(API + graph_slug)

    nodes = [node_record(node) for node in (raw.get("nodes") or [])]
    node_by_id = {node["id"]: node for node in nodes}

    edges = []
    for edge in raw.get("edges") or []:
        edge_data = edge.get("data") or {}
        edges.append(
            {
                "id": edge.get("id"),
                "source": edge.get("source"),
                "target": edge.get("target"),
                "source_label": (node_by_id.get(edge.get("source")) or {}).get("label"),
                "target_label": (node_by_id.get(edge.get("target")) or {}).get("label"),
                "style": edge_data.get("edgeStyle"),
            }
        )

    items = [item for item in track["items"] if item.get("id")]
    items_by_id = {item["id"]: item for item in items}

    matched = 0
    for node in nodes:
        item = items_by_id.get(node["id"])
        node["item_found"] = item is not None
        if item is not None:
            matched += 1
            node["item_slug"] = item.get("slug")
            node["item_title"] = item.get("title")

    title = raw.get("title") or {}
    if isinstance(title, dict):
        title = title.get("page") or title.get("card") or graph_slug

    content_nodes = [node for node in nodes if node["is_content"]]
    content_ids = {node["id"] for node in content_nodes}
    content_edges = [
        edge
        for edge in edges
        if edge["source"] in content_ids and edge["target"] in content_ids
    ]
    solid_edges = [edge for edge in content_edges if edge["style"] == "solid"]

    return {
        "track": archive_name,
        "graph_slug": graph_slug,
        "title": title,
        "dimensions": raw.get("dimensions"),
        "stats": {
            "graph_nodes": len(nodes),
            "graph_edges": len(edges),
            "content_nodes": len(content_nodes),
            "content_edges": len(content_edges),
            "solid_content_edges": len(solid_edges),
            "items_with_id": len(items),
            "items_matched_to_graph": matched,
        },
        "nodes": nodes,
        "edges": edges,
    }


def main():
    all_tracks = json.loads(INPUT_FILE.read_text(encoding="utf-8"))["tracks"]

    results = []
    failures = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(build_track, track): track for track in all_tracks}
        for future in futures:
            track = futures[future]
            try:
                results.append(future.result())
                print(f"  ok  {track['track']}")
            except Exception as error:  # noqa: BLE001 - keep going
                failures.append({"track": track["track"], "error": str(error)})
                print(f"  FAIL {track['track']}: {error}")

    results.sort(key=lambda entry: entry["track"])

    output = {
        "source": API + "<slug>",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_tracks": len(results),
        "failed_tracks": failures,
        "totals": {
            "graph_nodes": sum(entry["stats"]["graph_nodes"] for entry in results),
            "graph_edges": sum(entry["stats"]["graph_edges"] for entry in results),
            "content_nodes": sum(entry["stats"]["content_nodes"] for entry in results),
            "content_edges": sum(entry["stats"]["content_edges"] for entry in results),
            "items_matched_to_graph": sum(
                entry["stats"]["items_matched_to_graph"] for entry in results
            ),
        },
        "tracks": results,
    }

    OUTPUT_FILE.write_text(
        json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print()
    print(f"Tracks written: {len(results)}  (failed: {len(failures)})")
    print(f"Graph nodes: {output['totals']['graph_nodes']}")
    print(f"Graph edges: {output['totals']['graph_edges']}")
    print(
        "Items matched to graph: "
        f"{output['totals']['items_matched_to_graph']}"
    )
    print(f"Output file: {OUTPUT_FILE.name}")

    if failures:
        print("\nFailures:")
        for failure in failures:
            print(f"  {failure['track']}: {failure['error']}")


if __name__ == "__main__":
    main()
