"""Run the log and tool-policy commands printed in the book against stub data."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SECTION = "12_extension_engineering/12.3_testing_debugging.md"

STUB = r"""#!/bin/bash
line='"type":"log","level":"debug","subsystem":"agents/tool-policy","message":"tool policy removed 1 tool(s) via tools.deny: exec"'
case "$*" in
  "config validate" | "plugins doctor") echo ok ;;
  "config get tools.deny --json") echo "$STUB_DENY" ;;
  "logs --follow --json")
    echo "{$line,\"time\":\"2026-01-01T00:00:00.000Z\"}"
    sleep 3
    [ -z "$STUB_FRESH" ] || echo "{$line,\"time\":\"2026-01-01T00:01:00.000Z\"}"
    exec sleep 60 ;;
  *) echo "unexpected: $*" >&2; exit 64 ;;
esac
"""


def script(edition: Path) -> str:
    blocks = re.findall(r"```bash\n(.*?)```", (edition / SECTION).read_text(encoding="utf-8"), re.S)
    return next(block for block in blocks if "test-tool-chains.sh" in block)


@unittest.skipUnless(shutil.which("jq") and shutil.which("bash"), "needs bash and jq")
class ToolPolicyScriptTests(unittest.TestCase):
    def run_script(self, edition: Path, deny: str, fresh: bool = True) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as directory:
            stub = Path(directory) / "openclaw"
            stub.write_text(STUB, encoding="utf-8")
            stub.chmod(0o755)
            env = {
                **os.environ,
                "PATH": f"{directory}{os.pathsep}{os.environ['PATH']}",
                "DENIED_TOOL": "exec",
                "STUB_DENY": deny,
                "STUB_FRESH": "1" if fresh else "",
            }
            body = script(edition)
            self.assertEqual(body.count("SECONDS + 30"), 1)
            return subprocess.run(
                ["bash", "-c", body.replace("SECONDS + 30", "SECONDS + 6")], env=env, capture_output=True, text=True, timeout=50
            )

    def test_script_reads_the_policy_instead_of_status_output(self):
        for edition in (ROOT, ROOT / "en"):
            with self.subTest(edition=edition.name):
                passed = self.run_script(edition, '["write", "exec"]')
                self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)
                missing = self.run_script(edition, '["write"]')
                self.assertEqual(missing.returncode, 1, missing.stdout + missing.stderr)

    def test_records_from_before_the_run_do_not_count(self):
        for edition in (ROOT, ROOT / "en"):
            with self.subTest(edition=edition.name):
                stale = self.run_script(edition, '["exec"]', fresh=False)
                self.assertEqual(stale.returncode, 1, stale.stdout + stale.stderr)
                self.assertNotIn("All integration tests passed", stale.stdout)

    def test_fallback_filter_reads_nested_event_fields(self):
        # File logs keep structured arguments under numbered keys, not at the top level.
        raw = {"0": '{"subsystem":"model-fallback/decision"}', "time": "T", "message": "model fallback decision",
               "1": {"event": "model_fallback_decision", "runId": "r1", "decision": "candidate_failed", "reason": "timeout"},
               "2": "model fallback decision", "_meta": {"logLevelName": "WARN"}}
        lines = "\n".join(json.dumps({"type": "log", "raw": json.dumps(item)}) for item in (raw, {"0": "plain"}))
        for edition in (ROOT, ROOT / "en"):
            text = (edition / "10_agent_loop/10.6_streaming_retry.md").read_text(encoding="utf-8")
            program = re.search(r"openclaw logs --json --limit 500 \| jq -c '([^']+)'", text).group(1)
            with self.subTest(edition=edition.name):
                result = subprocess.run(["jq", "-c", program], input=lines, capture_output=True, text=True, check=True)
                self.assertEqual(json.loads(result.stdout), {
                    "time": "T", "event": "model_fallback_decision", "runId": "r1",
                    "decision": "candidate_failed", "reason": "timeout"})


if __name__ == "__main__":
    unittest.main()
