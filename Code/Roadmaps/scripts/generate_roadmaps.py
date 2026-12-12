#!/usr/bin/env python3
"""Generate ordered roadmap drafts for every track in roadmap_dataset.json.

What it does
------------
- role / skill tracks: solid arrows first, then vertical layout. Labeled side
  branches, background boxes, and checklists are kept alongside the main path.
- best-practice tracks: priority groups become checklist sections, with no
  forced order.

Outputs
-------
generated/
    ordered_roadmaps.json     machine-readable order for the platform
    INDEX.md                  one-line summary of every track
    EXCEPTIONS.md             tracks that need a human look
    md/<track>.md             readable draft for each track

Run:
    python3 generate_roadmaps.py
"""

from __future__ import annotations

import heapq
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
OUT = BASE / "generated"
MD = OUT / "md"

DATASET = DATA / "roadmap_dataset.json"
EXTRACTED = DATA / "extracted_roadmaps.json"
REVIEWED_LAYOUT = DATA / "reviewed_layout.json"
SECTION_FIELDS = ("stages", "branches", "background", "checklists")


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def clean(value) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def truncate(value: str, limit: int = 220) -> str:
    value = clean(value)
    if len(value) <= limit:
        return value
    return value[: limit - 1].rstrip() + "…"


def safe_filename(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "-", name).strip("-") or "track"


def node_label(node: dict) -> str:
    return clean(node.get("label")) or clean(node.get("id"))


def looks_like_heading(text: str) -> bool:
    """Separate real section headings from notes/sentences on the canvas."""
    lower = clean(text).lower()
    note_starts = (
        "just ",
        "at this point",
        "continue learning",
        "find the detailed",
        "roadmap was made",
        "checkout",
        "pick these",
        "pick this",
        "order not strict",
        "learn anytime",
    )
    if any(lower.startswith(prefix) for prefix in note_starts):
        return False
    return len(lower) <= 40


def edge_style(edge: dict) -> str:
    return clean(edge.get("style")) or "unknown"


def is_content(node: dict) -> bool:
    return bool(node.get("is_content"))


# ---------------------------------------------------------------------------
# content enrichment
# ---------------------------------------------------------------------------

def load_items() -> dict[str, dict[str, dict]]:
    """track -> item id -> extracted item."""
    raw = json.loads(EXTRACTED.read_text(encoding="utf-8"))
    result: dict[str, dict[str, dict]] = {}
    for track in raw.get("tracks", []):
        name = track.get("track")
        by_id = {}
        for item in track.get("items", []):
            item_id = item.get("id")
            if item_id:
                by_id[item_id] = item
        result[name] = by_id
    return result


def enrich(node: dict, items: dict[str, dict]) -> dict:
    item = items.get(node.get("id") or "") or {}
    title = clean(item.get("title")) or node_label(node)
    return {
        "id": node.get("id"),
        "label": node_label(node),
        "title": title,
        "type": node.get("type"),
        "legend": clean(node.get("legend")) or None,
        "slug": item.get("slug"),
        "description": clean(item.get("description")),
        "resources": item.get("resources") or [],
    }


# ---------------------------------------------------------------------------
# topic graph helpers
# ---------------------------------------------------------------------------

def break_cycles(edges: dict[tuple[str, str], list[str]]) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """Keep direct arrows before considering paths through structural boxes."""
    adjacency = defaultdict(list)
    kept: list[tuple[str, str]] = []
    dropped: list[tuple[str, str]] = []
    for source, target in sorted(edges, key=lambda pair: (bool(edges[pair]), pair)):
        # The new link would create a cycle if the target can reach the source.
        pending = [target]
        visited = {target}
        while pending and source not in visited:
            for neighbor in adjacency[pending.pop()]:
                if neighbor not in visited:
                    pending.append(neighbor)
                    visited.add(neighbor)

        if source in visited:
            dropped.append((source, target))
        else:
            adjacency[source].append(target)
            kept.append((source, target))
    return kept, dropped


def topological_order(nodes: set[str], edges: list[tuple[str, str]], by_id: dict[str, dict]) -> list[str]:
    adjacency = defaultdict(list)
    indegree = {node: 0 for node in nodes}
    for source, target in edges:
        if source in nodes and target in nodes:
            adjacency[source].append(target)
            indegree[target] += 1

    def key(node: str):
        position = by_id[node].get("position") or {}
        return (
            float(position.get("y") or 0),
            float(position.get("x") or 0),
            node_label(by_id[node]).lower(),
        )

    heap = [(key(node), node) for node, degree in indegree.items() if degree == 0]
    heapq.heapify(heap)
    result = []
    seen = set()
    while heap:
        _, node = heapq.heappop(heap)
        if node in seen:
            continue
        seen.add(node)
        result.append(node)
        for target in adjacency.get(node, []):
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(heap, (key(target), target))

    # Cycle fallback: append whatever is left, still by layout.
    leftover = sorted((node for node in nodes if node not in seen), key=key)
    result.extend(leftover)
    return result


