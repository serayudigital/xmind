#!/usr/bin/env python3
"""62 tests over the 9 XMind tools and the pack itself.

Standard library only. Run: python tests/test_tools.py
"""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, load_tool, run_tool, temp_file

scorer = load_tool("content_scorer")
hookscore = load_tool("hookscore")
linter = load_tool("caption_linter")
humanizer = load_tool("humanizer")
detector = load_tool("detector")
beats = load_tool("beats")
swipe = load_tool("swipe")
analytics = load_tool("analytics")
trends = load_tool("trend_analyzer")

with open(os.path.join(REPO, "intelligence", "scoring",
                       "dimensions.json")) as _f:
    DIMS = json.load(_f)
GOOD_POST = ("I charged for the formatting, not the work. Four hours "
             "a week of it.\nThe payment clause caused it. A "
             "template ended it.\nWhat line on your invoice would "
             "embarrass you if a client read it closely?")
BRAND = {"never": ["leverage"], "prohibited": ["guaranteed results"],
         "signature": []}

class TestScorer(unittest.TestCase):
    def test_good_post_scores_solid_or_better(self):
        r = scorer.score(GOOD_POST, "post", ["invoice"], DIMS, BRAND)
        self.assertGreaterEqual(r["overall"], 60)
        self.assertEqual(r["fails"], [])
    def test_seven_dimensions_present(self):
        r = scorer.score(GOOD_POST, "post", [], DIMS, BRAND)
        self.assertEqual(len(r["dimensions"]), 7)
    def test_weakest_component_named_with_fix(self):
        r = scorer.score(GOOD_POST, "post", [], DIMS, BRAND)
        self.assertTrue(r["weakest"]["label"])
        self.assertTrue(r["weakest"]["fix"])
    def test_placeholder_fails(self):
        r = scorer.score("We grew {{your number}} fast.", "post",
                         [], DIMS, BRAND)
        self.assertTrue(r["fails"])
    def test_prohibited_claim_fails(self):
        r = scorer.score("Guaranteed results for every client.",
                         "post", [], DIMS, BRAND)
        self.assertTrue(any("Prohibited" in f for f in r["fails"]))
    def test_never_say_word_fails(self):
        r = scorer.score("Leverage this template today.", "post",
                         [], DIMS, BRAND)
        self.assertTrue(any("Off-limits" in f for f in r["fails"]))
    def test_over_limit_post_fails(self):
        r = scorer.score("word " * 80, "post", [], DIMS, BRAND)
        self.assertTrue(any("280" in f for f in r["fails"]))
    def test_longform_not_limited(self):
        r = scorer.score("word " * 80, "longform", [], DIMS, BRAND)
        self.assertFalse(any("280" in f for f in r["fails"]))
    def test_weighted_length_link_counts_23(self):
        self.assertEqual(scorer.weighted_length(
            "see https://example.com/a/very/long/path/here"), 27)
    def test_cli_exit_code_gate(self):
        path = temp_file("Guaranteed results, {{your number}}.")
        proc = run_tool("content_scorer", [path, "--type", "post"])
        self.assertEqual(proc.returncode, 1)

class TestHookscore(unittest.TestCase):
    def test_cost_hook_classified(self):
        r = hookscore.score_hook("I paid four hours a week for "
                                 "formatting.")
        self.assertEqual(r["type"], "cost")
    def test_number_hook_classified(self):
        r = hookscore.score_hook("40 templates taught me one line "
                                 "matters.")
        self.assertEqual(r["type"], "number")
    def test_question_hook_classified(self):
        r = hookscore.score_hook("What line would embarrass you?")
        self.assertEqual(r["type"], "question")
    def test_greeting_scores_lower(self):
        good = hookscore.score_hook("I charged for the formatting, "
                                    "not the work.")
        bad = hookscore.score_hook("Hello everyone, just sharing "
                                   "some thoughts today.")
        self.assertGreater(good["score"], bad["score"])
    def test_weakest_property_named(self):
        r = hookscore.score_hook("Some thoughts on business.")
        self.assertIn(r["weakest"], r["parts"])
    def test_cli_ranks_hooks(self):
        proc = run_tool("hookscore", ["--hook",
                        "I charged for the formatting, not the work."])
        self.assertEqual(proc.returncode, 0)
        self.assertIn("cost", proc.stdout)

