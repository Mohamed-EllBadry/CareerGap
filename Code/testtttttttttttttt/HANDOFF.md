# CareerGap Roadmap Handoff (updates made by gpt 6.2-sol)

**Date:** 2026-12-07
**Project dir:** `/home/mo2/Projects/CareerGap/Code/testtttttttttttttt/`
**Goal:** build a roadmap.sh-style platform from the scraped content and the site's saved graphs.

> **Where we stopped:** All **102 drafts** are regenerated (98 canonical tracks + 4 beginner variants), and a browser validator is available in [`Validation in new roadmaps/`](Validation%20in%20new%20roadmaps/). Seven automated tests pass, including the reviewed Frontend, Docker, Backend grouping, and Frontend Performance checks. The validator reports two source-graph edge references with missing endpoints (Data Analyst and UX Design); **35 tracks** still have generator flags in [`generated/EXCEPTIONS.md`](generated/EXCEPTIONS.md). The production platform, SQL database, importer, and API have **not** been built.

---

## 1. TL;DR

| Question | Answer |
|---|---|
| Is `roadmaps.zip` / `extracted_roadmaps.json` a good content source? | **Yes** — 98 tracks, 11,458 items with IDs, descriptions, typed resources. |
| Does it contain ordering? | **No** — no order/prerequisite/position fields anywhere. |
| Do the GitHub repos contain ordering? | **No** — content-only (verified both `nilbuild/developer-roadmap` and `kamranahmedse/developer-roadmap`). |
| Do forks/community repos contain reconstructed ordering? | **No reliable fork found** — top forks are old (2018–2022) translation snapshots, not ordering-bearing. |
| Is there a reliable way to get ordering? | **Yes** — `https://roadmap.sh/api/v1-official-roadmap/<slug>` returns the full graph (nodes + edges + layout). Used by roadmap.sh's own sync tooling. |
| Have we extracted it? | **Yes** — `roadmap_graphs.json` now contains all 98 tracks: 15,393 nodes, 5,026 edges. |
| Where is the latest output? | [`generated/ordered_roadmaps.json`](generated/ordered_roadmaps.json) (all 102 drafts) and [`generated/INDEX.md`](generated/INDEX.md) (browse by track). |
| How can I preview and validate it? | Open [`Validation in new roadmaps/index.html`](Validation%20in%20new%20roadmaps/index.html); see its `README.md` for how to run it. |
| Has SQL Server integration been built? | **No** — the design was discussed only. There is no database, importer, or API yet. |
| What changed in this update? | Restored 109 checklist items, corrected reviewed Frontend/Docker/Backend groupings, preserved solid paths through section labels, and reported 241 unplaced archived items by ID and reason. |

---

## 2. Files

Existing (do not regenerate unless needed):

| File | What it is |
|---|---|
| `roadmaps.zip` | Original scraped archive (11,665 md files, 98 track folders). |
| `extracted_roadmaps.json` | 21 MB normalized content: `{ tracks: [{ track, items: [{ id, slug, title, description, resources, source_file, original_markdown }] }] }`. **Content source.** |
| `extract_roadmaps.py` | Script that built `extracted_roadmaps.json` from the zip. |
| `developer-roadmap (just here for testing)/` | Clone of the content repo. Its `scripts/cleanup-orphaned-content.ts` revealed the official API. |

Graph and generator files:

| File | What it is |
|---|---|
| `fetch_roadmap_graphs.py` | Fetches roadmap.sh graphs and writes `roadmap_graphs.json`. Now preserves `todo` boxes as content and the item lists inside `checklist` boxes on future fetches. |
| `roadmap_graphs.json` | 9.8 MB merged graph dataset: per track → nodes (id, type, label, x/y, size, legend, href, item mapping) + edges (source, target, labels, `style`). |
| `best_practice_graphs.json`, `track_types.json` | Saved best-practice graphs and track classifications. |
| `embedded_checklists.json` | The 45 checklist items recovered from roadmap.sh by box ID for AWS, Git/GitHub Beginner, and LeetCode. |
| `build_dataset.py` → `roadmap_dataset.json` | Reconciles the snapshots, classifies checklist boxes in the older cache, and merges the recovered items. |
| `reviewed_layout.json` | Node-ID grouping corrections for Frontend, Docker, and Backend where the saved graph and layout alone are ambiguous. |
| `generate_roadmaps.py`, `test_generate_roadmaps.py` | Generate the full catalog and check reviewed groupings, checklist recovery, and catalog coverage (7 tests). |
| `Validation in new roadmaps/index.html` | Standalone browser preview/validator with category filters, graph/order views, internal roadmap links, and per-track/catalog-wide checks. |
| `Validation in new roadmaps/README.md` | How to run the preview with the saved JSON files. |