# ---------------------------------------------------------------------------
# role / skill ordering
# ---------------------------------------------------------------------------

def pos(node: dict) -> tuple[float, float]:
    position = node.get("position") or {}
    return float(position.get("x") or 0), float(position.get("y") or 0)


def solid_bridges(nodes: dict, edges: list[dict], lessons: set[str]) -> dict[tuple[str, str], list[str]]:
    """Follow solid paths through boxes with one clear entry and exit.

    Headings with several inputs or outputs can organize a whole section. They
    don't establish a sequence between every pair of lessons they touch.
    """
    incoming = defaultdict(set)
    outgoing = defaultdict(set)
    for edge in edges:
        source, target = edge["source"], edge["target"]
        if edge_style(edge) == "solid" and source != target and source in nodes and target in nodes:
            incoming[target].add(source)
            outgoing[source].add(target)

    connectors = {
        key for key, node in nodes.items()
        if node["type"] in ("label", "paragraph", "section", "vertical", "horizontal")
        and len(incoming[key]) == len(outgoing[key]) == 1
    }
    bridges = {}
    for source in sorted(lessons):
        for start in sorted(outgoing[source] & connectors):
            target = start
            via = []
            while target in connectors and target not in via:
                via.append(target)
                target = next(iter(outgoing[target]))
            if target in lessons and target != source and target not in outgoing[source]:
                bridges.setdefault((source, target), via)
    return bridges


def split_side_branches(stages, solid_links, routes, nodes, items):
    """Set apart a labeled terminal fork beside a continuing main path."""
    stage_by_id = {stage["id"]: stage for stage in stages}
    next_stages = defaultdict(list)
    incoming = Counter()
    for source, target in solid_links:
        next_stages[source].append(target)
        incoming[target] += 1

    branches = []
    side_ids = set()
    for source, target in solid_links:
        via = routes[source, target]
        if not via or next_stages[target] or incoming[target] != 1:
            continue

        source_x = pos(nodes[source])[0]
        target_x = pos(nodes[target])[0]
        distance = abs(source_x - target_x)
        if distance <= 180 or not any(
            not routes[source, continuation]
            and abs(pos(nodes[continuation])[0] - source_x) < distance / 2
            for continuation in next_stages[source]
        ):
            continue

        for key in via:
            heading = nodes[key]
            label = clean(heading.get("label"))
            if label and looks_like_heading(label) and abs(pos(heading)[0] - target_x) < 180:
                branch = enrich(heading, items)
                branch.update(type="branch", after_stage_id=source, children=[stage_by_id[target]])
                branches.append(branch)
                side_ids.add(target)
                break

    return [stage for stage in stages if stage["id"] not in side_ids], branches


def heading_nodes(nodes: list[dict], kinds: tuple[str, ...]) -> list[dict]:
    result = []
    for node in nodes:
        if is_content(node) or node.get("type") not in kinds:
            continue
        text = clean(node.get("label"))
        if text and looks_like_heading(text):
            result.append(node)
    return result