class TestLinter(unittest.TestCase):
    def test_good_post_ready(self):
        self.assertEqual(linter.lint(GOOD_POST)["status"], "READY")
    def test_over_limit_fails(self):
        self.assertEqual(linter.lint("word " * 80)["status"],
                         "REVISE")
    def test_hashtag_wall_fails(self):
        r = linter.lint("Post #one #two #three #four")
        self.assertEqual(r["status"], "REVISE")
    def test_one_hashtag_passes(self):
        r = linter.lint("One clause a week. #ContractClauses")
        self.assertEqual(r["status"], "READY")
    def test_bait_fails(self):
        r = linter.lint("Like if you agree with this take.")
        self.assertEqual(r["status"], "REVISE")
    def test_many_mentions_warn(self):
        r = linter.lint("Thanks @a @b @c @d for this.")
        self.assertTrue(any(c["check"] == "mentions" and
                            c["status"] == "WARN"
                            for c in r["checks"]))
    def test_link_without_context_warns(self):
        r = linter.lint("https://example.com/post")
        self.assertTrue(any(c["check"] == "link" and
                            c["status"] == "WARN"
                            for c in r["checks"]))
    def test_keywords_found(self):
        r = linter.lint(GOOD_POST, ["invoice"])
        self.assertTrue(any(c["check"] == "keywords" and
                            c["status"] == "PASS"
                            for c in r["checks"]))
    def test_placeholder_fails(self):
        self.assertEqual(linter.lint("Grew {{your number}}.")["status"],
                         "REVISE")

class TestHumanizerDetector(unittest.TestCase):
    def setUp(self):
        self.lexicon = humanizer.load_lexicon()
    def test_stock_phrase_removed(self):
        out, changes = humanizer.humanize(
            "Clients read one line. Let that sink in.", self.lexicon)
        self.assertNotIn("sink in", out.lower())
        self.assertTrue(changes)
    def test_slop_word_replaced(self):
        out, _ = humanizer.humanize("Leverage this template.",
                                    self.lexicon)
        self.assertIn("Use this template", out)
    def test_facts_untouched(self):
        out, _ = humanizer.humanize(
            "Four hours a week, 40 templates, one clause.",
            self.lexicon)
        self.assertIn("Four hours", out)
        self.assertIn("40 templates", out)
    def test_detector_flags_stock(self):
        r = detector.detect("This is huge. Let that sink in. "
                            "Read that again.", self.lexicon)
        self.assertGreaterEqual(r["score"], 50)
        self.assertEqual(r["verdict"], "generic")
    def test_detector_clean_post(self):
        r = detector.detect(GOOD_POST, self.lexicon)
        self.assertEqual(r["verdict"], "clean")
    def test_detector_rhythm(self):
        text = ("One line matters. Clients read it first. "
                "Templates bury it deep. Move it up now.")
        r = detector.detect(text, self.lexicon)
        self.assertEqual(r["sentences"], 4)
    def test_humanizer_cli(self):
        proc = run_tool("humanizer", ["-"],
                        stdin="Leverage the template.")
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Use the template", proc.stdout)

class TestBeats(unittest.TestCase):
    THREAD = ("First post names the payoff.\n---\n"
              "Second post adds the clause.\n---\n"
              "Final post delivers and asks once.")
    def test_splits_posts(self):
        self.assertEqual(beats.analyze(self.THREAD)["post_count"], 3)
    def test_blank_line_split(self):
        text = "Post one here.\n\nPost two here."
        self.assertEqual(beats.analyze(text)["post_count"], 2)
    def test_over_limit_flagged(self):
        text = "word " * 80
        r = beats.analyze(text)
        self.assertEqual(r["over_limit"], 1)
    def test_transition_flagged(self):
        text = ("A real first post with substance.\n---\nNext.\n"
                "---\nA real final post with the payoff.")
        r = beats.analyze(text)
        self.assertTrue(any("transition" in f
                            for f in r["posts"][1]["flags"]))
    def test_reading_time(self):
        r = beats.analyze(" ".join(["word"] * 150), wpm=150)
        self.assertEqual(r["reading_minutes"], 1.0)
    def test_target_fit(self):
        r = beats.analyze(self.THREAD, target=30)
        self.assertTrue(r["fits_target"])

