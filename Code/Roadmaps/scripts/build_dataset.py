#!/usr/bin/env python3
"""Build the reconciled roadmap dataset.

Canonical set (matches the live site's categories):
    31 role + 62 skill + 5 best-practice = 98 tracks

Inputs:
    roadmap_graphs.json          - 98 archive tracks with nodes/edges/layout
    best_practice_graphs.json    - 5 raw best-practice API responses
    track_types.json             - category per archive track (role/skill)
    embedded_checklists.json     - checklist items omitted by older graph snapshots

Output:
    roadmap_dataset.json

Also records:
    - 4 beginner variants (kept, but marked `is_variant`)
    - 1 duplicate alias (`r` -> `r-programming`)
"""

import json
from datetime import datetime, timezone
from pathlib import Path

from fetch_roadmap_graphs import CONTENT_NODE_TYPES, node_record

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data"

VARIANTS = {
    "backend-beginner": "backend",
    "devops-beginner": "devops",
    "frontend-beginner": "frontend",
    "git-github-beginner": "git-github",
}

# Archive name -> canonical archive name that should be kept.
ALIASES = {
    "r": "r-programming",
}

BEST_PRACTICE_SLUGS = [
    "aws-best-practices",
    "api-security-best-practices",
    "backend-performance-best-practices",
    "frontend-performance-best-practices",
    "code-review-best-practices",
]


def graph_edges(raw):
    node_by_id = {node.get("id"): node for node in (raw.get("nodes") or [])}
    edges = []
    for edge in raw.get("edges") or []:
        data = edge.get("data") or {}
        source = edge.get("source")
        target = edge.get("target")
        edges.append(
            {
                "id": edge.get("id"),
                "source": source,
                "target": target,
                "source_label": (node_by_id.get(source) or {}).get("data", {}).get("label"),
                "target_label": (node_by_id.get(target) or {}).get("data", {}).get("label"),
                "style": data.get("edgeStyle"),
            }
        )
    return edges


def build_best_practice(slug, raw):
    nodes = [node_record(node) for node in (raw.get("nodes") or [])]
    edges = graph_edges(raw)

    groups = [node for node in nodes if node.get("type") == "checklist"]
    items = [item for group in groups for item in group.get("checklists", [])]

    content_ids = {node["id"] for node in groups}
    content_edges = [
        edge for edge in edges if edge["source"] in content_ids and edge["target"] in content_ids
    ]

    title = raw.get("title") or {}
    if isinstance(title, dict):
        title = title.get("page") or title.get("card") or slug

    return {
        "track": slug,
        "graph_slug": slug,
        "title": title,
        "type": "best-practice",
        "is_variant": False,
        "variant_of": None,
        "dimensions": raw.get("dimensions"),
        "stats": {
            "graph_nodes": len(nodes),
            "graph_edges": len(edges),
            "content_nodes": len(groups),
            "content_edges": len(content_edges),
            "checklist_groups": len(groups),
            "checklist_items": len(items),
        },
        "nodes": nodes,
        "edges": edges,
    }


def restore_checklist_content(entry, saved_checklists):
    for node in entry["nodes"]:
        node["is_content"] = node["type"] in CONTENT_NODE_TYPES
        if node["type"] == "checklist" and node["id"] in saved_checklists:
            node.setdefault("checklists", saved_checklists[node["id"]])

    content_ids = {node["id"] for node in entry["nodes"] if node["is_content"]}
    content_edges = [
        edge for edge in entry["edges"]
        if edge["source"] in content_ids and edge["target"] in content_ids
    ]
    entry["stats"].update(
        content_nodes=len(content_ids),
        content_edges=len(content_edges),
        solid_content_edges=sum(edge["style"] == "solid" for edge in content_edges),
    )


def main():
    graphs = json.loads((BASE / "roadmap_graphs.json").read_text(encoding="utf-8"))
    best_practice = json.loads((BASE / "best_practice_graphs.json").read_text(encoding="utf-8"))
    type_rows = json.loads((BASE / "track_types.json").read_text(encoding="utf-8"))
    checklist_cache = BASE / "embedded_checklists.json"
    saved_checklists = {}
    if checklist_cache.exists():
        saved_checklists = json.loads(checklist_cache.read_text(encoding="utf-8"))["tracks"]

    type_by_track = {row[0]: row[2] for row in type_rows}
    graph_slug_by_track = {row[0]: row[1] for row in type_rows}

    tracks = []
    skipped_aliases = {}

    for entry in graphs["tracks"]:
        name = entry["track"]

        if name in ALIASES:
            skipped_aliases[name] = ALIASES[name]
            continue

        variant_of = VARIANTS.get(name)
        restore_checklist_content(entry, saved_checklists.get(name, {}))
        track = {
            "track": name,
            "graph_slug": graph_slug_by_track.get(name, entry.get("graph_slug", name)),
            "title": entry.get("title"),
            "type": type_by_track.get(name),
            "is_variant": variant_of is not None,
            "variant_of": variant_of,
            "dimensions": entry.get("dimensions"),
            "stats": entry.get("stats", {}),
            "nodes": entry.get("nodes", []),
            "edges": entry.get("edges", []),
        }
        tracks.append(track)

    for slug in BEST_PRACTICE_SLUGS:
        raw = best_practice.get(slug)
        if raw is None:
            raise SystemExit(f"missing cached best-practice graph: {slug}")
        tracks.append(build_best_practice(slug, raw))

    order = {"role": 0, "skill": 1, "best-practice": 2}
    tracks.sort(key=lambda t: (order.get(t["type"], 9), t["is_variant"], t["track"]))

    canonical = [t for t in tracks if not t["is_variant"]]
    counts = {
        "role": sum(1 for t in canonical if t["type"] == "role"),
        "skill": sum(1 for t in canonical if t["type"] == "skill"),
        "best-practice": sum(1 for t in canonical if t["type"] == "best-practice"),
        "canonical_total": len(canonical),
        "variants": sum(1 for t in tracks if t["is_variant"]),
        "entries_total": len(tracks),
    }

    output = {
        "source": "roadmap.sh /api/v1-official-roadmap/<slug>",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "counts": counts,
        "aliases": skipped_aliases,
        "variants": VARIANTS,
        "tracks": tracks,
    }

    out_path = BASE / "roadmap_dataset.json"
    out_path.write_text(json.dumps(output, ensure_ascii=False, indent=1), encoding="utf-8")

    print(json.dumps(counts, indent=2))
    print("aliases:", skipped_aliases)
    print("written:", out_path.name, f"({out_path.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