def order_by_headings(
    track: dict,
    items: dict[str, dict],
    nodes: list[dict],
    content: list[dict],
    subtopics: list[dict],
) -> dict:
    """Fallback for pages whose sections are canvas labels, not topic boxes.

    Some roadmaps (e.g. engineering-manager) have one real topic box and dozens
    of cards under written section headings. This groups cards under the nearest
    written heading instead of dumping everything into background.
    """
    sections = heading_nodes(nodes, ("paragraph",))
    cards = heading_nodes(nodes, ("label", "section"))
    if len(sections) < 3:
        sections, cards = cards, []

    if not sections:
        return {"stages": [], "background": [], "exceptions": [], "ordering": {"method": "no_headings"}}

    section_items = defaultdict(list)
    card_items: dict[str, list[dict]] = defaultdict(list)
    card_section: dict[str, str] = {}
    direct_items = defaultdict(list)
    topic_lead = [n for n in content if n.get("type") == "topic"]

    section_positions = {n.get("id"): pos(n) for n in sections}
    card_positions = {n.get("id"): pos(n) for n in cards}

    def nearest(headings: list[dict], sx: float, sy: float):
        best = None
        for heading in headings:
            hx, hy = pos(heading)
            score = (abs(sx - hx) + 0.5 * abs(sy - hy))
            if best is None or score < best[0]:
                best = (score, heading.get("id"))
        return best

    def section_for(y: float) -> str:
        # Sections stack vertically, so a card belongs to the nearest section
        # above it, not the side-nearest one.
        above = [n for n in sections if pos(n)[1] <= y]
        if above:
            return max(above, key=lambda n: pos(n)[1]).get("id")
        return min(sections, key=lambda n: pos(n)[1]).get("id")

    for card in cards:
        cx, cy = card_positions[card.get("id")]
        section_id = section_for(cy)
        card_section[card.get("id")] = section_id
        section_items[section_id].append(card)

    lead_stage = []
    for sub in subtopics:
        sx, sy = pos(sub)
        # Boxes sitting on the opening topic row belong to that topic.
        if topic_lead and sy < min(pos(s)[1] for s in sections) - 40:
            enriched = enrich(sub, items)
            enriched["parent_link"] = "layout"
            lead_stage.append((sy, sx, enriched))
            continue

        best_card = nearest(cards, sx, sy)
        best_section = nearest(sections, sx, sy)
        card_score = best_card[0] if best_card else float("inf")
        section_score = best_section[0] if best_section else float("inf")
        if best_card and card_score <= section_score:
            enriched = enrich(sub, items)
            enriched["parent_link"] = "layout"
            card_items[best_card[1]].append((sy, sx, enriched))
        else:
            enriched = enrich(sub, items)
            enriched["parent_link"] = "layout"
            direct_items[best_section[1]].append((sy, sx, enriched))

    stages = []
    if lead_stage:
        lead_stage.sort(key=lambda row: (row[0], row[1]))
        topic = topic_lead[0]
        enriched = enrich(topic, items)
        enriched["children"] = [row[2] for row in lead_stage]
        stages.append(enriched)

    for section in sorted(sections, key=lambda n: (pos(n)[1], pos(n)[0])):
        section_id = section.get("id")
        enriched = enrich(section, items)
        children = []
        for card in sorted(section_items[section_id], key=lambda n: (pos(n)[1], pos(n)[0])):
            card_data = enrich(card, items)
            card_data["children"] = [
                row[2] for row in sorted(card_items[card.get("id")], key=lambda r: (r[0], r[1]))
            ]
            children.append(card_data)
        children.extend(row[2] for row in sorted(direct_items[section_id], key=lambda r: (r[0], r[1])))
        enriched["children"] = children
        stages.append(enriched)

    exceptions = ["layout-only page: staged by written section headings and cards"]
    return {
        "stages": stages,
        "background": [],
        "exceptions": exceptions,
        "ordering": {
            "method": "heading_cards_layout",
            "topic_edges": 0,
            "cycles_broken": [],
            "sections": len(sections),
            "cards": len(cards),
        },
    }