SWIPE_TSV = ("author\tformat\tfirst_line\tviews\tlikes\treplies"
             "\treposts\tbookmarks\n"
             "@small\tpost\tA teardown with screenshots\t9000\t"
             "300\t80\t40\t120\n"
             "@small\tpost\tAn ordinary update\t1000\t20\t2\t1\t3\n"
             "@small\tthread\tA long thread\t2000\t50\t10\t5\t30\n"
             "@big\tpost\tA big account post\t50000\t900\t60\t"
             "80\t100\n"
             "@big\tpost\tAnother big post\t60000\t1000\t70\t"
             "90\t110\n")

class TestSwipe(unittest.TestCase):
    def setUp(self):
        self.result = swipe.analyze(swipe.read_tsv(SWIPE_TSV))
    def test_outlier_beats_raw_views(self):
        self.assertEqual(self.result["posts"][0]["author"], "@small")
    def test_author_median_used(self):
        top = self.result["posts"][0]
        self.assertEqual(top["author_median_views"], 2000)
        self.assertEqual(top["outlier"], 4.5)
    def test_formats_ranked(self):
        self.assertTrue(self.result["formats"])
    def test_markdown_output(self):
        md = swipe.to_markdown(self.result)
        self.assertIn("Swipe file", md)
        self.assertIn("@small", md)
    def test_cli_runs(self):
        path = temp_file(SWIPE_TSV, ".tsv")
        proc = run_tool("swipe", [path])
        self.assertEqual(proc.returncode, 0)
        self.assertIn("@small", proc.stdout)

ANALYTICS_TSV = (
    "date\tformat\tfirst_line\tviews\tlikes\treplies\treposts"
    "\tquotes\tbookmarks\tclicks\tprofile_clicks\tfollows\tscore\n"
    "2026-12-01\tthread\tThe clause thread\t10000\t400\t60\t"
    "50\t20\t300\t40\t200\t30\t82\n"
    "2026-12-02\tthread\tThe template thread\t8000\t300\t40\t"
    "35\t12\t220\t30\t150\t22\t78\n"
    "2026-12-03\tpost\tA single claim\t5000\t150\t45\t10\t4\t"
    "20\t5\t60\t6\t74\n"
    "2026-12-04\tpost\tA weak claim\t3000\t60\t8\t2\t0\t5\t"
    "1\t20\t1\t45\n"
    "2026-12-05\treply\tA useful reply\t2000\t80\t25\t3\t1\t"
    "15\t2\t90\t9\t80\n"
    "2026-12-06\treply\tAnother reply\t1500\t50\t15\t2\t0\t"
    "8\t1\t60\t5\t72\n")

class TestAnalytics(unittest.TestCase):
    def setUp(self):
        self.result = analytics.analyze(
            analytics.read_tsv(ANALYTICS_TSV))
    def test_formats_compared(self):
        formats = [f["format"] for f in self.result["formats"]]
        self.assertEqual(set(formats), {"thread", "post", "reply"})
    def test_rates_per_thousand(self):
        thread = [f for f in self.result["formats"]
                  if f["format"] == "thread"][0]
        self.assertGreater(thread["bookmarks_per_1000"], 20)
    def test_weakest_lever_named(self):
        self.assertIn(self.result["weakest_lever"],
                      self.result["levers_per_1000"])
    def test_small_sample_flagged(self):
        self.assertTrue(all(f["small_sample"]
                            for f in self.result["formats"]))
    def test_score_read_present(self):
        self.assertIsNotNone(self.result["score_read"])
        self.assertTrue(self.result["score_read"]["scores_paid_off"])
    def test_recommendation_given(self):
        self.assertTrue(self.result["recommendation"])
    def test_cli_runs(self):
        path = temp_file(ANALYTICS_TSV, ".tsv")
        proc = run_tool("analytics", [path])
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Recommendation", proc.stdout)

TREND_TSV = ("trend\ttype\tage_hours\tposts_seen\tmomentum"
             "\tpillar\n"
             "Tool pricing change\tbreaking\t2\t6\t5\tcontracts\n"
             "Old format meme\tformat\t72\t40\t2\tmemes\n"
             "Niche argument\ttopic\t10\t12\t3\tinvoicing\n")