---

## 2b. Frontend ordering — validated (2026-12-07)

`frontend_order_draft.md` was checked against the live page and approved. Rules confirmed:

- Order = **solid arrows → vertical position → legend badges** (in that priority).
- Columns are **lanes/branches**, not a strict left-to-right sequence.
- `HTML`, `CSS`, `JavaScript` are **one summary box each** in frontend. Full lessons live in their own tracks: `html` (88 boxes), `css` (104), `javascript` (126).
- A lesson that links to another roadmap (422 boxes across 71 tracks) stays **one step** with a "go deeper" link. Do not inline the target track.
- `CSS Frameworks → Learn a Framework` (page order; no direct arrow between them).
- AI section: main spine `AI Assisted Coding → Prompting → Agents → MCP → Skills → Implementing AI`; `AI in Development` is a **side branch** holding `Learn the Basics` + AI practices.
- React is the default framework — the live page marks it `Personal Recommendation`.
- The SSR section repeats React/Vue/Angular/Svelte on purpose — keep them as **SSR options**.
- No loops in the frontend track.
- The older PDF is **not** authoritative: it has no AI section and contains topics removed from the live page (Qwik, BEM, Sass/PostCSS, Web Sockets, PRPL/RAIL, JWT/OAuth/SSO, etc.).

---

## 2c. Generator update — all 102 drafts regenerated

### What changed

- Main stages follow solid arrows, with vertical layout used to order stages that have no precedence relationship. The generator follows clear routes through structural labels and keeps **160** such stage links in the current output. Dashed arrows and layout alone do not create prerequisites.
- Frontend now places the five framework options under **Learn a Framework**, with React recommended, and keeps the repeated frameworks under **SSR** as a separate choice. **AI in Development** is a side branch, with **Learn the Basics** and **AI practices**. **CORS** sits under **Web Security**.
- Docker now groups **Bind Mounts** under **Data Persistence** and **Nomad**, **Docker Swarm**, and **Kubernetes** under **Deploying Containers**. Its Linux Fundamentals and Web Development background groups remain beside **Underlying Technologies**.
- Backend now groups **Database Migrations** under **Relational Databases**, alongside **N+1 Problem**. This is a reviewed grouping correction only; no source arrow was invented.
- Restored **64 `todo` boxes** from the existing graphs: AI and Data Scientist (19), OpenClaw (11), and Vibe Coding (34). Recovered **45 more items from 11 embedded checklists**: AWS (15), Git/GitHub Beginner (25), and LeetCode (5). Role and skill checklists are separate from numbered stages.
- The generated JSON records **241 unplaced archive entries**: 238 have no matching graph node and 3 match non-lesson boxes. Each record has its source ID, archive file and reason.

### Regenerate and verify

```bash
cd /home/mo2/Projects/CareerGap/Code/testtttttttttttttt
python3 -B build_dataset.py       # when graph inputs or the dataset builder change
python3 -B generate_roadmaps.py   # generate every JSON and Markdown draft
python3 -B -m unittest -v test_generate_roadmaps
```

Outputs:

- `generated/ordered_roadmaps.json` — `stages` and their `children`, `branches`, `checklists`, `background`, `unplaced_items`, and `exceptions`. `ordering.solid_links` records accepted links; `via` holds the IDs of any intervening structural nodes.
- `generated/md/<track>.md` — 102 readable drafts (98 canonical + 4 variants)
- `generated/INDEX.md` — every track with step/group counts and flags
- `generated/EXCEPTIONS.md` — 35 tracks with known data or ordering flags. The per-track Markdown and JSON list the unplaced IDs.