def order_role_or_skill(track: dict, items: dict[str, dict]) -> dict:
    nodes = track.get("nodes") or []
    edges = track.get("edges") or []
    content = [node for node in nodes if is_content(node) and node["type"] in ("topic", "subtopic")]
    by_id = {node.get("id"): node for node in content}
    topic_nodes = [node for node in content if node.get("type") == "topic"]
    if not topic_nodes:
        topic_nodes = list(content)
    topic_ids = {node.get("id") for node in topic_nodes}
    subtopics = [node for node in content if node.get("id") not in topic_ids]

    # Pages like engineering-manager have almost no topic boxes; their sections
    # are written headings on the canvas. Use those headings as stages.
    if len(topic_nodes) <= 2 and len(subtopics) >= 20:
        heading_result = order_by_headings(track, items, nodes, content, subtopics)
        if heading_result["stages"]:
            return heading_result

    exceptions: list[str] = []
    if not content:
        return {
            "stages": [],
            "background": [],
            "exceptions": ["no content nodes"],
            "ordering": {"method": "empty", "topic_edges": 0, "cycles_broken": []},
        }

    # Lesson arrows can connect directly or through a single route across a heading.
    graph_nodes = {node["id"]: node for node in nodes}
    bridges = solid_bridges(graph_nodes, edges, set(by_id))
    content_edges = []
    for edge in edges:
        source, target = edge.get("source"), edge.get("target")
        if source in by_id and target in by_id:
            content_edges.append((source, target, edge_style(edge)))
    content_edges.extend((source, target, "solid") for source, target in bridges)

    # Parent topic for every subtopic.
    parent_topic: dict[str, str] = {}
    parent_link: dict[str, str] = {}
    for sub in subtopics:
        sub_id = sub.get("id")
        direct = [
            (source, style)
            for source, target, style in content_edges
            if target == sub_id and source in topic_ids
        ]
        if not direct:
            # An edge from another subtopic can still point at a known topic.
            direct = [
                (parent_topic[source], style)
                for source, target, style in content_edges
                if target == sub_id and source in parent_topic
            ]
        if direct:
            source, style = min(direct, key=lambda link: link[1] != "solid")
            parent_topic[sub_id] = source
            parent_link[sub_id] = style
            continue

        # No arrow: choose the nearest topic, preferring one above the box.
        sub_pos = sub.get("position") or {}
        sx = float(sub_pos.get("x") or 0)
        sy = float(sub_pos.get("y") or 0)
        candidates = []
        for topic in topic_nodes:
            topic_pos = topic.get("position") or {}
            tx = float(topic_pos.get("x") or 0)
            ty = float(topic_pos.get("y") or 0)
            dx, dy = abs(sx - tx), abs(sy - ty)
            if dy > 350:
                continue
            below_penalty = 150 if ty > sy else 0
            score = dx + 0.20 * dy + below_penalty
            candidates.append((score, dx, dy, tx, ty, topic.get("id")))

        if not candidates:
            parent_link[sub_id] = "background"
            continue

        candidates.sort()
        score, dx, dy, tx, ty, topic_id = candidates[0]

        # Is there a nearby section heading? If yes, this box is probably in
        # a side lane, not under the nearest main topic.
        nearby_heading = False
        for label in nodes:
            if is_content(label) or label.get("type") not in ("label", "section"):
                continue
            text = clean(label.get("label"))
            if not text or not looks_like_heading(text):
                continue
            lpos = label.get("position") or {}
            lx = float(lpos.get("x") or 0)
            ly = float(lpos.get("y") or 0)
            if abs(sx - lx) <= 250 and abs(sy - ly) <= 250:
                nearby_heading = True
                break

        attach = False
        if nearby_heading and (dx > 150 or dy > 150):
            # A nearby heading wins over a distant "nearest" topic.
            attach = False
        elif dx <= 250:
            attach = True
        elif dy <= 80 and dx <= 600:
            attach = True
        elif ty > sy and dx <= 150 and dy <= 150:
            attach = True

        if attach:
            parent_topic[sub_id] = topic_id
            parent_link[sub_id] = "layout"
        else:
            parent_link[sub_id] = "background"

    background_ids: set[str] = {
        sub.get("id") for sub in subtopics
        if parent_link.get(sub.get("id")) == "background"
    }

    # Give background boxes a readable group name from nearby section labels.
    background_group: dict[str, str] = {}
    label_nodes = [
        node for node in nodes
        if not is_content(node)
        and node.get("type") in ("label", "section")
        and clean(node.get("label"))
    ]
    for sub in subtopics:
        sub_id = sub.get("id")
        if sub_id not in background_ids:
            continue
        pos = sub.get("position") or {}
        sx = float(pos.get("x") or 0)
        sy = float(pos.get("y") or 0)
        best = None
        for label in label_nodes:
            lpos = label.get("position") or {}
            lx = float(lpos.get("x") or 0)
            ly = float(lpos.get("y") or 0)
            dx, dy = abs(sx - lx), abs(sy - ly)
            if dx > 400 or dy > 450:
                continue
            score = dx + 0.4 * dy
            if best is None or score < best[0]:
                best = (score, node_label(label))
        if best:
            background_group[sub_id] = best[1]

    # Topic-level solid graph.
    topic_edges: dict[tuple[str, str], list[str]] = {}
    for source, target, style in content_edges:
        if style != "solid":
            continue
        source_topic = source if source in topic_ids else parent_topic.get(source)
        target_topic = target if target in topic_ids else parent_topic.get(target)
        if source_topic and target_topic and source_topic != target_topic:
            pair = (source_topic, target_topic)
            via = bridges.get((source, target), [])
            if not via or pair not in topic_edges:
                topic_edges[pair] = via

    kept, dropped = break_cycles(topic_edges)
    if dropped:
        exceptions.append("solid topic cycle broken: " + ", ".join(f"{a}->{b}" for a, b in dropped))

    # Include disconnected topics in the same layout sort so an entire
    # connected component can't jump ahead of intermediate boxes on the page.
    ordered_topics = topological_order(topic_ids, kept, by_id)

    # Children (one level) for each topic.
    children_by_topic: dict[str, list[dict]] = defaultdict(list)
    for sub in subtopics:
        sub_id = sub.get("id")
        if sub_id in background_ids:
            continue
        topic_id = parent_topic.get(sub_id)
        if topic_id:
            enriched = enrich(sub, items)
            enriched["parent_link"] = parent_link.get(sub_id)
            children_by_topic[topic_id].append(enriched)

    def child_key(item):
        node = by_id[item["id"]]
        pos = node.get("position") or {}
        return (float(pos.get("y") or 0), float(pos.get("x") or 0), item["title"].lower())

    for topic_id in children_by_topic:
        children_by_topic[topic_id].sort(key=child_key)

    # Stages are one per top-level topic.
    stages = []
    for topic_id in ordered_topics:
        topic = by_id[topic_id]
        enriched = enrich(topic, items)
        enriched["children"] = children_by_topic.get(topic_id, [])
        enriched["has_solid_connection"] = any(
            source == topic_id or target == topic_id for source, target in kept
        )
        stages.append(enriched)
    stages, branches = split_side_branches(stages, kept, topic_edges, graph_nodes, items)

    # Validated exceptions: the Docker page's left lane is split into two
    # named groups that the generic nearest-label rule does not always get right.
    background_overrides = {
        "docker": {
            "Package Managers": "Linux Fundamentals",
            "Users / Groups Permissions": "Linux Fundamentals",
            "Shell Commands": "Linux Fundamentals",
            "Shell Scripting": "Linux Fundamentals",
            "Programming Languages": "Web Development",
            "Application Architecture": "Web Development",
        }
    }.get(track.get("track"), {})

    background = []
    for sub in subtopics:
        if sub.get("id") in background_ids:
            enriched = enrich(sub, items)
            enriched["parent_link"] = "background"
            enriched["background_group"] = (
                background_overrides.get(node_label(sub))
                or background_group.get(sub.get("id"))
            )
            background.append(enriched)
    background.sort(key=lambda item: (
        float((by_id[item["id"]].get("position") or {}).get("y") or 0),
        float((by_id[item["id"]].get("position") or {}).get("x") or 0),
    ))

    # Data-quality flags.
    if not content_edges:
        exceptions.append("no content-to-content edges (layout only)")
    duplicate_labels = [
        label for label, count in Counter(node_label(node) for node in content).items() if count > 1
    ]
    stats = track.get("stats") or {}
    if stats.get("items_with_id") and stats.get("items_matched_to_graph"):
        ratio = stats["items_matched_to_graph"] / stats["items_with_id"]
        if ratio < 0.9:
            exceptions.append(f"only {ratio:.0%} of content items matched to graph nodes")

    return {
        "stages": stages,
        "branches": branches,
        "background": background,
        "background_after_stage": 2 if track.get("track") == "docker" else None,
        "exceptions": exceptions,
        "ordering": {
            "method": "solid_edges_then_vertical_layout",
            "topic_edges": len(kept),
            "solid_links": [
                {"source": source, "target": target, "via": topic_edges[source, target]}
                for source, target in kept
            ],
            "cycles_broken": [f"{a}->{b}" for a, b in dropped],
            "duplicate_labels": sorted(duplicate_labels),
            "background_items": len(background),
        },
    }


