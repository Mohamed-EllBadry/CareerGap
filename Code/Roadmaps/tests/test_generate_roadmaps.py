import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
FIXTURES_DIR = TESTS_DIR / "fixtures"
SCRIPTS_DIR = TESTS_DIR.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import generate_roadmaps as generator


def labels(sections):
    return [section["label"] for section in sections]


def draft_stage_labels(filename):
    draft = (FIXTURES_DIR / filename).read_text(encoding="utf-8").split("## Answers used", 1)[0]
    return re.findall(r"^\d+\. \*\*(.+?)\*\*", draft, re.MULTILINE)


class RoadmapGenerationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dataset = json.loads(generator.DATASET.read_text(encoding="utf-8"))
        cls.tracks = {track["track"]: track for track in dataset["tracks"]}
        cls.items = generator.load_items()
        reviewed = json.loads(generator.REVIEWED_LAYOUT.read_text(encoding="utf-8"))
        cls.ordered = {
            slug: generator.order_track(track, cls.items.get(slug, {}), reviewed.get(slug, {}))
            for slug, track in cls.tracks.items()
        }

    def test_frontend_matches_reviewed_order_and_branches(self):
        result = self.ordered["frontend"]
        main_path = [
            label for label in draft_stage_labels("frontend_order_draft.md")
            if label not in ("Learn the Basics", "AI practices", "Framework + meta-framework paths")
        ]
        self.assertEqual(labels(result["stages"]), main_path)
        self.assertEqual(result["background"], [])
        stages = {section["label"]: section for section in result["stages"]}

        frameworks = stages["Learn a Framework"]
        self.assertEqual(frameworks["selection"], "choose_one")
        self.assertEqual(labels(frameworks["children"]), ["React", "Vue.js", "Angular", "Svelte", "Solid JS"])
        self.assertEqual(frameworks["children"][0]["legend"], "Personal Recommendation")
        ssr = stages["SSR"]
        self.assertEqual(ssr["selection"], "choose_one")
        self.assertEqual(labels(ssr["children"]), ["React", "Vue.js", "Angular", "Svelte"])
        self.assertNotEqual(ssr["children"][0]["id"], frameworks["children"][0]["id"])
        self.assertEqual(labels(ssr["children"][1]["children"]), ["Nuxt.js"])
        self.assertEqual(labels(ssr["children"][3]["children"]), ["SvelteKit"])
        self.assertEqual(labels(stages["Web Security"]["children"]), ["CORS", "HTTPS", "CSP", "OWASP Risks"])
        self.assertEqual(stages["Web APIs"]["children"], [])

        branch, = result["branches"]
        self.assertEqual(branch["label"], "AI in Development")
        self.assertEqual(branch["after_stage_id"], frameworks["id"])
        basics, practices = branch["children"]
        self.assertEqual(basics["label"], "Learn the Basics")
        self.assertEqual(labels(basics["children"]), ["How LLMs work", "AI vs Traditional Coding", "Applications"])
        self.assertEqual(practices["label"], "AI practices")
        self.assertEqual(labels(practices["children"]), ["Code Reviews", "Refactoring", "Docs Generation"])
        self.assertIn(
            {"source": frameworks["id"], "target": basics["id"], "via": [branch["id"]]},
            result["ordering"]["solid_links"],
        )

    def test_docker_matches_reviewed_order_and_grouping(self):
        result = self.ordered["docker"]
        self.assertEqual(labels(result["stages"]), draft_stage_labels("docker_order_draft.md"))
        stages = {stage["label"]: labels(stage["children"]) for stage in result["stages"]}
        self.assertEqual(stages["Data Persistence"], ["Ephemeral Container Filesystem", "Volume Mounts", "Bind Mounts"])
        self.assertEqual(stages["Container Security"], ["Image Security", "Runtime Security"])
        self.assertEqual(stages["Docker CLI"], ["Images", "Containers", "Volumes", "Networks"])
        self.assertEqual(stages["Deploying Containers"], ["Nomad", "Docker Swarm", "Kubernetes", "PaaS Options"])
        self.assertEqual(result["background_after_stage"], 2)
        self.assertEqual(
            Counter(item["background_group"] for item in result["background"]),
            {"Linux Fundamentals": 4, "Web Development": 2},
        )

    def test_backend_migrations_group_under_relational_databases_without_inventing_an_edge(self):
        result = self.ordered["backend"]
        stages = {stage["label"]: stage for stage in result["stages"]}
        relational = stages["Relational Databases"]
        repo_hosting = stages["Repo Hosting Services"]
        migration = next(child for child in relational["children"] if child["id"] == "MOLAXgs0CMCT7o84L0EaK")
        self.assertEqual(migration["title"], "Database Migrations")
        self.assertNotIn(migration["id"], {child["id"] for child in repo_hosting["children"]})
        self.assertIn("N+1 Problem", [child["label"] for child in relational["children"]])
        self.assertNotIn(
            {"source": relational["id"], "target": migration["id"], "via": []},
            result["ordering"]["solid_links"],
        )

    def test_frontend_performance_retains_all_reviewed_checklist_items(self):
        draft = (FIXTURES_DIR / "frontend_performance_best_practices_draft.md").read_text(encoding="utf-8")
        expected = {}
        for line in draft.splitlines():
            heading = re.fullmatch(r"## (.+) \(\d+ items\)", line)
            if heading:
                items = expected.setdefault(heading[1], [])
            elif line.startswith("- [ ] "):
                items.append(line[6:])

        result = self.ordered["frontend-performance-best-practices"]
        self.assertEqual(labels(result["stages"]), list(expected))
        self.assertEqual({group["label"]: labels(group["children"]) for group in result["stages"]}, expected)
        self.assertEqual(result["ordering"]["item_count"], 40)

    def test_recovered_checklists_are_separate_from_numbered_stages(self):
        expected_counts = {
            "ai-data-scientist": 19,
            "aws": 15,
            "git-github-beginner": 25,
            "leetcode": 5,
            "openclaw": 11,
            "vibe-coding": 34,
        }
        for slug, count in expected_counts.items():
            with self.subTest(track=slug):
                result = self.ordered[slug]
                items = [item for group in result["checklists"] for item in group["children"]]
                self.assertEqual(len(items), count)
                self.assertTrue(all(item["type"] == "checklist-item" for item in items))

    def test_catalog_places_every_saved_lesson_once_and_reports_unmatched_archive_items(self):
        self.assertEqual(len(self.ordered), 102)
        for slug, result in self.ordered.items():
            with self.subTest(track=slug):
                placed = Counter(
                    item["id"] for field in generator.SECTION_FIELDS
                    for item in generator.walk_sections(result[field])
                )
                nodes = self.tracks[slug]["nodes"]
                self.assertTrue(all(count == 1 for count in placed.values()))
                self.assertTrue({node["id"] for node in nodes if node["is_content"]} <= placed.keys())
                self.assertTrue({item["id"] for node in nodes for item in node.get("checklists", [])} <= placed.keys())
                self.assertEqual(
                    self.items.get(slug, {}).keys() - placed.keys(),
                    {item["id"] for item in result["unplaced_items"]},
                )

                stage_index = {stage["id"]: index for index, stage in enumerate(result["stages"])}
                for link in result["ordering"].get("solid_links", []):
                    source, target = link["source"], link["target"]
                    self.assertTrue({source, target} <= placed.keys())
                    if source in stage_index and target in stage_index:
                        self.assertLess(stage_index[source], stage_index[target])

    def test_ambiguous_connectors_do_not_create_ordering_rules(self):
        nodes = {key: {"type": "topic"} for key in ("a", "b", "c")}
        nodes["heading"] = {"type": "label"}
        edges = [{"source": "a", "target": "heading", "style": "solid"}]
        edges.extend({"source": "heading", "target": target, "style": "solid"} for target in ("b", "c"))
        self.assertEqual(generator.solid_bridges(nodes, edges, {"a", "b", "c"}), {})

        kept, dropped = generator.break_cycles({("b", "a"): ["heading"], ("a", "b"): []})
        self.assertEqual(kept, [("a", "b")])
        self.assertEqual(dropped, [("b", "a")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