All **seven tests passed** after the update. The checks cover lesson IDs and unplaced-item reporting across all 102 entries. The following reviewed references and targeted grouping checks passed; the other tracks were generated and checked automatically:

- `frontend_order_draft.md` (role)
- `docker_order_draft.md` (skill)
- Backend grouping regression: **Database Migrations** sits under **Relational Databases** with **N+1 Problem**, without creating a prerequisite arrow
- `frontend_performance_best_practices_draft.md` (best-practice; all 40 items match their priority tiers)

---

## 2d. Browser validator and database planning

### Preview tool

- Tool: [`Validation in new roadmaps/index.html`](Validation%20in%20new%20roadmaps/index.html); instructions: [`Validation in new roadmaps/README.md`](Validation%20in%20new%20roadmaps/README.md).
- It reads `generated/ordered_roadmaps.json` and `roadmap_dataset.json`; it does not edit either source file. Start `python3 -m http.server 8000` from the project directory and open `http://localhost:8000/Validation%20in%20new%20roadmaps/`, or open the HTML directly and select both JSON files.
- Features: Role/Skill/Best-practice filters and search; saved graph with clickable nodes, pan/zoom; ordered stages, branches and checklists; internal links to another loaded roadmap; per-roadmap and all-catalog data checks. Checklist ticks are stored in the browser's local storage only.
- Browser smoke checks confirmed JSON loading, graph rendering and node selection, the learning-order view, and internal roadmap navigation. Catalog-wide validation found **two graph edges whose endpoint node is missing** (Data Analyst and UX Design; see section 5). Other generator flags and unplaced lessons are warnings for human review.
- The UI displays the source's full legend text when present. There is no universal mandatory/recommended field: a solid arrow is the primary flow, not proof of a strict prerequisite; dashed arrows are looser/optional/alternative relationships.

### SQL Server plan — not implemented yet

- SQL Server can store the ordered and graph documents as JSON text in `nvarchar(max)` columns with `ISJSON` checks; the backend parses them and returns JSON through API endpoints.
- A small first API could list roadmaps by category and return one roadmap by slug. Do not have the browser connect directly to SQL Server. Store user progress separately if/when accounts are added.
- No MSSQL instance/schema, importer, backend API, or app-to-API integration has been created. The existing viewer still reads the JSON files directly.

---

## 3. The key discovery

The content repo's own script calls:

```ts
// scripts/cleanup-orphaned-content.ts
const response = await fetch(
  `https://roadmap.sh/api/v1-official-roadmap/${slug}`,
);
```

That endpoint is public, unauthenticated, and returns plain JSON:

```json
{
  "_id": "...",
  "title": { "card": "AI Agents", "page": "AI Agents" },
  "slug": "ai-agents",
  "type": "skill",
  "status": "published",
  "nodes": [ { "id": "...", "type": "topic", "position": {"x": 0, "y": 0}, "data": { "label": "..." } } ],
  "edges": [ { "id": "...", "source": "<node-id>", "target": "<node-id>", "data": { "edgeStyle": "solid" } } ],
  "dimensions": { "width": 1100, "height": 3646 }
}
```

Verify quickly:

```bash
curl -s https://roadmap.sh/api/v1-official-roadmap/frontend | python3 -c "
import json,sys; d=json.load(sys.stdin)
print(d['slug'], len(d['nodes']), 'nodes', len(d['edges']), 'edges')"
```

### Why the join works

Graph node `id` == content file ID == `item.id` in `extracted_roadmaps.json`:

```
file: what-is-http@R12sArWVpbIs_PHxBqVaR.md
item.id: R12sArWVpbIs_PHxBqVaR
graph node id: R12sArWVpbIs_PHxBqVaR   ← exact match
```

So `roadmap_graphs.json` joins to `extracted_roadmaps.json` by `id` — no fuzzy title matching needed.

### Original graph snapshot results

```
Tracks written: 98  (failed: 0)
Graph nodes: 15,393
Graph edges: 5,026
Items matched to graph: 11,129 / 11,458 items with IDs (97.1%)
Content-only nodes: 11,184
Content-only edges: 3,939
Solid content edges: 1,020
```

### Slug overrides (already handled in the script)

| Archive track | Live slug | Why |
|---|---|---|
| `r` | `r-programming` | Site slug differs. |
| `cursor` | `grok-build` | `https://roadmap.sh/cursor` 301-redirects to `/grok-build`. 107/122 items matched. |

