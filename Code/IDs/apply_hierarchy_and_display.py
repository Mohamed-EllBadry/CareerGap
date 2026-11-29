#!/usr/bin/env python3
"""
Applies Contextual IDs to Generic Headings,
Hierarchy (parent_id), and Display Names across all 33 track roadmap files.
"""

import os
import json
from pathlib import Path
from skill_key_merger import merge_duplicate_skill_keys

CURRENT_DIR = Path(__file__).resolve().parent
CODE_DIR = CURRENT_DIR.parent
JSON_DIR = CODE_DIR / "json"
IDS_DIR = CURRENT_DIR

IGNORED_FILES = {
    "skills.json",
    "skills_from_roadmaps_with_progress.json",
    "description_review.json",
    "validation_report.json",
}

GENERIC_HEADINGS = {
    "introduction",
    "learn the basics",
    "basic syntax",
    "basics",
    "overview",
    "getting started",
    "more exercises",
    "exercises",
    "questions to ask",
    "guidelines",
    "fundamentals",
    "prerequisites",
    "summary",
    "next steps",
    "what is it?",
    "what is this?",
    "how to learn",
    "pick a language",
    "pick a backend language",
}

def clean_name(name):
    if not name:
        return ""
    return " ".join(name.strip().split())

def get_skill_key(name, context, contextual=False):
    clean = clean_name(name)
    if not clean:
        return ""
    lower = clean.lower()
    if lower in GENERIC_HEADINGS or contextual:
        return f"{lower} ({context.lower()})"
    return lower

def main():
    print("=" * 60)
    print("Applying Smart IDs, Hierarchy, and Display Names...")
    print("=" * 60)

    with open(IDS_DIR / "skills_ids.json", "r", encoding="utf-8") as f:
        skills_data = json.load(f)
    with open(IDS_DIR / "tracks_ids.json", "r", encoding="utf-8") as f:
        tracks_data = json.load(f)

    # Map lookup_key (or skill_name) -> skill_id
    skill_map = {}
    for s in skills_data:
        key = s.get("lookup_key") or clean_name(s["skill_name"]).lower()
        skill_map[key] = s["skill_id"]

    track_map = {clean_name(t["track_name"]).lower(): t["track_id"] for t in tracks_data}

    track_files = [
        f for f in os.listdir(JSON_DIR)
        if f.endswith(".json") and f not in IGNORED_FILES
    ]
    track_files.sort()

    updated_count = 0
    merged_groups = 0
    merged_occurrences = 0

    def update_skill_tree(skill, parent_id, context, track_id, contextual_containers=False):
        nonlocal updated_count
        sname = clean_name(skill.get("skill_name"))
        contextual = contextual_containers and bool(skill.get("sub_skills"))
        key = get_skill_key(sname, context, contextual=contextual)

        if key in skill_map:
            skill["skill_id"] = skill_map[key]
        elif sname.lower() in skill_map:
            skill["skill_id"] = skill_map[sname.lower()]

        skill["parent_id"] = parent_id
        skill["track_id"] = track_id
        skill["skill_display_name"] = f"{sname} in {context}"
        updated_count += 1

        current_skill_id = skill.get("skill_id")
        for sub in skill.get("sub_skills", []):
            update_skill_tree(sub, current_skill_id, context, track_id, contextual_containers)

    for filename in track_files:
        file_path = JSON_DIR / filename
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        tname = clean_name(data.get("track_name", filename.replace(".json", "")))
        tkey = tname.lower()
        if tkey in track_map:
            data["track_id"] = track_map[tkey]
        tid = data.get("track_id")

        # 1. Main Track Skills
        for skill in data.get("skills", []):
            update_skill_tree(skill, tid, tname, tid)

        # 2. Frameworks
        for framework in data.get("frameworks", []):
            fw_name = clean_name(framework.get("framework_name", framework.get("framework_id", "Framework")))
            fw_key = get_skill_key(fw_name, tname)
            if fw_key in skill_map:
                framework["framework_id"] = skill_map[fw_key]
            fw_id = framework.get("framework_id")

            for fw_skill in framework.get("skills", []):
                update_skill_tree(fw_skill, fw_id, fw_name, tid, contextual_containers=True)

        # 3. Related Topics
        for topic in data.get("related_topics", []):
            rt_name = clean_name(topic.get("related_name", topic.get("related_id", "Topic")))
            rt_key = get_skill_key(rt_name, tname)
            if rt_key in skill_map:
                topic["related_id"] = skill_map[rt_key]
            rt_id = topic.get("related_id")

            for topic_skill in topic.get("skills", []):
                update_skill_tree(topic_skill, rt_id, rt_name, tid, contextual_containers=True)

        merge_stats = merge_duplicate_skill_keys(data)
        merged_groups += merge_stats["merged_groups"]
        merged_occurrences += merge_stats["merged_occurrences"]

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully updated {len(track_files)} files!")
    print(f"Total skills/subskills updated: {updated_count}")
    print(f"Duplicate-key groups merged: {merged_groups} ({merged_occurrences} extra records folded in)")
    print("=" * 60)

if __name__ == "__main__":
    main()
