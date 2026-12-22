"""Check rules that apply to OpenClaw commands and code blocks throughout the book."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted(p for p in ROOT.glob("[0-9]*/*.md")) + sorted((ROOT / "appendix").glob("*.md"))
FENCE = re.compile(r"^( *)```([\w-]*)[^\n]*\n(.*?)^\1```\s*$", re.M | re.S)
# These commands need exclusive access to the state directory and refuse to run beside a live Gateway.
OFFLINE = re.compile(r"openclaw (?:models status --probe|models auth order (?:set|clear)|memory (?:index|status --deep)|sandbox recreate)")
STOPPED = re.compile(r"gateway stop|停止|停掉|stop|维护|maintenance", re.I)
RETIRED = ("/subagents spawn", "/subagents kill", "ANNOUNCE_SKIP", "openclaw invoke", "diagnostics.logPath",
           "tools.orchestration", "google-antigravity", "reasoningEffort")


def pages():
    for page in PAGES:
        for path in (page, ROOT / "en" / page.relative_to(ROOT)):
            yield path.relative_to(ROOT), path.read_text(encoding="utf-8")


def blocks(text: str) -> list[tuple[str, str]]:
    return [(match[2], match[3]) for match in FENCE.finditer(text)]


def commands(body: str) -> list[str]:
    lines = (re.sub(r"(^|\s)#.*", "", line).rstrip() for line in body.splitlines())
    return [line for line in lines if line.strip()]


class OpenClawContractTests(unittest.TestCase):
    def test_retired_names_do_not_return(self):
        for path, text in pages():
            for name in RETIRED:
                with self.subTest(path=str(path), name=name):
                    self.assertNotIn(name, text)

    def test_offline_commands_mention_the_stopped_gateway(self):
        for path, text in pages():
            lines = text.splitlines()
            for number, line in enumerate(lines):
                if OFFLINE.search(line):
                    with self.subTest(path=f"{path}:{number + 1}"):
                        self.assertRegex("\n".join(lines[max(0, number - 8):number + 8]), STOPPED)

    def test_shell_blocks_keep_secrets_out_of_process_arguments(self):
        for path, text in pages():
            for language, body in blocks(text):
                if language == "bash":
                    with self.subTest(path=str(path)):
                        self.assertNotRegex(body, r"(?:-H|--header) ['\"]Authorization: Bearer \$")

    def test_json_blocks_parse(self):
        for path, text in pages():
            for language, body in blocks(text):
                if language == "json":
                    with self.subTest(path=str(path)):
                        json.loads(body)

    def test_both_editions_print_the_same_code_blocks(self):
        for page in PAGES:
            relative = page.relative_to(ROOT)
            chinese, english = (blocks(p.read_text(encoding="utf-8")) for p in (page, ROOT / "en" / relative))
            with self.subTest(path=str(relative)):
                self.assertEqual([language for language, _ in chinese], [language for language, _ in english])
                for (language, left), (_, right) in zip(chinese, english):
                    if language == "bash":
                        self.assertEqual(len(commands(left)), len(commands(right)), left)


if __name__ == "__main__":
    unittest.main()