All other 96 tracks use the archive name as the slug.

---

## 4. Data semantics (important for ordering)

### Node types
`topic` (165), `subtopic` (821), `label` (93), `vertical` (66), `section` (56), `button` (56), `paragraph` (43), `horizontal` (38), `title` (8), `legend` (4), `linksgroup` (3) — counts across 7 sample tracks.

- **Learning content:** `topic`, `subtopic`, `todo`, and `checklist`. `todo` becomes a checklist item; `checklist` may contain its own item list.
- **Structural/decorative:** labels, sections, connectors, and other canvas elements. Some connect learning boxes: for example, `Learn a Framework → AI in Development → Learn the Basics`. The generator uses unambiguous solid routes through structural boxes that have one incoming and one outgoing solid link.
- `roadmap_dataset.json` has the updated `is_content` classification, including for nodes from the older `roadmap_graphs.json` snapshot.

### Edge styles
- `solid` — primary learning path / spine (e.g. `Internet → HTML`, `JavaScript → Version Control`).
- `dashed` — optional / alternative / "learn anytime" links (e.g. `Internet → What is HTTP?`, `CSS Frameworks → Tailwind`).

**Decided:** build the main path from `solid`; keep `dashed` as "recommended/optional" edges, not hard prerequisites.

### Node legends (free-text variants)
- `Personal Recommendation` / `Personal Recommendation (Opinion)` / `Personal Recommendation / Opinion`
- `Alternative Option` / `Alternative Option - Pick this or Purple` / `(Pick this or purple)`
- `Order not strict / Learn anytime` / `Order in Roadmap not Strict - Learn anytime` / `Order not strict on roadmap`

Normalize these (lowercase + keyword match) before using them as metadata.

### Layout
Node `position.x/y` and graph `dimensions` are present — this also gives you the visual layout that was previously listed as "missing". Positions are absolute graph coordinates (some negative).

---

## 5. Outstanding review

1. **Prioritize the flags for tracks you plan to publish.** Product Manager has 105 unplaced archive entries and a 39% graph match in the report. Cursor has 15 unplaced entries and is paired with the Grok Build graph; verify the content and graph describe the same track before publishing it.
2. **Check the BI Analyst cycle.** The generator ignores self-loops and drops a link to break `Correlation Analysis ↔ Inferential Statistics`; the exception report records that choice for review. BI Analyst also has 25 unplaced entries.
3. **Verify layout-only tracks against the page.** AI and Data Scientist, Engineering Manager, and Code Review need a visual check if selected for launch. Code Review has an index-only archive; its draft uses graph labels.
4. **Review unplaced items by ID.** Confirm whether each relevant archive entry is obsolete, belongs to a different track, or should be matched to the current graph. The 241 figure is for the generated catalog, with the reconciled track list and restored checklist content.
5. **Fix two dangling source-graph edges found by the HTML validator.** Data Analyst edge `xy-edge__aopqiF0Svmpq94g6OQBX0x2-9sIP-jpNjtA1JPCBjTf-Hz2` points to missing node `aopqiF0Svmpq94g6OQBX0`; UX Design edge `xy-edge__dgBELpFRvRO_7ir0y0AtXx2-0vLaVNJaJSHZ_bHli6Qzsw1` points to missing node `dgBELpFRvRO_7ir0y0AtX`. Confirm against the source before removing or repairing either edge.

---

## 6. Resume here

1. Open [`Validation in new roadmaps/README.md`](Validation%20in%20new%20roadmaps/README.md) to start the preview. It loads the latest ordered catalog and source graph; use the Data checks view to inspect warnings and the two dangling graph edges.
2. Open [`generated/INDEX.md`](generated/INDEX.md) and [`generated/EXCEPTIONS.md`](generated/EXCEPTIONS.md) to review other tracks. Frontend, Docker, Backend grouping, and Frontend Performance have targeted automated checks, but they are not a guarantee that every track has been manually verified against the live site.
3. To change grouping or generation, edit the ID-based reviewed layout/generator, regenerate as in section 2c, and rerun all seven tests. Do not invent solid prerequisites when the source has no such arrow; record reviewed layout overrides separately.
4. After the data review, the next engineering milestone can be the SQL Server schema/importer and a read API. The current viewer is static and does not connect to a database. User auth and progress tracking remain later work.

