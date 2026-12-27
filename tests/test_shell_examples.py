"""Run the shell commands printed in the book against stub tools and data."""

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = (ROOT, ROOT / "en")


def shell_block(edition: Path, section: str, marker: str) -> str:
    text = (edition / section).read_text(encoding="utf-8")
    blocks = [b for b in re.findall(r"```bash\n(.*?)```", text, re.S) if marker in b]
    if len(blocks) != 1:
        raise AssertionError(f"{edition.name}/{section}: {len(blocks)} blocks contain {marker!r}")
    return blocks[0]


@unittest.skipUnless(shutil.which("jq") and shutil.which("bash"), "needs bash and jq")
class ShellExampleTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.bin = Path(self.directory.name)

    def stub(self, name: str, body: str) -> None:
        path = self.bin / name
        path.write_text(f"#!/bin/bash\n{body}\n", encoding="utf-8")
        path.chmod(0o755)

    def run_shell(self, body: str, *args: str, **env: str) -> subprocess.CompletedProcess:
        path = f"{self.bin}{os.pathsep}{os.environ['PATH']}"
        return subprocess.run(["bash", "-c", body, "example", *args], env={**os.environ, "PATH": path, **env},
                              capture_output=True, text=True, timeout=30)

    def test_health_check_accepts_only_a_ready_gateway(self):
        self.stub("openclaw", 'printf "%s" "$STUB_OUTPUT"')
        cases = (('{"ok": true, "coreReady": true}', True), ('{"ok": true, "coreReady": false}', False),
                 ('{"ok": true}', False), ("", False))
        for edition in EDITIONS:
            command = shell_block(edition, "03_minimal_loop/3.2_diagnostics.md", "openclaw health --json")
            for output, ready in cases:
                with self.subTest(edition=edition.name, output=output):
                    result = self.run_shell(command, STUB_OUTPUT=output)
                    self.assertEqual(result.returncode == 0, ready)

    def test_security_audit_gate_fails_on_critical_findings(self):
        self.stub("openclaw", 'printf "%s" "$STUB_OUTPUT"')
        finding = lambda *levels: json.dumps({"findings": [{"severity": level} for level in levels]})
        cases = ((finding("warn", "info"), True), (finding(), True), (finding("warn", "critical"), False), ("", False))
        for edition in EDITIONS:
            command = shell_block(edition, "08_automation_ops/8.5_security_baseline.md", "all(.findings[]")
            for output, passed in cases:
                with self.subTest(edition=edition.name, output=output):
                    self.assertEqual(self.run_shell(command, STUB_OUTPUT=output).returncode == 0, passed)

    def test_port_check_lists_every_listener_beyond_loopback(self):
        header = "COMMAND PID USER FD TYPE DEVICE SIZE/OFF NODE NAME"
        row = "node 1 me 3u IPv4 0x1 0t0 TCP {} (LISTEN)"
        public = ["*:22", "0.0.0.0:80", "192.168.1.5:18789", "[::]:443", "[fe80::1]:9000", "[2001:db8::1]:8080"]
        local = ["127.0.0.1:18789", "[::1]:18789"]
        self.stub("sudo", 'exec "$@"')
        self.stub("lsof", 'printf "%s\\n" "$STUB_OUTPUT"')
        for edition in EDITIONS:
            block = shell_block(edition, "08_automation_ops/8.4_remote_access.md", "lsof")
            command = next(line for line in block.splitlines() if "lsof" in line)
            for addresses, expected in ((local + public, public), (local, [])):
                with self.subTest(edition=edition.name, addresses=addresses):
                    output = "\n".join([header, *map(row.format, addresses)])
                    result = self.run_shell(command, STUB_OUTPUT=output)
                    self.assertEqual([line.split()[8] for line in result.stdout.splitlines()], expected)

    def test_snapshot_comparison_fails_when_a_snapshot_is_missing_or_empty(self):
        for edition in EDITIONS:
            script = shell_block(edition, "12_extension_engineering/12.3_testing_debugging.md", "snapshot-diff.sh")
            for change, code in (("none", 0), ("changed", 1), ("empty", 1), ("both empty", 1), ("missing", 1)):
                with self.subTest(edition=edition.name, change=change), tempfile.TemporaryDirectory() as work:
                    old, new = Path(work, "old"), Path(work, "new")
                    for folder in (old, new):
                        folder.mkdir()
                        for name in ("tools.json", "plugins.json"):
                            (folder / name).write_text("{}\n", encoding="utf-8")
                    if change == "missing":
                        (old / "tools.json").unlink()
                        (new / "tools.json").unlink()
                    elif change == "both empty":
                        (old / "tools.json").write_text("", encoding="utf-8")
                        (new / "tools.json").write_text("", encoding="utf-8")
                    elif change != "none":
                        (new / "tools.json").write_text("" if change == "empty" else "[]\n", encoding="utf-8")
                    result = self.run_shell(script, str(old), str(new))
                    self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def test_environment_check_catches_provider_timeouts_with_or_without_auth(self):
        self.stub("node", "echo 26.15.1")
        self.stub("npm", "echo 11")
        self.stub("docker", "echo docker")
        self.stub("curl", """
case "$*" in
    *install.sh*) echo "install script: 200" ;;
    *) echo "llm provider: $PROVIDER_STATUS"
       if [ "$PROVIDER_STATUS" = 000 ]; then exit 28; fi ;;
esac
""")
        for edition in EDITIONS:
            script = shell_block(edition, "appendix/env_check.md", "command -v node")
            for key in ("", "placeholder-key"):
                for status in ("000", "401", "200"):
                    with self.subTest(edition=edition.name, auth=bool(key), status=status):
                        result = self.run_shell(script, OPENAI_API_KEY=key, PROVIDER_STATUS=status)
                        self.assertEqual(result.returncode, int(status == "000"))

    def test_environment_check_reports_node_lines_and_hides_the_key(self):
        self.stub("node", 'echo "$STUB_NODE"')
        self.stub("npm", "echo 11")
        self.stub("docker", "echo docker")
        self.stub("curl", 'printf "%s\\n" "$*" >> "$STUB_ARGS"; case "$*" in *"@-"*) cat > "$STUB_ARGS.stdin" ;; esac')
        unsupported = ("22.22.3", "23.1.0", "24.15.9", "25.9.0", "26.0.9")
        supported = ("24.16.0", "24.24.0", "26.1.0", "26.15.1", "27.0.0")
        for edition, warning in zip(EDITIONS, ("警告:", "Warning:")):
            script = shell_block(edition, "appendix/env_check.md", "command -v node")
            for version in unsupported + supported:
                with self.subTest(edition=edition.name, version=version):
                    log = self.bin / "curl-args"
                    result = self.run_shell(script, STUB_NODE=version, STUB_ARGS=str(log), OPENAI_API_KEY="placeholder-key")
                    self.assertEqual(warning in result.stdout, version in unsupported, result.stdout)
                    self.assertEqual(result.returncode, int(version in unsupported), result.stderr)
                    self.assertNotIn("placeholder-key", log.read_text(encoding="utf-8") + result.stdout)
                    self.assertIn("placeholder-key", Path(f"{log}.stdin").read_text(encoding="utf-8"))

    @unittest.skipUnless(shutil.which("node"), "node is required")
    def test_support_transform_masks_contacts_without_blocking(self):
        probe = """
const { default: transform } = await import(process.argv[1]);
const text = (message) => transform({ payload: { message } })?.message ?? null;
const started = Date.now();
text("a".repeat(200000));
console.log(JSON.stringify({
  masked: text("a.b@example.com 13812345678 +8613812345678"),
  order: text("订单 202613812345678"),
  empty: [text("  "), text(undefined)],
  ms: Date.now() - started,
}));
"""
        for edition in EDITIONS:
            with self.subTest(edition=edition.name):
                text = (edition / "13_practical_cases/13.2_customer_support_agent.md").read_text(encoding="utf-8")
                blocks = [b for b in re.findall(r"```javascript\n(.*?)```", text, re.S) if "[EMAIL_MASKED]" in b]
                self.assertEqual(len(blocks), 1)
                module = self.bin / f"support-{edition.name}.mjs"
                module.write_text(blocks[0], encoding="utf-8")
                result = subprocess.run(
                    ["node", "--input-type=module", "-e", probe, str(module)],
                    capture_output=True, text=True, timeout=60, check=True,
                )
                out = json.loads(result.stdout)
                self.assertIn("[EMAIL_MASKED] [PHONE_MASKED] [PHONE_MASKED]", out["masked"])
                self.assertIn("202613812345678", out["order"])
                self.assertEqual(out["empty"], [None, None])
                self.assertLess(out["ms"], 5000)

if __name__ == "__main__":
    unittest.main()