class TestTrends(unittest.TestCase):
    def setUp(self):
        self.result = trends.analyze(trends.read_tsv(TREND_TSV),
                                     ["contracts", "invoicing"])
    def test_fresh_relevant_trend_first(self):
        self.assertEqual(self.result["trends"][0]["trend"],
                         "Tool pricing change")
    def test_old_crowded_trend_passes(self):
        last = self.result["trends"][-1]
        self.assertEqual(last["verdict"], "pass")
    def test_join_first_named(self):
        self.assertEqual(self.result["join_first"],
                         "Tool pricing change")
    def test_pillar_fit_scores(self):
        top = self.result["trends"][0]
        self.assertEqual(top["pillar_fit"], 100)
    def test_cli_runs(self):
        path = temp_file(TREND_TSV, ".tsv")
        proc = run_tool("trend_analyzer",
                        [path, "--pillars", "contracts,invoicing"])
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Join first", proc.stdout)

class TestPack(unittest.TestCase):
    def skill_dirs(self):
        base = os.path.join(REPO, "skills")
        return sorted(d for d in os.listdir(base)
                      if os.path.isdir(os.path.join(base, d)))
    def test_twenty_four_skills(self):
        self.assertEqual(len(self.skill_dirs()), 24)
        self.assertIn("x-core", self.skill_dirs())
    def test_frontmatter_parses_and_matches(self):
        for name in self.skill_dirs():
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"), encoding="utf-8").read()
            m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---",
                         text)
            self.assertIsNotNone(m, name)
            self.assertEqual(m.group(1).strip(), name)
            self.assertGreater(len(m.group(2)), 80, name)
    def test_tool_paths_named_exist(self):
        for name in self.skill_dirs():
            text = open(os.path.join(REPO, "skills", name, "SKILL.md"), encoding="utf-8").read()
            for path in re.findall(r"tools/[a-z_]+\.py", text):
                self.assertTrue(os.path.exists(
                    os.path.join(REPO, path)), (name, path))
    def test_intelligence_specs_valid(self):
        for layer in ("hooks", "retention", "seo", "trends",
                      "performance", "scoring"):
            folder = os.path.join(REPO, "intelligence", layer)
            files = [f for f in os.listdir(folder)
                     if f.endswith(".json")]
            self.assertEqual(len(files), 1, layer)
            json.loads(open(os.path.join(folder, files[0]), encoding="utf-8").read())
    def test_brand_memory_eleven_files(self):
        base = os.path.join(REPO, "shared", "brand-memory")
        count = sum(len([f for f in files if f.endswith(".md")])
                    for _, _, files in os.walk(base))
        self.assertEqual(count, 11)
    def test_plugin_and_readme_consistent(self):
        plugin = json.load(open(os.path.join(
            REPO, ".claude-plugin", "plugin.json")))
        market = json.load(open(os.path.join(
            REPO, ".claude-plugin", "marketplace.json")))
        self.assertEqual(plugin["name"], "xmind")
        self.assertEqual(market["plugins"][0]["name"], "xmind")
        readme = open(os.path.join(REPO, "README.md"),
                      encoding="utf-8").read()
        self.assertIn("assets/xmind.png", readme)
        self.assertIn("/plugin install xmind@serayu-mind", readme)
        for section in ("What makes it different", "Install",
                        "The skills", "The tools", "Tests",
                        "What this will not do", "Repository layout",
                        "License", "Developed by Serayu Digital",
                        "Smarter Agents. Better Social Media."):
            self.assertIn(section, readme)
    def test_no_em_dash_or_foreign_platform(self):
        banned = ["\u2014", "\u2013", "Threads", "Instagram",
                  "TikTok", "YouTube", "Facebook", "instamind",
                  "tubemind", "facemind", "threadmind", "ig-core",
                  "yt-core", "fb-core", "th-core", "topic tag"]
        for base, dirs, files in os.walk(REPO):
            if "tests" in base or "__pycache__" in base:
                continue
            for fname in files:
                if not fname.endswith((".md", ".json", ".py")):
                    continue
                text = open(os.path.join(base, fname),
                            encoding="utf-8").read()
                for word in banned:
                    self.assertNotIn(word, text,
                                     (fname, word))

if __name__ == "__main__":
    unittest.main(verbosity=1)