# ---------------------------------------------------------------------------
# best-practice ordering
# ---------------------------------------------------------------------------

def checklist_group(node: dict, items: dict[str, dict]) -> dict:
    group = enrich(node, items)
    group["children"] = [
        enrich({**item, "type": "checklist-item"}, items)
        for item in (node.get("checklists") or [])
    ]
    return group


def order_best_practice(track: dict) -> dict:
    groups = [
        node for node in (track.get("nodes") or [])
        if node.get("type") == "checklist"
    ]
    groups.sort(key=lambda node: (
        float((node.get("position") or {}).get("y") or 0),
        float((node.get("position") or {}).get("x") or 0),
    ))

    stages = [checklist_group(group, {}) for group in groups]
    exceptions = []
    if not groups:
        exceptions.append("no checklist groups")

    return {
        "stages": stages,
        "background": [],
        "exceptions": exceptions,
        "ordering": {
            "method": "checklist_priority_no_forced_order",
            "topic_edges": 0,
            "cycles_broken": [],
            "group_count": len(groups),
            "item_count": sum(len(stage["children"]) for stage in stages),
        },
    }


# ---------------------------------------------------------------------------
# reviewed groupings and coverage
# ---------------------------------------------------------------------------

def walk_sections(sections):
    for section in sections:
        yield section
        yield from walk_sections(section.get("children", []))


