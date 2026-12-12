# CareerGap (SIRIUS) — Ordered Roadmaps Pipeline

Builds a structured, prerequisite-ordered catalog of **102 tech learning roadmaps** (31 role roadmaps, 62 skill roadmaps, 5 best-practice checklists, and 4 beginner variants) for the **SIRIUS — Career Navigation** graduation project.

Unlike raw `roadmap.sh` Markdown content—which contains topic descriptions and links with **no learning sequence**—this pipeline combines topic content with the official `roadmap.sh` graph layout (nodes, coordinates, solid/dashed edges, legends, and embedded checklists) to produce deterministic, machine-readable learning paths ready for database import and frontend rendering.

---

## Folder Structure

```text
Roadmaps/
├── scripts/                          # Python data pipeline (standard library only)
│   ├── extract_roadmaps.py           # One-time: unpacks roadmaps.zip -> data/extracted_roadmaps.json
│   ├── fetch_roadmap_graphs.py       # Fetches graph nodes & edges from roadmap.sh API
│   ├── build_dataset.py              # Reconciles role/skill/best-practice graphs + checklists
│   └── generate_roadmaps.py          # Computes learning order & exports final catalog
├── data/                             # Source snapshots & reconciled graph inputs
│   ├── roadmaps.zip                  # Archived raw roadmap.sh Markdown content (98 tracks)
│   ├── extracted_roadmaps.json       # Normalized topic descriptions & curated resources
│   ├── roadmap_graphs.json           # Saved roadmap.sh graph nodes & edges (15,393 nodes)
│   ├── best_practice_graphs.json     # Saved graphs for the 5 best-practice checklists
│   ├── track_types.json              # Role vs. skill classification per track
│   ├── embedded_checklists.json      # Recovered checklist items for AWS, Git, LeetCode
│   ├── reviewed_layout.json          # Manual grouping overrides for ambiguous layouts
│   └── roadmap_dataset.json          # Reconciled graph dataset (output of build_dataset.py)
├── generated/                        # Final outputs for the SIRIUS platform
│   ├── ordered_roadmaps.json         # Machine-readable catalog of all 102 ordered roadmaps
│   ├── INDEX.md                      # Summary table of every track & step count
│   ├── EXCEPTIONS.md                 # Data/ordering warnings flagged for review
│   └── md/                           # Human-readable Markdown preview per track
├── tests/                            # Automated regression tests (7 unit tests)
│   ├── test_generate_roadmaps.py
│   └── fixtures/                     # Reviewed golden reference drafts (Frontend, Docker, Perf)
└── validator/                        # Zero-dependency browser viewer & catalog validator
    ├── index.html
    └── README.md
```

---

## How the Pipeline Works

1. **Graph Collection (`scripts/fetch_roadmap_graphs.py`):**
   Fetches each track's official graph JSON (`nodes`, `edges`, `x/y` coordinates, edge styles, legends) from `roadmap.sh` and matches nodes to topic content by node ID.
2. **Dataset Reconciliation (`scripts/build_dataset.py`):**
   Merges role, skill, and best-practice graphs into `data/roadmap_dataset.json`, restores embedded checklist items, tags beginner variants (`is_variant`), and resolves slug aliases (`r` → `r-programming`).
3. **Ordering & Export (`scripts/generate_roadmaps.py`):**
   * **Solid arrows first, vertical layout second:** Performs topological sorting on solid prerequisite edges (including unambiguous paths through structural heading boxes), breaking ties by vertical diagram position.
   * **Preserves structure:** Separates main `stages`, side `branches` (e.g., *AI in Development*), `background` lanes, `checklists`, and `choose_one` framework choices (e.g., React / Vue / Angular).
   * **Best-practice tracks:** Keeps priority checklist tiers unordered.
   * **Transparency:** Logs any cycles broken, generator flags, and unplaced archived items in `generated/EXCEPTIONS.md`.

---

## Quick Start

No third-party Python packages are required—only **Python 3.10+**.

### 1. Rebuild the dataset & ordered roadmaps
```bash
cd Roadmaps
python3 -B scripts/build_dataset.py
python3 -B scripts/generate_roadmaps.py
```

### 2. Run the automated test suite (7 tests)
```bash
cd Roadmaps
python3 -B -m unittest -v tests/test_generate_roadmaps.py
```

### 3. Open the interactive browser validator
```bash
cd Roadmaps
python3 -m http.server 8000
```
Then open **[http://localhost:8000/validator/](http://localhost:8000/validator/)** in your browser to inspect every track's visual graph, learning order, curated resources, and catalog-wide validation checks.

---

## Output Format (`generated/ordered_roadmaps.json`)

Each entry in `tracks` follows a consistent structure ready for backend APIs or SQL Server JSON storage:

| Field | Description |
| :--- | :--- |
| `track`, `title`, `type` | Canonical slug, display title, and category (`role`, `skill`, or `best-practice`) |
| `is_variant`, `variant_of` | Flags beginner variants (e.g. `frontend-beginner` → `frontend`) |
| `stages` | Ordered top-level learning steps, each with `id`, `title`, `description`, `resources`, `legend`, optional `selection: "choose_one"`, and nested `children` |
| `branches` | Labeled side paths attached via `after_stage_id` |
| `checklists` | Standalone practice/todo checklist groups |
| `background` | Unlinked prerequisite/side-lane boxes grouped by section heading |
| `ordering` | Ordering metadata (`method`, `solid_links`, `cycles_broken`) |
| `exceptions`, `unplaced_items` | Transparent audit trail of any warnings or unplaced source entries |
