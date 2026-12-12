import json
import re
import zipfile
from pathlib import Path, PurePosixPath


# ---------------------------------------------------------
# SETTINGS
# ---------------------------------------------------------

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ZIP_FILE = DATA_DIR / "roadmaps.zip"
OUTPUT_FILE = DATA_DIR / "extracted_roadmaps.json"


# Example resource:
# - [@article@Resource title](https://example.com)
RESOURCE_PATTERN = re.compile(
    r"^\s*[-*]\s+\[@(?P<type>[^@\]]+)@(?P<title>.*?)\]"
    r"\((?P<url>https?://[^)\s]+)\)\s*$"
)


def parse_markdown(markdown_text):
    """Extract the title, description, and tagged resources from one Markdown file."""

    lines = markdown_text.splitlines()

    # Find the first level-one heading (# Title).
    title = None
    title_line_index = None

    for index, line in enumerate(lines):
        match = re.match(r"^\s*#\s+(.+?)\s*$", line)
        if match:
            title = match.group(1).strip()
            title_line_index = index
            break

    # If there is no heading, the caller will use the filename as the title.
    if title_line_index is None:
        body_lines = lines
    else:
        body_lines = lines[title_line_index + 1:]

    description_lines = []
    resources = []

    for line in body_lines:
        resource_match = RESOURCE_PATTERN.match(line)

        if resource_match:
            resources.append({
                "type": resource_match.group("type").strip(),
                "title": resource_match.group("title").strip(),
                "url": resource_match.group("url").strip()
            })
        elif line.strip().lower().startswith(
            "visit the following resources to learn more"
        ):
            # This is only an introductory sentence before the resource list.
            continue
        else:
            description_lines.append(line)

    description = "\n".join(description_lines).strip()

    # Remove excessive blank lines without changing the Markdown content itself.
    description = re.sub(r"\n{3,}", "\n\n", description)

    return title, description, resources


def extract_item(zip_file, file_info):
    """Convert one roadmap Markdown file into a structured dictionary."""

    path = PurePosixPath(file_info.filename)
    parts = path.parts

    # Expected path:
    # roadmaps/<track-name>/content/<file-name>.md
    if len(parts) != 4 or parts[0] != "roadmaps" or parts[2] != "content":
        return None

    track_name = parts[1]
    filename = path.stem

    # Most filenames use: topic-slug@unique-id.md
    # A few files (such as index.md) do not contain an ID.
    if "@" in filename:
        slug, item_id = filename.rsplit("@", 1)
    else:
        slug = filename
        item_id = None

    markdown_text = zip_file.read(file_info).decode("utf-8-sig", errors="replace")
    title, description, resources = parse_markdown(markdown_text)

    if not title:
        title = slug.replace("-", " ").replace("_", " ").title()

    return {
        "id": item_id,
        "slug": slug,
        "title": title,
        "description": description,
        "resources": resources,
        "source_file": file_info.filename,
        "original_markdown": markdown_text.strip()
    }


def main():
    tracks = {}
    total_items = 0

    with zipfile.ZipFile(ZIP_FILE, "r") as archive:
        markdown_files = [
            info for info in archive.infolist()
            if not info.is_dir() and info.filename.lower().endswith(".md")
        ]

        for file_info in markdown_files:
            item = extract_item(archive, file_info)

            if item is None:
                continue

            track_name = file_info.filename.split("/")[1]

            if track_name not in tracks:
                tracks[track_name] = []

            tracks[track_name].append(item)
            total_items += 1

    # Sort only for consistent output. This is NOT a learning sequence.
    result = {
        "source_archive": ZIP_FILE.name,
        "total_tracks": len(tracks),
        "total_items": total_items,
        "tracks": [
            {
                "track": track_name,
                "items": sorted(
                    items,
                    key=lambda item: (item["title"].lower(), item["slug"].lower())
                )
            }
            for track_name, items in sorted(tracks.items())
        ]
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2)

    print("Extraction completed successfully.")
    print(f"Tracks extracted: {len(tracks)}")
    print(f"Markdown files extracted: {total_items}")
    print(f"Output file: {OUTPUT_FILE}")
    print("No learning order or dependencies were generated.")


if __name__ == "__main__":
    main()
