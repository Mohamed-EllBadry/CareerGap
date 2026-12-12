#!/home/mo2/Projects/CareerGap/.venv/bin/python
"""
Resumable Local LLM Job Enricher for CareerGap (SIRIUS)
=======================================================
Backfills existing jobs in jobs_data.json using a local Ollama model
(default: qwen3.5:4b) and bridges every job to the v3 ordered roadmap catalog.

Features:
  - Resumable: skips jobs already enriched with the target model
  - Atomic checkpoint saves every N jobs (Ctrl+C safe — never corrupts JSON)
  - Supports --sample-test and --dry-run to inspect quality before writing
  - Regenerates jobs_data.csv with the new track & skill-link columns

Examples:
  # Preview on 8 diverse real jobs (C++, C#, .NET, 0-skill UI/UX, non-tech) without saving:
  python3 enrich_jobs_llm.py --sample-test

  # Test on 10 pending jobs without saving:
  python3 enrich_jobs_llm.py --limit 10 --dry-run

  # Backfill all 1,457 zero-skill jobs first (saves every 20 jobs):
  python3 enrich_jobs_llm.py --only-zero-skills

  # Backfill the entire dataset (can Ctrl+C and resume anytime):
  python3 enrich_jobs_llm.py
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

from llm_skill_extractor import (
    DEFAULT_OLLAMA_MODEL,
    DEFAULT_OLLAMA_URL,
    check_ollama_available,
    extract_job_intelligence,
    get_roadmap_catalog,
)

BASE_DIR = Path(__file__).resolve().parent
JOBS_JSON_FILE = BASE_DIR / "jobs_data.json"
JOBS_CSV_FILE = BASE_DIR / "jobs_data.csv"


def atomic_write_json(path: Path, data) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(path)


def export_csv(jobs: list[dict], csv_path: Path) -> None:
    try:
        import pandas as pd
    except ImportError:
        print("Notice: pandas not installed; skipped CSV export.")
        return

    flat_records = []
    for j in jobs:
        exp = j.get("years_of_experience") or {}
        sal = j.get("salary") or {}
        flat_records.append({
            "Job ID": j.get("job_id", ""),
            "Platform": j.get("platform", ""),
            "Title": j.get("title", ""),
            "Company": j.get("company", ""),
            "Location": j.get("location", ""),
            "Country": j.get("country", ""),
            "Workplace": j.get("workplace", ""),
            "Seniority": j.get("seniority_level", ""),
            "Min Exp (Years)": exp.get("min"),
            "Max Exp (Years)": exp.get("max"),
            "Education": j.get("education_level", ""),
            "Is Tech Job": j.get("is_tech_job", True),
            "Matched Tracks": ", ".join(j.get("matched_tracks") or []),
            "Matched Skill Tracks": ", ".join(j.get("matched_skill_tracks") or []),
            "Skills": ", ".join(j.get("skills_and_tools") or []),
            "Skills Source": j.get("skills_source", ""),
            "Salary Min": sal.get("min"),
            "Salary Max": sal.get("max"),
            "Salary Currency": sal.get("currency"),
            "Apply On Platform": j.get("apply_on_platform"),
            "Company Apply URL": j.get("company_apply_url"),
            "Date Posted": j.get("date_posted", ""),
            "Is Active": j.get("is_active", True),
            "URL": j.get("url", ""),
        })
    pd.DataFrame(flat_records).to_csv(csv_path, index=False)
    print(f"[Saved] Exported updated CSV: {csv_path.name}")


def pick_diverse_sample(jobs: list[dict]) -> list[int]:
    """Selects 8 diverse job indices covering every bug & edge case."""
    picked: list[int] = []
    used: set[int] = set()

    def add_first(predicate):
        for i, j in enumerate(jobs):
            if i not in used and predicate(j):
                picked.append(i)
                used.add(i)
                return

    # 1) C++ job missed by old \b regex
    add_first(lambda j: "C++" not in (j.get("skills_and_tools") or []) and re.search(r"(?<![A-Za-z0-9_])C\+\+(?![A-Za-z0-9_])", j.get("details") or "", re.I))
    # 2) C# job missed by old \b regex
    add_first(lambda j: "C#" not in (j.get("skills_and_tools") or []) and re.search(r"(?<![A-Za-z0-9_])C#(?![A-Za-z0-9_])", j.get("details") or "", re.I))
    # 3) .NET job missed by old \b regex
    add_first(lambda j: ".NET" not in (j.get("skills_and_tools") or []) and re.search(r"(?<![A-Za-z0-9_])\.NET(?![A-Za-z0-9_])", j.get("details") or "", re.I))
    # 4) UI/UX job with 0 skills
    add_first(lambda j: not j.get("skills_and_tools") and "ui/ux" in (j.get("title") or "").lower() and len(j.get("details") or "") > 150)
    # 5) Mobile / Ionic / Flutter job with 0 skills
    add_first(lambda j: not j.get("skills_and_tools") and any(k in (j.get("title") or "").lower() for k in ("ionic", "flutter", "mobile")) and len(j.get("details") or "") > 150)
    # 6) Data / BI job with 0 skills
    add_first(lambda j: not j.get("skills_and_tools") and "analyst" in (j.get("title") or "").lower() and len(j.get("details") or "") > 150)
    # 7) Non-tech noise job (e.g. Tenant Relations Manager)
    add_first(lambda j: "tenant" in (j.get("title") or "").lower() or "relations" in (j.get("title") or "").lower())
    # 8) Wuzzuf job
    add_first(lambda j: j.get("platform") == "wuzzuf" and len(j.get("details") or "") > 200)

    return picked


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Enrich CareerGap jobs_data.json with local Ollama skill extraction & v3 roadmap links."
    )
    parser.add_argument("--input", type=Path, default=JOBS_JSON_FILE, help="Path to jobs_data.json")
    parser.add_argument("--model", default=DEFAULT_OLLAMA_MODEL, help=f"Ollama model (default: {DEFAULT_OLLAMA_MODEL})")
    parser.add_argument("--ollama-url", default=DEFAULT_OLLAMA_URL, help="Ollama /api/chat endpoint")
    parser.add_argument("--limit", type=int, default=None, help="Max number of jobs to process in this run")
    parser.add_argument("--save-every", type=int, default=20, help="Save checkpoint every N processed jobs")
    parser.add_argument("--only-zero-skills", action="store_true", help="Only process jobs currently having 0 skills")
    parser.add_argument("--force", action="store_true", help="Re-process jobs even if already enriched")
    parser.add_argument("--no-llm", action="store_true", help="Run fixed regex + v3 roadmap bridge only (no Ollama)")
    parser.add_argument("--dry-run", action="store_true", help="Print results without modifying jobs_data.json")
    parser.add_argument("--sample-test", action="store_true", help="Dry-run on 8 diverse real jobs (C++, C#, .NET, 0-skill, non-tech)")
    args = parser.parse_args()

    if not args.input.exists():
        sys.exit(f"Error: {args.input} not found.")

    use_llm = not args.no_llm
    dry_run = args.dry_run or args.sample_test
    target_source = f"llm:{args.model}" if use_llm else "regex_fallback"

    catalog = get_roadmap_catalog()
    print("=" * 65)
    print(f"CareerGap Job Enricher | mode={'LLM (' + args.model + ')' if use_llm else 'Fixed Regex'}")
    print(f"v3 Roadmap Catalog: {len(catalog.role_tracks)} role tracks, {len(catalog.skill_tracks)} skill tracks")
    print("=" * 65)

    if use_llm:
        ok, msg = check_ollama_available(ollama_url=args.ollama_url, model=args.model)
        if not ok:
            sys.exit(f"Error: {msg}\nStart Ollama (`ollama serve`) or run with --no-llm for fixed-regex mode.")
        print(f"✓ {msg}")

    jobs = json.loads(args.input.read_text(encoding="utf-8"))
    print(f"Loaded {len(jobs)} jobs from {args.input.name}.")

    if args.sample_test:
        target_indices = pick_diverse_sample(jobs)
    else:
        target_indices = []
        for idx, job in enumerate(jobs):
            if not args.force and job.get("skills_source") == target_source:
                continue
            if args.only_zero_skills and job.get("skills_and_tools"):
                continue
            target_indices.append(idx)
        if args.limit is not None:
            target_indices = target_indices[:args.limit]

    if not target_indices:
        print("Nothing left to enrich — all matching jobs are already up to date!")
        return

    print(f"Processing {len(target_indices)} job(s){' [DRY RUN — no files modified]' if dry_run else ''}...\n")

    processed = 0
    tech_count = 0
    nontech_count = 0
    start_time = time.time()

    try:
        for step, idx in enumerate(target_indices, start=1):
            job = jobs[idx]
            title = job.get("title") or ""
            details = job.get("details") or ""
            old_skills = job.get("skills_and_tools") or []
            # If a job has no description text at all, preserve existing platform tags
            extra = old_skills if not details.strip() else None

            t0 = time.time()
            intel = extract_job_intelligence(
                title=title,
                description=details,
                extra_skills=extra,
                use_llm=use_llm,
                model=args.model,
                ollama_url=args.ollama_url,
                catalog=catalog,
            )
            dt = time.time() - t0

            if intel["is_tech_job"]:
                tech_count += 1
            else:
                nontech_count += 1

            status = "TECH" if intel["is_tech_job"] else "NON-TECH"
            print(f"[{step}/{len(target_indices)}] ({dt:.2f}s) [{status}] {job.get('platform')}:{job.get('job_id')} — {title}")
            if dry_run or args.sample_test:
                print(f"    OLD skills ({len(old_skills)}): {old_skills}")
                print(f"    NEW skills ({len(intel['skills_and_tools'])}): {intel['skills_and_tools']}")
                print(f"    v3 tracks : roles={intel['matched_tracks']} | skill_tracks={intel['matched_skill_tracks']}")
                linked_preview = [f"{x['skill']}->{x['track']}" for x in intel["roadmap_skill_links"][:6]]
                print(f"    v3 links  : {len(intel['roadmap_skill_links'])} matched ({', '.join(linked_preview)})")
            else:
                print(f"    skills: {len(old_skills)} -> {len(intel['skills_and_tools'])} | tracks: {intel['matched_tracks']} | links: {len(intel['roadmap_skill_links'])}")

            if not dry_run:
                job["is_tech_job"] = intel["is_tech_job"]
                job["skills_and_tools"] = intel["skills_and_tools"]
                job["matched_tracks"] = intel["matched_tracks"]
                job["matched_skill_tracks"] = intel["matched_skill_tracks"]
                job["roadmap_skill_links"] = intel["roadmap_skill_links"]
                job["skills_source"] = intel["skills_source"]

            processed += 1
            if not dry_run and processed % args.save_every == 0:
                atomic_write_json(args.input, jobs)
                elapsed = time.time() - start_time
                rate = processed / max(elapsed, 0.001)
                remaining = (len(target_indices) - processed) / max(rate, 0.001)
                print(f"  [Checkpoint saved: {processed}/{len(target_indices)} | ~{remaining/60:.1f} min remaining]")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        if not dry_run and processed > 0:
            atomic_write_json(args.input, jobs)
            print(f"[Saved] Progress saved after {processed} jobs. Run again to resume!")
        return

    elapsed = time.time() - start_time
    if not dry_run:
        atomic_write_json(args.input, jobs)
        print(f"\n[Saved] Updated {args.input.name} ({processed} jobs enriched).")
        if args.input.resolve() == JOBS_JSON_FILE.resolve():
            export_csv(jobs, JOBS_CSV_FILE)

    print("\n" + "=" * 65)
    print(f"DONE: {processed} jobs processed in {elapsed:.1f}s ({elapsed/max(processed,1):.2f}s/job)")
    print(f"Tech jobs: {tech_count} | Non-tech filtered: {nontech_count}")
    print("=" * 65)


if __name__ == "__main__":
    main()