---

## 7. Quick reference

| Thing | Value |
|---|---|
| Graph API | `https://roadmap.sh/api/v1-official-roadmap/<slug>` |
| PNG export (for visual checks) | `https://roadmap.sh/roadmaps/<slug>.png` |
| Frontend page data (fallback/Remix) | `https://roadmap.sh/<slug>.data` (turbo-stream encoded, needs decoder) |
| Secret-gated topics API | `https://roadmap.sh/api/v1-list-official-roadmap-topics/<roadmapId>?secret=...` — **not needed**, ignore |
| Content source | `extracted_roadmaps.json` |
| Graph source | `roadmap_graphs.json` |
| Reconciled dataset | `roadmap_dataset.json` (98 canonical + 4 variants; type, nodes, edges) |
| Variants and alias | `backend-beginner`, `devops-beginner`, `frontend-beginner`, and `git-github-beginner` point to their parent tracks; `r` is an alias for `r-programming`. |
| Build dataset script | `build_dataset.py` |
| Generate all orders | `python3 generate_roadmaps.py` |
| Generated output | `generated/ordered_roadmaps.json`, `generated/md/*.md`, `generated/INDEX.md`, `generated/EXCEPTIONS.md` |
| Validation UI | `Validation in new roadmaps/index.html` (instructions in sibling `README.md`) |
| Database/API status | SQL Server JSON-column approach discussed; schema, importer, and backend API not implemented |
| Join key | `node.id == item.id` (hash after `@` in filename) |
| Node content types | `topic`, `subtopic`, `todo`, `checklist` |
| Edge styles | `solid` = primary, `dashed` = optional/alternative |
| Site categories | 31 `role` + 62 `skill` + 5 `best-practice` (canonical) |
| Original graph snapshot | 98 archive tracks · 15,393 nodes · 5,026 edges · 11,129/11,458 items matched |

---

## 8. Things that were ruled out (don't waste time)

- **GitHub repo ordering:** `nilbuild/developer-roadmap` contains only `roadmaps/<track>/content/*.md`; no `meta.json`, no order, no prerequisites, no edges. The interactive graph is DB state.
- **Forks:** top forks of `kamranahmedse/developer-roadmap` are translation snapshots from 2018–2022 (Chinese, Korean, Turkish, Portuguese, Arabic, …). Checked via GitHub API; no reconstructed graph/ordering.
- **Community projects:** GitHub search for roadmap.sh API/scraper/graph tools returned only unrelated practice projects. Web search was unavailable (HTTP 402 in this environment).
- **HTML scraping:** the page embeds no graph JSON; it loads via Remix loader data. The official JSON API is far cleaner — use it.

---

## 9. Risks / notes

- The API is public but **undocumented/internal**; it can change or rate-limit. Keep `roadmap_graphs.json` as a snapshot; re-fetch deliberately, not per page load.
- Respect roadmap.sh's terms/robots and rate limits. The fetch script uses 4 workers and retries; don't increase aggressively.
- Graph node `oldId` is legacy and does **not** match current content IDs — join on `id`, not `oldId`.
- Labels are not unique across tracks; only join within a track, or key by `(track, id)`.
- **`cursor` track is now `grok-build` on the live site** — `https://roadmap.sh/cursor` redirects to `/grok-build`. The archive content is Cursor CLI, while the fetched graph title is "Grok Build". Review the mismatch before publishing.
- `title` is an object `{card, page}`; use `page` (fallback `card`).
- Some graph nodes are buttons linking to other roadmaps/project ideas — not topics. Filter with `is_content`.
- This handoff contains **no secrets or API keys**.

---

## 10. Open questions for the user

1. **Graph repair:** after checking the roadmap source, should each dangling edge be removed or should its missing endpoint be restored?
2. **Launch set:** which tracks should be manually verified next using the browser validator?
3. **SQL Server implementation:** confirm backend language/framework before creating the schema, importer, and read API.