def apply_reviewed_layout(result: dict, review: dict) -> None:
    """Apply reviewed groups by graph ID, preserving any unlisted boxes."""
    if not review:
        return

    roots = [result[field] for field in SECTION_FIELDS]
    entries = {entry["id"]: entry for root in roots for entry in walk_sections(root)}
    for key, label in review.get("sections", {}).items():
        entries[key] = enrich({"id": key, "label": label, "type": "section"}, {})

    groups = review.get("children", {})
    parents = {child: parent for parent, children in groups.items() for child in children}
    choices = review.get("choose_one", [])
    missing = (groups.keys() | parents.keys() | set(choices)) - entries.keys()
    if missing:
        result["exceptions"].append("reviewed grouping refers to missing IDs: " + ", ".join(sorted(missing)))
        return

    old_parents = {
        child["id"]: entry["id"]
        for entry in entries.values() for child in entry.get("children", [])
    }
    containers = [*roots, *(entry["children"] for entry in entries.values() if "children" in entry)]
    for container in containers:
        container[:] = [entry for entry in container if entry["id"] not in parents]

    for parent, children in groups.items():
        for child in children:
            if old_parents.get(child) != parent:
                entries[child]["parent_link"] = "reviewed-layout"
                entries[child].pop("background_group", None)
        entries[parent]["children"] = [
            *(entries[child] for child in children), *entries[parent].get("children", [])
        ]

    for key in choices:
        entries[key]["selection"] = "choose_one"


def order_embedded_checklists(track: dict, items: dict[str, dict], exceptions: list[str]) -> list[dict]:
    nodes = track["nodes"]
    headings = [
        node for node in nodes
        if node["type"] in ("topic", "label", "paragraph")
        and clean(node.get("label")) and not node_label(node).isdecimal()
        and looks_like_heading(node_label(node))
    ]
    checks = [node for node in nodes if node["type"] in ("todo", "checklist")]
    groups = {}
    for node in sorted(checks, key=lambda node: (pos(node)[1], pos(node)[0])):
        x, y = pos(node)
        # Checklist boxes sit below their own heading in the same lane, even
        # when the page doesn't connect them with any arrows.
        heading = max(
            (candidate for candidate in headings if abs(pos(candidate)[0] - x) <= 180 and pos(candidate)[1] <= y),
            key=lambda candidate: (pos(candidate)[1], -abs(pos(candidate)[0] - x)),
            default={},
        )
        label = clean(node.get("label")) if node["type"] == "checklist" else ""
        label = label or clean(heading.get("label")) or "Checklist"
        heading_id = heading.get("id")
        if node["type"] == "checklist":
            group = checklist_group({**node, "label": label}, items)
            group["heading_id"] = heading_id
            groups[node["id"]] = group
            if "checklists" not in node:
                exceptions.append(f"checklist {label!r} ({node['id']}) has no saved items")
        else:
            group_id = f"checklist:{heading_id or track['track']}"
            if group_id not in groups:
                groups[group_id] = {
                    **checklist_group({"id": group_id, "type": "checklist", "label": label}, items),
                    "heading_id": heading_id,
                }
            groups[group_id]["children"].append(enrich({**node, "type": "checklist-item"}, items))
    return list(groups.values())


def unplaced_items(track: dict, result: dict, items: dict[str, dict]) -> list[dict]:
    placed = {entry["id"] for field in SECTION_FIELDS for entry in walk_sections(result[field])}
    nodes = {node["id"]: node for node in track["nodes"]}
    unplaced = []
    for item_id in sorted(items.keys() - placed):
        item = items[item_id]
        node = nodes.get(item_id)
        if node is None:
            reason = "no_matching_graph_node"
        elif is_content(node):
            reason = "graph_node_unplaced"
        else:
            reason = "non_lesson_graph_box"
        unplaced.append({
            "id": item_id,
            "title": item["title"],
            "source_file": item.get("source_file"),
            "reason": reason,
        })
    return unplaced


def order_track(track: dict, items: dict[str, dict], review: dict) -> dict:
    if track["type"] == "best-practice":
        result = order_best_practice(track)
        result["checklists"] = []
    else:
        result = order_role_or_skill(track, items)
        result["checklists"] = order_embedded_checklists(track, items, result["exceptions"])
    result.setdefault("branches", [])
    apply_reviewed_layout(result, review)
    result["unplaced_items"] = unplaced_items(track, result, items)
    if result["unplaced_items"]:
        result["exceptions"].append(f"{len(result['unplaced_items'])} archived items could not be placed")
    if track["track"] == "cursor":
        result["exceptions"].append(
            "archive track `cursor` now redirects to live `grok-build`; content and graph may not describe the same product"
        )
    return result


# ---------------------------------------------------------------------------
# markdown writers
# ---------------------------------------------------------------------------

