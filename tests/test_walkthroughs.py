"""Test the settings, calculations and decision paths used by both editions."""
from decimal import Decimal
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


def pages(section):
    for root in (ROOT, ROOT / "en"):
        path, = root.glob("[0-9]*/" + section + "_*.md")
        yield path.read_text(encoding="utf-8")


class Walkthroughs(unittest.TestCase):
    def test_model_override_includes_an_owner(self):
        for page in pages("4.3"):
            example, = [block for block in re.findall(r"```javascript\n(.*?)```", page, re.S)
                        if "assistant:" in block and "fast:" in block]
            self.assertRegex(example, r'agents:\s*\{\s*ownership:\s*"explicit",\s*entries:')

    def test_chat_selection_distinguishes_api_from_cli(self):
        for section in ("4.4", "10.6", "11.3"):
            for page in pages(section):
                with self.subTest(section=section):
                    self.assertRegex(page, r"v2026\.12\.18[^\n]*API[^\n]*CLI")

    def test_alias_changes_are_versioned(self):
        for page in pages("14.1"):
            for name in ("opus", "sonnet"):
                row, = [line for line in page.splitlines()
                        if line.startswith("| Claude " + name.title() + " 5.5 |")]
                self.assertIn("v2026.12.17", row)
                self.assertIn("5.6", row)

    def test_litellm_example_exceeds_budget_on_settlement(self):
        for cost, tree in zip(pages("14.3"), pages("15.2")):
            key = re.search(r"\{[^{}\n]*\"max_budget\"[^{}\n]*\}", tree)
            cap = Decimal(json.loads(key.group())["max_budget"])
            used, charge, settled = map(Decimal, re.findall(r"\$(\d+\.\d{2})", cost.split("fail_closed_budget_enforcement")[0])[-3:])
            self.assertLess(used, cap)
            self.assertGreater(charge, cap - used)
            self.assertEqual(used + charge, settled)
            self.assertIn("fail_closed_budget_enforcement", cost)
            self.assertIn("disable_budget_reservation", cost)

    def test_two_budget_reset_times(self):
        for tree in pages("15.2"):
            self.assertIn("budget_reset_at", tree)
            self.assertIn("00:00 UTC", tree)

    def test_support_tools_are_allowed(self):
        for page in pages("13.2"):
            allowlists = [json.loads(value) for value in re.findall(r'"allow":\s*(\[[^\]]+\])', page)]
            self.assertIn(["memory_search"], allowlists)
            self.assertIn(["memory_search", "escalate_to_human", "zendesk_ticket_create"], allowlists)

    def test_job_acceptance_checks_the_tool(self):
        for page in pages("13.1"):
            self.assertRegex(page, r"cron run <jobId> --wait[\s\S]*?sessionId[\s\S]*?github_pr_analyzer")

    def test_request_ranges_are_disjoint(self):
        for page in pages("14.4"):
            limits = re.findall(r'Q -->\|"([^"]+)"\|', page)
            self.assertEqual(["≤ 200", "> 200, ≤ 10K", "> 10K"], limits)

    def test_request_charges_cover_the_entire_turn(self):
        for page in pages("14.4"):
            self.assertIn("Latest run", page)

    def test_per_request_cost_amortizes_shared_monthly_costs(self):
        for page in pages("14.2"):
            model = page.split("### 14.2.3 ")[1].split("### 14.2.4 ")[0]
            self.assertRegex(model, r"÷ (?:月请求数|monthly requests)")
            example = page.split("### 14.2.4 ")[1].split("### 14.2.5 ")[0].replace(",", "")
            total, = re.findall(r"\| \*\*\$(\d+\.\d+)\*\* \|", example)
            average, = re.findall(r"≈ (0\.\d+)", example)
            self.assertEqual(Decimal(average), round(Decimal(total) / 150_000, 5))

    def test_arrivals_count_intervals_after_first_token(self):
        for page in pages("14.2"):
            formula, = re.findall(r"^\$\$T_\{llm\} = (.+?)\$\$$", page, re.M)
            self.assertEqual(r"T_{ttft} + (k-1) \times T_{itl}", formula)
            self.assertIn("120 ms", page)

    def test_exact_scheduling(self):
        for page in pages("8.3"):
            self.assertRegex(page, r"--cron[^\n]*--exact")

    def test_deduplication_survives_temporary_absences(self):
        for page in pages("8.3"):
            self.assertIn("`seen`", page)
            self.assertIn("`previous`", page)
            trace = re.findall(r"`([A-C]+)`", page)
            self.assertEqual(["A", "AB", "AC", "ABC"], trace)
            seen = set(trace[0])
            for current, expected in zip(trace[1:], ("B", "C", "")):
                self.assertEqual(set(current) - seen, set(expected))
                seen.update(current)

    def test_concurrency_uses_the_lower_limit(self):
        for page in pages("7.4"):
            limits = [int(value) for value in re.findall(
                r"^\| `(?:maxChildrenPerAgent|maxConcurrent)` \| (\d+)", page, re.M)]
            self.assertEqual([5, 8], limits)
            self.assertEqual([6, 8], [max(x, 6) for x in limits])
            self.assertNotRegex(page, "须同时调整|raise both to increase")
        for page in pages("16.2"):
            self.assertNotRegex(page, "两个值都要调高|raise both values")

    def test_summary_links_target_the_english_site(self):
        intro = (ROOT / "README_en.md").read_text()
        for section in ("02_setup", "03_minimal_loop"):
            self.assertIn(f"(https://baohua.ai/books/openclaw_guide/en/{section}/index.html)", intro)
