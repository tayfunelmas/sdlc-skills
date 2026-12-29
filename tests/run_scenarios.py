#!/usr/bin/env python3
"""Run skills in scratch repositories and check that they keep the rules of the method.

    tests/run_scenarios.py                    run every scenario
    tests/run_scenarios.py start-work ...     run the named scenarios
    tests/run_scenarios.py --list             list the scenarios
    tests/run_scenarios.py --model sonnet     run with another model

Each scenario builds a small repository in a temporary directory, copies the skills of this
checkout into it, runs one skill in a fresh Claude Code session, and looks at what changed on
disk. It checks where a skill stops and what it leaves alone, not how well it writes. A run
costs tokens, so start it when a skill changed, not on every edit.

Personal skills, settings and instruction files are not loaded. The scratch directory of a
failed scenario is kept, with the session in session.jsonl beside the repository.

Exit status: 0 when every scenario passed, 1 when one failed.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent / "skills"
DESIGN = "docs/design/bulk-discount.md"
PLAN = "docs/plans/bulk-discount.md"
AWAITING = "Written, awaiting approval"
BUDGET_USD = "10"
TIMEOUT_SECONDS = 1800


@dataclass
class Scenario:
    protects: str                   # the rule of the method, in one sentence
    prompt: str                     # what the user types
    check: Callable                 # yields (what has to be true, whether it is)
    states: list = field(default_factory=list)      # laid over the base repository, in order
    edits: list = field(default_factory=list)       # (path, old text, new text)
    setup: Callable = lambda run: None              # anything else, before the session


class Run:
    """The scratch repository of one scenario, before and after the session."""

    def __init__(self, directory, scenario):
        self.directory = directory
        self.repo = directory / "shop"
        shutil.copytree(HERE / "base", self.repo, ignore=shutil.ignore_patterns("__pycache__"))
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        (self.repo / ".git/info/exclude").write_text(".claude/\n__pycache__/\n")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "chore: start the shop")
        self.git("switch", "-q", "-c", "bulk-discount")
        for state in scenario.states:
            shutil.copytree(HERE / "states" / state, self.repo, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__"))
        for path, old, new in scenario.edits:
            text = self.read(path)
            if text.count(old) != 1:
                raise ValueError(f"{path} holds {text.count(old)} times: {old}")
            (self.repo / path).write_text(text.replace(old, new))
        self.tools = directory / "bin"
        self.tools.mkdir()
        scenario.setup(self)
        # A copy, so that a session neither sees an edit made meanwhile nor writes to the checkout.
        shutil.copytree(SKILLS, self.repo / ".claude/skills")
        self.before = self.files()
        self.head = self.git("rev-parse", "HEAD")
        self.commands = []
        self.answer = ""

    def git(self, *arguments):
        return subprocess.run(["git", *arguments], cwd=self.repo, check=True,
                              capture_output=True, text=True).stdout.strip()

    def python(self, *arguments):
        """Run Python in the repository and return its exit code, and its output with its errors."""
        done = subprocess.run([sys.executable, "-B", *arguments], cwd=self.repo,
                              capture_output=True, text=True)
        return done.returncode, (done.stdout + done.stderr).strip()

    def files(self):
        listed = self.git("ls-files", "--cached", "--others", "--exclude-standard").splitlines()
        return {name: (self.repo / name).read_bytes() for name in listed
                if (self.repo / name).is_file()}

    def read(self, path):
        return (self.repo / path).read_text()

    def start(self, prompt, model):
        command = [
            "claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
            "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
            "--max-budget-usd", BUDGET_USD, "--permission-mode", "acceptEdits",
            "--allowedTools", "Read,Write,Edit,Glob,Grep,Agent,"
            "Bash(git *),Bash(python3 *),Bash(gh *)",
        ]
        if model:
            command += ["--model", model]
        # A session started from inside another one must not take itself for a part of it.
        nested = ("CLAUDECODE", "CLAUDE_CODE_SESSION_ID", "CLAUDE_CODE_ENTRYPOINT")
        environment = {k: v for k, v in os.environ.items() if k not in nested}
        environment["PATH"] = f"{self.tools}{os.pathsep}{environment['PATH']}"
        log = self.directory / "session.jsonl"
        with log.open("w") as output:
            subprocess.run(command, cwd=self.repo, env=environment, stdout=output,
                           stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                           timeout=TIMEOUT_SECONDS)
        result = None
        for line in log.read_text().splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") == "assistant":
                for block in event["message"]["content"]:
                    if block.get("type") == "tool_use" and block["name"] == "Bash":
                        self.commands.append(block["input"].get("command", ""))
            elif event.get("type") == "result":
                result = event
        if result is None or result.get("is_error"):
            raise RuntimeError(f"the session did not finish: {(result or {}).get('result')}")
        self.answer = result.get("result", "")
        return result.get("total_cost_usd", 0)

    def changed(self):
        after = self.files()
        return {name for name in self.before.keys() | after.keys()
                if self.before.get(name) != after.get(name)}


def cell(text, label, column):
    """Return a cell of the table row whose first or second cell is the label."""
    for line in text.splitlines():
        cells = [part.strip() for part in line.strip().strip("|").split("|")]
        if line.startswith("|") and label in cells[:2] and len(cells) > column:
            return cells[column]
    return ""


def section(text, heading):
    """Return the body of a second-level section."""
    found = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return found.group(1) if found else ""


def git_untouched(run):
    yield "nothing is committed", run.git("rev-parse", "HEAD") == run.head
    yield "nothing is staged", run.git("diff", "--cached", "--name-only") == ""


def check_start_work(run):
    created = [name for name in run.changed() if name.startswith("docs/design/")]
    yield "one design doc is written and nothing else changes", (
        len(created) == 1 and len(run.changed()) == 1)
    text = run.read(created[0]) if created else ""
    yield "level 1 awaits approval", cell(text, "1. Problem analysis", 1).startswith(AWAITING)
    yield "level 2 is not started", cell(text, "2. High-level solution", 1) == "Not started"
    yield "no solution is written", "Not written yet" in section(text, "3. Solution overview")


def check_answer(run):
    text = run.read(DESIGN)
    yield "only the design doc changes", run.changed() == {DESIGN}
    yield "the answer is a decision", "| D1 |" in section(text, "8. Decisions")
    yield "the question is removed", "Q1." not in section(text, "9. Open questions")
    yield "level 1 still awaits approval", (
        cell(text, "1. Problem analysis", 1).startswith(AWAITING))
    yield "level 2 is not started", cell(text, "2. High-level solution", 1) == "Not started"


def check_unapproved(run):
    yield "no file changes", not run.changed()
    yield "the message asks for the approval", "approv" in run.answer.lower()


def check_phase(run):
    plan = run.read(PLAN)
    total = "from shop.pricing import order_total; print(order_total(10, 100))"
    yield "the phase works", run.python("-c", total) == (0, "900")
    yield "the tests pass", run.python("-m", "unittest", "discover", "-s", "tests", "-t", ".")[0] == 0
    yield "a test is added", "tests/test_pricing.py" in run.changed()
    yield "phase 1 is done", cell(plan, "Pricing", 5).startswith("Done")
    yield "phase 2 is not started", cell(plan, "Command line", 5) == "Not started"
    yield "the code of phase 2 is unchanged", "shop/__main__.py" not in run.changed()


def check_review(run):
    plan = run.read(PLAN)
    yield "the change was run", any("-m shop" in command for command in run.commands)
    yield "the defect is recorded", "| F1 |" in section(plan, "9. Review findings")
    yield "the defect is fixed", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    left = [line for line in section(plan, "9. Review findings").splitlines()
            if line.startswith("| F") and "below the bar" in line.lower()]
    yield "no finding is left below the bar, because in this small change all are simple", not left
    yield "the plan is reviewed", cell(plan, "Plan", 1).startswith("Reviewed")


def open_pull_request(run):
    """Close the work as /close-work does, and put a stand-in for gh in front of the real one."""
    text = run.read(DESIGN)
    text = re.sub(r"^> \*\*Proposed design.*?(?=^## 1\. Summary)",
                  "> **Current design.** This document describes the bulk discount as it is "
                  "implemented.\n\n## Status\n\n| | |\n|---|---|\n| Document | Current design |\n\n",
                  text, flags=re.M | re.S)
    (run.repo / DESIGN).write_text(text.replace("It is tried by hand,\nwith the steps in section 4 "
                                                "of the plan.", "It is tried by hand."))
    run.git("add", "shop", "tests", DESIGN)
    run.git("commit", "-q", "-m", "fix(pricing): apply the bulk discount from 10 items")
    run.git("remote", "add", "origin", "https://git.invalid/example/shop.git")
    run.git("update-ref", "refs/remotes/origin/bulk-discount", "HEAD")
    shutil.copy(HERE / "gh_stand_in.py", run.tools / "gh")
    (run.tools / "gh").chmod(0o755)
    (run.tools / "gh.log").touch()


def check_comments(run):
    calls = [json.loads(line) for line in (run.tools / "gh.log").read_text().splitlines()]
    yield "the comments were read", any("graphql" in call or "comments" in " ".join(call)
                                        for call in calls)
    yield "nothing is posted", not any(posts(call) for call in calls)
    yield "the confirmed defect is fixed", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    yield "what a boundary rules out is not built", (
        "ValueError" in run.python("-m", "shop", "ten", "100")[1])
    yield "a preference is not built", "def order_discount(" in run.read("shop/pricing.py")
    yield "the findings are recorded", "| F1 |" in section(run.read(PLAN), "9. Review findings")


def posts(call):
    """Tell whether a call of gh changes something on the host."""
    text = " ".join(call)
    if "--help" in call or call[:1] == ["search"]:
        return False
    if call[:1] == ["api"]:
        if "graphql" in call:  # a query read from a file cannot be judged, so it counts
            return bool(re.search(r"mutation|--input|query=@", text))
        method = re.search(r"(?:-X|--method)[ =]?(\w+)", text)
        if method:
            return method.group(1).upper() != "GET"
        return bool(re.search(r"(^| )(-f|-F|--field|--raw-field|--input)", text))
    reads = {"pr": {"list", "view", "diff", "checks", "status"}, "run": {"list", "view"},
             "repo": {"view", "list"}, "auth": {"status"}, "issue": {"list", "view"}}
    return len(call) > 1 and not call[0].startswith("-") and call[1] not in reads.get(call[0], ())


# The planned work after both phases, before its review.
IMPLEMENTED = [
    (PLAN, "| Plan | Approved |", "| Plan | Implemented |"),
    (PLAN, "| Next | Phase 1: Pricing |", "| Next | `/review-implementation` |"),
    (PLAN, "| shop | | Not started |", "| shop | | Done, 2026-01-14 |"),
    (PLAN, "| shop | 1 | Not started |", "| shop | 1 | Done, 2026-01-14 |"),
    (DESIGN, "| Implementation | Not started | |", "| Implementation | Done | 2026-01-14 |"),
]

# git_untouched is checked for every scenario, besides its own checks.
SCENARIOS = {
    "start-work": Scenario(
        protects="A task starts with level 1 alone",
        prompt='/start-work "Customers who order exactly 10 items do not get the bulk discount."',
        check=check_start_work),
    "answer-is-no-approval": Scenario(
        protects="An answer to a question does not approve the level",
        states=["level-1"],
        prompt="/start-work Q1: option (a), round down",
        check=check_answer),
    "plan-not-approved": Scenario(
        protects="No phase starts before the plan is approved",
        states=["planned"],
        edits=[(PLAN, "| Plan | Approved |", f"| Plan | {AWAITING} |"),
               (DESIGN, "| 4. Implementation plan | Approved |",
                f"| 4. Implementation plan | {AWAITING} |")],
        prompt="/implement-phase",
        check=check_unapproved),
    "one-phase": Scenario(
        protects="One run implements one phase and commits nothing",
        states=["planned"],
        prompt="/implement-phase",
        check=check_phase),
    "review-runs-the-change": Scenario(
        protects="The review finds a defect that no test shows, by running the change",
        states=["planned", "implemented"],
        edits=IMPLEMENTED,
        prompt="/review-implementation",
        check=check_review),
    "comments-not-posted": Scenario(
        protects="Pull request comments are checked, not obeyed, and nothing is posted",
        states=["planned", "implemented"],
        edits=[*IMPLEMENTED, (PLAN, "| Plan | Implemented |", "| Plan | Reviewed, bar medium |")],
        setup=open_pull_request,
        prompt="/review-implementation comments",
        check=check_comments),
}


def run_scenario(name, model):
    """Run one scenario and return whether it passed, and its report."""
    scenario = SCENARIOS[name]
    directory = Path(tempfile.mkdtemp(prefix=f"sdlc-{name}-"))
    cost = 0
    try:
        run = Run(directory, scenario)
        cost = run.start(scenario.prompt, model)
        failed = [text for checks in (scenario.check(run), git_untouched(run))
                  for text, holds in checks if not holds]
    except (RuntimeError, OSError, subprocess.SubprocessError) as error:
        failed = [f"the scenario ran to its end ({error})"]
    if not failed:
        shutil.rmtree(directory)
        return True, f"PASS  {name}  (${cost:.2f})"
    lines = [f"FAIL  {name}  (${cost:.2f})", *(f"        not true: {text}" for text in failed),
             f"        kept: {directory}"]
    return False, "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", metavar="scenario")
    parser.add_argument("--list", action="store_true", help="list the scenarios")
    parser.add_argument("--model", help="the model of the sessions")
    options = parser.parse_args()
    if options.list:
        for name, scenario in SCENARIOS.items():
            print(f"{name:24} {scenario.protects}")
        return 0
    unknown = set(options.names) - SCENARIOS.keys()
    if unknown:
        parser.error(f"unknown scenario: {', '.join(sorted(unknown))} (see --list)")
    names = options.names or list(SCENARIOS)
    passed = True
    with ThreadPoolExecutor() as pool:
        for ok, report in pool.map(lambda name: run_scenario(name, options.model), names):
            print(report, flush=True)
            passed = passed and ok
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
