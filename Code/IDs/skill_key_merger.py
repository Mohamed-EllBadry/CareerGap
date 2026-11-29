"""Merge duplicate skill records sharing (track_id, skill_id, parent_id)."""

import json
import math


def _marker(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _unique(values):
    result, seen = [], set()
    for value in values:
        marker = _marker(value)
        if marker not in seen:
            seen.add(marker)
            result.append(value)
    return result


def _field_values(node, field):
    if field == "skill_content":
        variants = node.get("skill_content_variants")
    elif field in {"skill_order_in_track", "skill_order_in_parent"}:
        variants = node.get(f"{field}_variants")
    else:
        variants = node.get("merge_variants", {}).get(field)
    if isinstance(variants, list) and variants:
        return variants
    value = node.get(field)
    return [] if value is None else [value]


def merge_duplicate_skill_keys(track):
    """Merge duplicate keys without discarding descriptions, resources, or children.

    The first record keeps its position. Distinct text, resources, children, order
    values, names, and other conflicting metadata are retained on the merged node.
    """
    by_key = {}
    merged_keys = set()
    merged_occurrences = 0

    def full_key(node):
        track_id = node.get("track_id") or track.get("track_id")
        skill_id = node.get("skill_id")
        parent_id = node.get("parent_id")
        if not track_id or not skill_id or not parent_id:
            return None
        return track_id, skill_id, parent_id

    def merge_node(target, incoming):
        nonlocal merged_occurrences
        merged_occurrences += 1
        merged_keys.add(full_key(target))

        contents = _unique(
            _field_values(target, "skill_content")
            + _field_values(incoming, "skill_content")
        )
        if contents:
            target["skill_content"] = "\n\n---\n\n".join(
                str(value) for value in contents
            )
            if len(contents) > 1:
                target["skill_content_variants"] = contents

        resources = _unique(
            (target.get("rsc") if isinstance(target.get("rsc"), list) else [])
            + (incoming.get("rsc") if isinstance(incoming.get("rsc"), list) else [])
        )
        if resources or "rsc" in target or "rsc" in incoming:
            target["rsc"] = resources

        for field in ("skill_order_in_track", "skill_order_in_parent"):
            values = _unique(
                _field_values(target, field) + _field_values(incoming, field)
            )
            if values:
                numeric = [v for v in values if isinstance(v, (int, float))]
                target[field] = min(numeric) if numeric else values[0]
                if len(values) > 1:
                    target[f"{field}_variants"] = values

        excluded = {
            "track_id", "skill_id", "parent_id", "skill_content",
            "skill_content_variants", "rsc", "sub_skills",
            "skill_order_in_track", "skill_order_in_parent",
            "skill_order_in_track_variants", "skill_order_in_parent_variants",
            "merge_variants",
        }
        fields = (set(target) | set(incoming)) - excluded
        variants = target.setdefault("merge_variants", {})
        incoming_variants = incoming.get("merge_variants", {})
        for field in fields:
            values = _unique(
                _field_values(target, field) + _field_values(incoming, field)
            )
            if not values:
                continue
            target.setdefault(field, values[0])
            if len(values) > 1:
                variants[field] = values
        if not variants:
            target.pop("merge_variants", None)

        children = (target.get("sub_skills") if isinstance(target.get("sub_skills"), list) else [])
        children += (incoming.get("sub_skills") if isinstance(incoming.get("sub_skills"), list) else [])
        if children or "sub_skills" in target or "sub_skills" in incoming:
            target["sub_skills"] = merge_list(children)

    def merge_list(items):
        result, included_objects = [], set()
        for node in items:
            if not isinstance(node, dict):
                continue
            key = full_key(node)
            if key is None:
                identity = id(node)
                if identity not in included_objects:
                    included_objects.add(identity)
                    node["sub_skills"] = merge_list(node.get("sub_skills", []))
                    result.append(node)
                continue

            existing = by_key.get(key)
            if existing is None:
                existing = node
                by_key[key] = existing
                identity = id(existing)
                if identity not in included_objects:
                    included_objects.add(identity)
                    result.append(existing)
                    existing["sub_skills"] = merge_list(existing.get("sub_skills", []))
            elif existing is node:
                identity = id(existing)
                if identity not in included_objects:
                    included_objects.add(identity)
                    result.append(existing)
            else:
                merge_node(existing, node)

        def order(node):
            for field in ("skill_order_in_track", "skill_order_in_parent"):
                value = node.get(field)
                if isinstance(value, (int, float)):
                    return value
            return math.inf

        result.sort(key=order)
        return result

    track["skills"] = merge_list(track.get("skills", []))
    for section in track.get("frameworks", []):
        section["skills"] = merge_list(section.get("skills", []))
    for section in track.get("related_topics", []):
        section["skills"] = merge_list(section.get("skills", []))

    return {
        "merged_groups": len(merged_keys),
        "merged_occurrences": merged_occurrences,
    }