def resource_lines(resources: list[dict], limit: int = 4) -> list[str]:
    lines = []
    for resource in resources[:limit]:
        title = clean(resource.get("title")) or clean(resource.get("type")) or "link"
        url = clean(resource.get("url"))
        if url:
            lines.append(f"  - [{title}]({url})")
        else:
            lines.append(f"  - {title}")
    if len(resources) > limit:
        lines.append(f"  - +{len(resources) - limit} more")
    return lines


def background_markdown(result: dict) -> list[str]:
    if not result.get("background"):
        return []
    lines = [
        "## Background / unlinked side lane",
        "",
        "These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.",
        "",
    ]
    groups: dict[str, list[dict]] = defaultdict(list)
    group_order: list[str] = []
    for item in result["background"]:
        name = item.get("background_group") or "Other side boxes"
        if name not in groups:
            group_order.append(name)
        groups[name].append(item)
    for group_name in group_order:
        lines.append(f"### {group_name}")
        lines.append("")
        for item in groups[group_name]:
            lines.append(f"- **{item['title']}**")
            if item.get("description"):
                lines.append(f"  - {truncate(item['description'], 180)}")
        lines.append("")
    return lines


def item_markdown(item: dict, depth: int = 0) -> list[str]:
    indent = "  " * depth
    checkbox = item["type"] == "checklist-item"
    marker = "- [ ] " if checkbox else "- "
    title = item["label"] if checkbox else item["title"]
    suffix = f" *[{item['legend']}]*" if item.get("legend") else ""
    if item.get("parent_link") in ("layout", "unlinked"):
        suffix += f" `({item['parent_link']})`"
    lines = [f"{indent}{marker}**{title}**{suffix}"]
    if item.get("description"):
        lines.append(f"{indent}  - {truncate(item['description'], 180)}")
    lines.extend(indent + line for line in resource_lines(item.get("resources", []), 3))
    for child in item.get("children", []):
        lines.extend(item_markdown(child, depth + 1))
    return lines


