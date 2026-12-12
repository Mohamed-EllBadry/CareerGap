# SIRIUS — Career Navigation (`CareerGap`)

> **Find the gap between your skills and the job you want. Then close it.**

Graduation project developed at the **Faculty of Computers and Artificial Intelligence, Sohag University (Department of Information Systems)**, supervised by **Dr. Ehab Khater**.

---

## Overview

Tech learners in Egypt—students, fresh graduates, and career switchers—often struggle with noisy job postings and generic learning guides that aren't connected to real market demand.

**SIRIUS** bridges **real Egyptian tech job demand** with **prerequisite-ordered learning roadmaps**:

1. **Collect real job market data** (Egypt tech roles across multiple job boards) to track in-demand skills.
2. **Capture user skills & target role** (e.g., *Junior Backend Developer*).
3. **Run Gap Analysis & Job-Readiness Score** — highlight skills the learner *has*, *partly has*, or is *missing* along with a match percentage.
4. **Generate a Personal Ordered Roadmap** — prerequisite-ordered steps, curated resources, and progress tracking.
5. **Send Live Job Alerts** — notify users when active, matching jobs appear.

---

## Repository Structure

```text
CareerGap/
├── README.md
├── LICENSE
├── .gitignore
├── Code/
│   ├── Roadmaps/                 # Ordered roadmap pipeline (102 tracks), tests & browser validator
│   │   ├── README.md             # Full pipeline documentation & output JSON schema
│   │   ├── HANDOFF.md            # Detailed technical notes & validation history
│   │   ├── scripts/              # fetch_roadmap_graphs.py, build_dataset.py, generate_roadmaps.py
│   │   ├── data/                 # Source snapshots & reconciled roadmap_dataset.json
│   │   ├── generated/            # ordered_roadmaps.json (102 tracks), INDEX.md, EXCEPTIONS.md
│   │   ├── tests/                # 7 automated unit tests + golden fixtures
│   │   └── validator/            # Interactive HTML browser viewer & catalog validator
│   ├── Presentation/             # SIRIUS prototype presentation deck
│   └── old scrapper/             # Archived earlier job scraper & initial dataset
└── DB/                           # Reserved for SQL Server schema & data importer
```

> **Note on Job Scraping:** The active 6-platform job scraper (with local LLM skill extraction and roadmap bridging) is maintained in its own dedicated repository (`AllOutScrapper`).

---

## Quick Start — Roadmaps Pipeline

Requires **Python 3.10+** (standard library only, no third-party packages required):

```bash
cd Code/Roadmaps

# 1. Rebuild the reconciled dataset & all 102 ordered roadmaps
python3 -B scripts/build_dataset.py
python3 -B scripts/generate_roadmaps.py

# 2. Run all 7 automated regression tests
python3 -B -m unittest -v tests/test_generate_roadmaps.py

# 3. Preview & validate roadmaps interactively in your browser
python3 -m http.server 8000
# Open http://localhost:8000/validator/
```

See [`Code/Roadmaps/README.md`](Code/Roadmaps/README.md) for the full pipeline architecture and output JSON schema.

---

## Team

**SIRIUS Team — FCAI, Sohag University (IS Dept.)**
Mohamed Moemen · Ibrahim Mamdouh · Saber Mohamed · Ahmed Essam · Nada Ashraf · Fatma El-Zafer · Omnia Shazly · Alyaa El-Sayed
