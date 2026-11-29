#!/usr/bin/env python3
"""
Simple ID Generator for CareerGap
=================================
What this script does:
1. Reads all 33 track roadmap files in Code/json/
2. Ignores cache and non-track files (skills.json, validation_report.json, etc.)
3. Collects every unique Track name and Skill name (including sub-skills, frameworks, and related topics)
4. Distinguishes generic chapter titles (like 'Introduction', 'Learn the Basics') by their context
   so 'Introduction in Django' and 'Introduction in Spring Boot' get separate, unique IDs.
5. Real skills and tools (like 'Docker', 'Git', 'Python', 'C#') continue to share one global ID everywhere.
6. Generates clean, unique 10-character alphanumeric IDs.
7. Saves them into:
   - Code/IDs/tracks_ids.json
   - Code/IDs/skills_ids.json
"""

import os
import json
import secrets
import string
from pathlib import Path

# ----------------------------------------------------------------------
# 1. SETUP PATHS AND SETTINGS
# ----------------------------------------------------------------------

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

# Generic chapter headings that must NOT be merged across different frameworks or tracks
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

# ----------------------------------------------------------------------
# 2. HELPER FUNCTIONS
# ----------------------------------------------------------------------

def generate_unique_id(existing_ids, length=10):
    """Generates a random 10-character alphanumeric ID."""
    characters = string.ascii_letters + string.digits
    while True:
        new_id = "".join(secrets.choice(characters) for _ in range(length))
        if new_id not in existing_ids:
            existing_ids.add(new_id)
            return new_id


def clean_name(name):
    """Cleans up extra spaces from a name."""
    if not name:
        return ""
    return " ".join(name.strip().split())


def get_skill_key_and_name(name, context, contextual=False):
    """
    Returns (lookup_key, display_name).
    Generic headings like 'Introduction' become 'Introduction (Django)'.
    Real skills like 'Docker' or 'Python' stay as 'Docker' and 'Python'.
    """
    clean = clean_name(name)
    if not clean:
        return "", ""
    lower = clean.lower()
    if lower in GENERIC_HEADINGS or contextual:
        return f"{lower} ({context.lower()})", f"{clean} ({context})"
    return lower, clean


# ----------------------------------------------------------------------
# 3. MAIN SCRIPT
# ----------------------------------------------------------------------

def main():
    print("=" * 60)
    print("Starting Smart ID Generation...")
    print("=" * 60)

    track_files = [
        f for f in os.listdir(JSON_DIR)
        if f.endswith(".json") and f not in IGNORED_FILES
    ]
    track_files.sort()

    print(f"Found {len(track_files)} track roadmap files to process.\n")

    unique_tracks = {}
    unique_skills = {}
    used_ids = set()

    def record_skill_tree(s, context, contextual_containers=False):
        """Recursively record skills, contextualizing parent nodes in frameworks/topics."""
        sname = s.get("skill_name")
        contextual = contextual_containers and bool(s.get("sub_skills"))
        key, display = get_skill_key_and_name(sname, context, contextual=contextual)
        if key and key not in unique_skills:
            unique_skills[key] = display
        for sub in s.get("sub_skills", []):
            record_skill_tree(sub, context, contextual_containers)

    # Step 1: Scan all 33 track files
    for filename in track_files:
        file_path = JSON_DIR / filename
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # 1. Track Name
        track_name = clean_name(data.get("track_name", filename.replace(".json", "")))
        if track_name:
            track_key = track_name.lower()
            if track_key not in unique_tracks:
                unique_tracks[track_key] = track_name

        # 2. Main Track Skills
        for skill in data.get("skills", []):
            record_skill_tree(skill, track_name)

        # 3. Frameworks
        for framework in data.get("frameworks", []):
            fw_name = clean_name(framework.get("framework_name", framework.get("framework_id", "Framework")))
            # Also record framework itself as a skill if needed
            k, d = get_skill_key_and_name(fw_name, track_name)
            if k and k not in unique_skills:
                unique_skills[k] = d
            for fw_skill in framework.get("skills", []):
                record_skill_tree(fw_skill, fw_name, contextual_containers=True)

        # 4. Related Topics
        for topic in data.get("related_topics", []):
            rt_name = clean_name(topic.get("related_name", topic.get("related_id", "Topic")))
            k, d = get_skill_key_and_name(rt_name, track_name)
            if k and k not in unique_skills:
                unique_skills[k] = d
            for topic_skill in topic.get("skills", []):
                record_skill_tree(topic_skill, rt_name, contextual_containers=True)

    print(f"Collected {len(unique_tracks)} unique tracks.")
    print(f"Collected {len(unique_skills)} unique skills & contextual headings.")
    print("\nGenerating fresh alphanumeric IDs...")

    # Step 2: Build the Tracks ID list
    tracks_result = []
    for track_key in sorted(unique_tracks.keys()):
        display_name = unique_tracks[track_key]
        tracks_result.append({
            "track_id": generate_unique_id(used_ids),
            "track_name": display_name
        })

    # Step 3: Build the Skills ID list
    skills_result = []
    for skill_key in sorted(unique_skills.keys()):
        display_name = unique_skills[skill_key]
        skills_result.append({
            "skill_id": generate_unique_id(used_ids),
            "skill_name": display_name,
            "lookup_key": skill_key
        })

    # Step 4: Save the files into Code/IDs/
    tracks_output_file = IDS_DIR / "tracks_ids.json"
    skills_output_file = IDS_DIR / "skills_ids.json"

    with open(tracks_output_file, "w", encoding="utf-8") as f:
        json.dump(tracks_result, f, indent=2, ensure_ascii=False)

    with open(skills_output_file, "w", encoding="utf-8") as f:
        json.dump(skills_result, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 60)
    print("SUCCESS! Files saved:")
    print(f"  1. {tracks_output_file} ({len(tracks_result)} tracks)")
    print(f"  2. {skills_output_file} ({len(skills_result)} skills)")
    print("=" * 60)


if __name__ == "__main__":
    main()