def write_track_markdown(track: dict, result: dict) -> str:
    meta = track.get("type")
    title = clean(track.get("title")) or track.get("track")
    lines = [f"# {title}", ""]
    lines.append(f"**Track:** `{track.get('track')}`")
    lines.append(f"**Type:** {meta}")
    if track.get("is_variant"):
        lines.append(f"**Variant of:** `{track.get('variant_of')}`")
    stats = track.get("stats") or {}
    lines.append(
        "**Source stats:** "
        f"{stats.get('content_nodes', 0)} content boxes, "
        f"{stats.get('content_edges', 0)} content edges, "
        f"{stats.get('solid_content_edges', 0)} solid edges"
    )
    lines.append("")

    if meta == "best-practice":
        lines.append(
            "**How to read this:** this is a checklist, not a sequence. "
            "The groups are priority tiers; items inside a tier can be done in any order."
        )
        lines.append("")
        for stage in result["stages"]:
            lines.append(f"## {stage['title']}")
            lines.append("")
            for item in stage["children"]:
                lines.append(f"- [ ] {item['label']}")
            lines.append("")
    else:
        lines.append(
            "**How to read this:** solid arrows first, then vertical layout. "
            "Side branches and checklists are shown alongside the sequence. "
            "`(layout)` means no direct arrow was found."
        )
        lines.append("")
        for index, stage in enumerate(result["stages"], start=1):
            lines.append(f"## {index}. {stage['title']}")
            if stage.get("legend"):
                lines.append(f"*{stage['legend']}*")
            if stage.get("description"):
                lines.append("")
                lines.append(truncate(stage["description"], 260))
            if stage.get("resources"):
                lines.append("")
                lines.extend(resource_lines(stage["resources"]))
            children = stage.get("children") or []
            if children:
                lines.append("")
                if stage.get("selection") == "choose_one":
                    lines.extend(["*Choose one path.*", ""])
                for child in children:
                    lines.extend(item_markdown(child))
            else:
                lines.append("")
                lines.append("*No subtopics.*")
            lines.append("")
            for branch in result["branches"]:
                if branch["after_stage_id"] == stage["id"]:
                    lines.extend([f"### Side branch: {branch['title']}", ""])
                    for child in branch["children"]:
                        lines.extend(item_markdown(child))
                    lines.append("")
            if result.get("background_after_stage") == index:
                lines.extend(background_markdown(result))

        if result["background"] and not result.get("background_after_stage"):
            lines.extend(background_markdown(result))

        if result["checklists"]:
            lines.extend(["## Checklists", ""])
            for group in result["checklists"]:
                lines.extend([f"### {group['title']}", ""])
                for item in group["children"]:
                    lines.extend(item_markdown(item))
                lines.append("")

    if result["exceptions"]:
        lines.append("## Needs a human look")
        lines.append("")
        for exception in result["exceptions"]:
            lines.append(f"- {exception}")
        lines.append("")

    if result["unplaced_items"]:
        lines.extend(["## Unplaced archived items", ""])
        for item in result["unplaced_items"]:
            reason = item["reason"].replace("_", " ")
            lines.append(f"- {item['title']} (`{item['id']}`): {reason}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def count_items(stage: dict) -> int:
    total = 0
    for child in stage.get("children") or []:
        if child.get("children"):
            total += count_items(child)
        else:
            total += 1
    return total


def write_index(tracks: list[dict]) -> str:
    lines = [
        "# Generated roadmap index",
        "",
        f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "| Track | Title | Type | Steps/Groups | Items | Flags |",
        "|---|---|---|---:|---:|---|",
    ]
    for track in tracks:
        result = track["_result"]
        kind = "group" if track.get("type") == "best-practice" else "step"
        item_count = sum(count_items(stage) for stage in [*result["stages"], *result["branches"], *result["checklists"]])
        flags = "; ".join(result["exceptions"])
        if track.get("is_variant"):
            flags = ("variant; " + flags).strip("; ")
        label = clean(track.get("title")) or track.get("track")
        lines.append(
            f"| [`{track.get('track')}`](md/{safe_filename(track.get('track'))}.md) "
            f"| {label} | {track.get('type')} | {len(result['stages'])} {kind}"
            f" | {item_count} | {flags or '—'} |"
        )
    lines.append("")
    return "\n".join(lines)


def write_exceptions(tracks: list[dict]) -> str:
    lines = [
        "# Exception report",
        "",
        "Tracks listed here have known data or ordering issues. "
        "See each track's draft for the IDs of any unplaced archived items.",
        "",
    ]
    flagged = [track for track in tracks if track["_result"]["exceptions"]]
    if not flagged:
        lines.append("No exceptions.")
        lines.append("")
        return "\n".join(lines)

    for track in flagged:
        label = clean(track.get("title")) or track.get("track")
        lines.append(f"## `{track.get('track')}` — {label}")
        lines.append("")
        for exception in track["_result"]["exceptions"]:
            lines.append(f"- {exception}")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    dataset = json.loads(DATASET.read_text(encoding="utf-8"))
    reviewed_layouts = json.loads(REVIEWED_LAYOUT.read_text(encoding="utf-8"))
    items_by_track = load_items()
    MD.mkdir(parents=True, exist_ok=True)

    tracks = []
    for track in dataset.get("tracks", []):
        track_name = track.get("track")
        items = items_by_track.get(track_name, {})
        result = order_track(track, items, reviewed_layouts.get(track_name, {}))

        record = {
            "track": track_name,
            "title": clean(track.get("title")) or track_name,
            "type": track.get("type"),
            "is_variant": bool(track.get("is_variant")),
            "variant_of": track.get("variant_of"),
            "stats": track.get("stats") or {},
            "ordering": result["ordering"],
            "stages": result["stages"],
            "branches": result["branches"],
            "checklists": result["checklists"],
            "background": result["background"],
            "background_after_stage": result.get("background_after_stage"),
            "unplaced_items": result["unplaced_items"],
            "exceptions": result["exceptions"],
        }
        record["_result"] = result
        tracks.append(record)

        path = MD / f"{safe_filename(track_name)}.md"
        path.write_text(write_track_markdown(track, result), encoding="utf-8")

    # Strip helper key before writing JSON.
    public_tracks = [{key: value for key, value in track.items() if key != "_result"} for track in tracks]

    counts = Counter(track.get("type") for track in public_tracks if not track.get("is_variant"))
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source": dataset.get("source"),
        "counts": {
            "role": counts.get("role", 0),
            "skill": counts.get("skill", 0),
            "best-practice": counts.get("best-practice", 0),
            "canonical": sum(counts.values()),
            "variants": sum(1 for track in public_tracks if track.get("is_variant")),
            "entries": len(public_tracks),
        },
        "tracks": public_tracks,
    }

    (OUT / "ordered_roadmaps.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (OUT / "INDEX.md").write_text(write_index(tracks), encoding="utf-8")
    (OUT / "EXCEPTIONS.md").write_text(write_exceptions(tracks), encoding="utf-8")

    print(json.dumps(output["counts"], indent=2))
    print("written:", OUT / "ordered_roadmaps.json")
    print("written:", OUT / "INDEX.md")
    print("written:", OUT / "EXCEPTIONS.md")
    print("markdown drafts:", len(list(MD.glob("*.md"))))


if __name__ == "__main__":
    main()
