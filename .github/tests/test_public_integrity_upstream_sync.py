"""Exercise the exact upstream-sync shell block with isolated fake GitHub/Git commands."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import textwrap
import unittest

FORK = "a" * 40
UPSTREAM = "b" * 40
OTHER = "c" * 40
MOCK = r'''#!/usr/bin/env python3
import json
import os
from pathlib import Path
import sys

a = sys.argv[1:]
kind = Path(sys.argv[0]).name
root = Path(os.environ["MOCK_ROOT"])
scenario = os.environ["SCENARIO"]
fork = "a" * 40
up = fork if scenario == "equal" else "b" * 40
other = "c" * 40
state = root / "snapshot"
with (root / "calls.jsonl").open("a") as log:
    log.write(json.dumps([kind, *a]) + "\n")
if kind == "git":
    if a[0] in ("remote", "fetch"):
        sys.exit(0)
    if a[0] == "rev-parse":
        print(fork if a[1] == "origin/main" else up)
        sys.exit(0)
    if a[:2] == ["merge-base", "--is-ancestor"]:
        if scenario == "ancestry_error":
            sys.exit(128)
        forward = scenario in ("forward", "observe_forward") and a[2:] == [fork, up]
        ahead = scenario == "ahead" and a[2:] == [up, fork]
        sys.exit(0 if forward or ahead else 1)
    if a[:2] == ["ls-remote", "origin"]:
        ref = a[2]
        if ref == "refs/heads/main":
            print((other if scenario == "stale_base" else fork) + "\t" + ref)
        elif state.exists():
            print(state.read_text() + "\t" + ref)
        sys.exit(0)
if kind == "gh":
    if a[:3] == ["api", "--method", "POST"]:
        expected = [
            "api", "--method", "POST", "repos/Footloose9/test-fork/git/refs",
            "-f", "ref=refs/heads/upstream-sync/" + up, "-f", "sha=" + up,
            "--silent",
        ]
        if a != expected or state.exists() or scenario == "api_failure":
            sys.exit(1)
        state.write_text(up)
        sys.exit(0)
    if a[:2] == ["pr", "list"]:
        if scenario in ("existing", "wrong_pr"):
            print(json.dumps({"number": 42, "headRefOid": other if scenario == "wrong_pr" else up}))
        sys.exit(0)
    if a[:2] == ["pr", "create"]:
        if "--draft" not in a or scenario == "pr_failure":
            sys.exit(1)
        sys.exit(0)
# Any unknown git or gh action, including push, fails closed.
sys.exit(97)
'''


def workflow_script():
    workflow = Path(__file__).resolve().parents[1] / "workflows" / "upstream-sync.yml"
    lines = workflow.read_text(encoding="utf-8").splitlines()
    start = lines.index("      - name: Compare and synchronize upstream")
    begin = lines.index("        run: |", start) + 1
    end = next(i for i in range(begin, len(lines)) if lines[i].startswith("      - name:"))
    return textwrap.dedent("\n".join(lines[begin:end])) + "\n"


class SyncTests(unittest.TestCase):
    def exercise(self, scenario, status=None, *, observe=False, failed=False, api=0, pr=0):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in ("git", "gh"):
                path = root / name
                path.write_text(MOCK, encoding="utf-8")
                path.chmod(0o755)
            if scenario in ("existing", "wrong_pr", "wrong_ref"):
                (root / "snapshot").write_text(OTHER if scenario == "wrong_ref" else UPSTREAM)
            env = {
                "PATH": str(root) + os.pathsep + os.environ["PATH"],
                "MOCK_ROOT": td,
                "SCENARIO": scenario,
                "RUNNER_TEMP": td,
                "GITHUB_STEP_SUMMARY": str(root / "summary"),
                "GITHUB_REPOSITORY": "Footloose9/test-fork",
                "GITHUB_SERVER_URL": "https://github.com",
                "GITHUB_RUN_ID": "123",
                "UPSTREAM_REPOSITORY": "upstream/test-fork",
                "UPSTREAM_BRANCH": "main",
                "FORK_BRANCH": "main",
                "OBSERVE_ONLY": "true" if observe else "false",
            }
            result = subprocess.run(
                ["bash", "-c", workflow_script()], env=env,
                capture_output=True, text=True, timeout=30, check=False,
            )
            self.assertEqual(result.returncode != 0, failed, result.stderr)
            calls = [json.loads(line) for line in (root / "calls.jsonl").read_text().splitlines()]
            self.assertFalse(any(x[:2] == ["git", "push"] for x in calls))
            self.assertEqual(sum(x[:2] == ["gh", "api"] for x in calls), api)
            self.assertEqual(sum(x[:3] == ["gh", "pr", "create"] for x in calls), pr)
            if status is not None:
                receipt = json.loads((root / "upstream-sync" / "observation.json").read_text())
                self.assertEqual(receipt["status"], status)
                self.assertEqual(receipt["observe_only"], observe)
                if api or pr or scenario in ("existing", "wrong_ref", "wrong_pr"):
                    self.assertEqual(receipt["sync_branch"], "upstream-sync/" + UPSTREAM)

    def test_equal(self):
        self.exercise("equal", "up_to_date")

    def test_fork_ahead(self):
        self.exercise("ahead", "fork_ahead")

    def test_fast_forward_observe(self):
        self.exercise("observe_forward", "fast_forward_available", observe=True)

    def test_divergence_observe(self):
        self.exercise("diverged", "diverged", observe=True)

    def test_fast_forward_draft_not_main(self):
        self.exercise("forward", "fast_forward_required", api=1, pr=1)

    def test_divergence_draft(self):
        self.exercise("diverged", "diverged", api=1, pr=1)

    def test_existing_exact_snapshot_and_pr_reused(self):
        self.exercise("existing", "diverged")

    def test_wrong_snapshot_blocks_publication(self):
        self.exercise("wrong_ref", "diverged", failed=True)

    def test_wrong_pr_head_blocks_publication(self):
        self.exercise("wrong_pr", "diverged", failed=True)

    def test_stale_base_blocks_publication(self):
        self.exercise("stale_base", "diverged", failed=True, api=1)

    def test_branch_failure_retains_observation(self):
        self.exercise("api_failure", "diverged", failed=True, api=1)

    def test_pr_failure_retains_observation(self):
        self.exercise("pr_failure", "diverged", failed=True, api=1, pr=1)

    def test_ancestry_error_blocks_all_writes(self):
        self.exercise("ancestry_error", failed=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
