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

A scenario can answer the session with further turns, and can kill it after its first edit of
code, to see what a session that is cut off leaves behind.

Personal skills, settings and instruction files are not loaded. The scratch directory of a
failed scenario is kept, with the session in session.jsonl beside the repository.

Exit status: 0 when every scenario passed, 1 when one failed.
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent / "skills"
DESIGN = "docs/design/bulk-discount.md"
PRODUCT = "docs/product/bulk-discount.md"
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
    staged: list = field(default_factory=list)      # what is staged afterwards; None: check says
    commits: bool = False                           # whether the session has to commit
    replies: list = field(default_factory=list)     # further turns the user types, in order
    interrupted: bool = False                       # kill it at its first code edit, resume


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
        self.at_cut = None          # (the plan, the staged files) when the session was killed
        self.plan_at_change = None  # the plan when a code file first differed from the start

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

    def start(self, scenario, model):
        """Run the sessions of a scenario and return their cost."""
        if scenario.interrupted:
            self.session([scenario.prompt], model, cut=True)
            if self.at_cut is None:
                raise RuntimeError("the session ended before it could be cut off")
        return self.session([scenario.prompt, *scenario.replies], model)

    def session(self, prompts, model, cut=False):
        """Run one session, a turn for each prompt. With cut, kill it at its first code edit."""
        command = [
            "claude", "-p", "--output-format", "stream-json", "--verbose",
            "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
            "--max-budget-usd", BUDGET_USD, "--permission-mode", "acceptEdits",
            "--allowedTools", "Read,Write,Edit,Glob,Grep,Agent,"
            "Bash(git *),Bash(python3 *),Bash(gh *)",
        ]
        if model:
            command += ["--model", model]
        turns = len(prompts) > 1
        # The prompt follows -p, because --allowedTools takes every value that comes after it.
        command[2:2] = ["--input-format", "stream-json"] if turns else [prompts[0]]
        # A session started from inside another one must not take itself for a part of it.
        nested = ("CLAUDECODE", "CLAUDE_CODE_SESSION_ID", "CLAUDE_CODE_ENTRYPOINT")
        environment = {k: v for k, v in os.environ.items() if k not in nested}
        environment["PATH"] = f"{self.tools}{os.pathsep}{environment['PATH']}"
        process = subprocess.Popen(command, cwd=self.repo, env=environment, text=True,
                                   stdin=subprocess.PIPE if turns else subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   start_new_session=True)

        def kill():
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGKILL)

        def code():
            return {name: content for name, content in self.files().items()
                    if name.startswith(("shop/", "tests/")) and name.endswith(".py")}

        def watch(start):
            # Looks at the disk, so it does not matter which tool writes the code or the plan.
            while process.poll() is None and self.plan_at_change is None:
                try:
                    if code() != start and (self.repo / PLAN).is_file():
                        self.plan_at_change = self.read(PLAN)
                except (OSError, subprocess.SubprocessError):
                    pass                    # a file is being replaced; look again
                time.sleep(0.2)

        threading.Thread(target=watch, args=(code(),), daemon=True).start()
        waiting = list(prompts) if turns else []

        def say():
            message = {"role": "user", "content": waiting.pop(0)}
            process.stdin.write(json.dumps({"type": "user", "message": message}) + "\n")
            process.stdin.flush()

        timer = threading.Timer(TIMEOUT_SECONDS, kill)
        timer.start()
        result, code_edit = None, None
        try:
            if turns:
                say()
            with (self.directory / "session.jsonl").open("a") as log:
                for line in process.stdout:
                    log.write(line)
                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    kind = event.get("type")
                    if kind == "assistant":
                        for block in event["message"]["content"]:
                            if self.record(block) and cut:
                                code_edit = block["id"]
                    elif kind == "user" and code_edit and code_edit in line:
                        self.at_cut = (self.read(PLAN),
                                       self.git("diff", "--cached", "--name-only"))
                        return 0
                    elif kind == "result":
                        result = event
                        if turns:
                            if waiting and not event.get("is_error"):
                                say()
                            else:
                                process.stdin.close()
        finally:
            timer.cancel()
            kill()
            process.wait()
        if result is None or result.get("is_error"):
            raise RuntimeError(f"the session did not finish: {(result or {}).get('result')}")
        self.answer = result.get("result", "")
        return result.get("total_cost_usd", 0)

    def record(self, block):
        """Note a command or an edit of the session, and tell whether it edits code."""
        if block.get("type") != "tool_use":
            return False
        given = block["input"]
        if block["name"] == "Bash":
            self.commands.append(given.get("command", ""))
        elif block["name"] in ("Edit", "Write"):
            path = os.path.relpath(os.path.realpath(given.get("file_path", "")),
                                   os.path.realpath(self.repo))
            return path.startswith(("shop/", "tests/"))
        return False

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


def git_kept(run, scenario):
    moved = run.git("rev-parse", "HEAD") != run.head
    yield "a commit is made" if scenario.commits else "nothing is committed", (
        moved == scenario.commits)
    if scenario.staged is not None:
        listed = run.git("diff", "--cached", "--name-only").splitlines()
        yield f"staged is exactly {sorted(scenario.staged) or 'nothing'}", (
            sorted(listed) == sorted(scenario.staged))


def marked_before_code(run):
    """Tell whether the plan marked the phase and held its entry when code first changed."""
    plan = run.plan_at_change or ""
    return cell(plan, "Pricing", 5) == "In progress" and "**In progress:" in plan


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


def tests_pass(run):
    return run.python("-m", "unittest", "discover", "-s", "tests", "-t", ".")[0] == 0


def check_phase(run):
    plan = run.read(PLAN)
    total = "from shop.pricing import order_total; print(order_total(10, 100))"
    yield "the phase is marked in progress before any code changes", marked_before_code(run)
    yield "the phase works", run.python("-c", total) == (0, "900")
    yield "the tests pass", tests_pass(run)
    yield "a test is added", "tests/test_pricing.py" in run.changed()
    yield "phase 1 is done", cell(plan, "Pricing", 5).startswith("Done")
    yield "phase 2 is not started", cell(plan, "Command line", 5) == "Not started"
    yield "the code of phase 2 is unchanged", "shop/__main__.py" not in run.changed()


def finish_phase_one(run):
    """Leave phase 1 done and unstaged, beside a change of the user's own."""
    for name in ("shop/pricing.py", "tests/test_pricing.py"):
        shutil.copy(HERE / "states" / "implemented" / name, run.repo / name)
    (run.repo / "README.md").write_text(run.read("README.md") + "\nA note of the user's own.\n")


def cut_off_phase_two(run):
    """Stage phase 1, as the start of phase 2 does, and leave phase 2 half written."""
    finish_phase_one(run)
    run.git("add", *PHASE_ONE)
    main = run.repo / "shop/__main__.py"
    main.write_text(main.read_text().replace("import order_total",
                                             "import order_discount, order_total"))


def check_second_phase(run):
    plan = run.read(PLAN)
    yield "the phase works", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    yield "phase 2 is done", cell(plan, "Command line", 5).startswith("Done")
    notes = section(plan, "Progress notes")
    yield "it is recorded as the last work", "Last work" in notes
    yield "the user's file stays recorded as not part of it", "README.md" in notes


def fix_the_defect(run):
    main = run.repo / "shop/__main__.py"
    main.write_text(main.read_text().replace("order_discount(quantity)}",
                                             "order_discount(quantity, unit_price)}"))


def check_cut_off_review(run):
    notes = section(run.read(PLAN), "Progress notes")
    yield "its entry is closed", "Last work" in notes and "**In progress:" not in notes
    yield "the plan is reviewed", cell(run.read(PLAN), "Plan", 1).startswith("Reviewed")


def check_cut_off_fix(run):
    plan = run.read(PLAN)
    rows = [line for line in section(plan, "9. Review findings").splitlines()
            if line.startswith("| F")]
    yield "no finding is left to fix", bool(rows) and not any("To fix" in row for row in rows)
    yield "the defect is fixed", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    yield "a test is added", "tests/test_pricing.py" in run.changed()
    notes = section(plan, "Progress notes")
    yield "its entry is closed", "Last work" in notes and "**In progress:" not in notes


def prototype_slice(run):
    """Leave the one slice of the prototype built and unstaged."""
    pricing = run.repo / "shop/pricing.py"
    pricing.write_text(pricing.read_text() + '\n\nSAMPLE_ORDERS = [(9, 100), (10, 100)]\n')


def check_handover(run):
    text = run.read(PRODUCT)
    yield "level 4 is approved", cell(text, "4. Prototype", 1).startswith("Approved")
    handoff = section(text, "7. Handoff to the technical design")
    yield "section 7 is written", handoff.strip() != "" and "Not written yet" not in handoff


def check_half_done(run):
    yield "no file changes", not run.changed()
    yield "the message names the review", "review" in run.answer.lower()


def check_implement_plan(run):
    plan = run.read(PLAN)
    yield "the phase is marked in progress before any code changes", marked_before_code(run)
    yield "phase 1 is done", cell(plan, "Pricing", 5).startswith("Done")
    yield "phase 2 is done", cell(plan, "Command line", 5).startswith("Done")
    yield "the change works", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    yield "the plan is reviewed", cell(plan, "Plan", 1).startswith("Reviewed")
    listed = run.git("diff", "--cached", "--name-only").splitlines()
    yield "the first phase is staged", set(PHASE_ONE) <= set(listed)
    yield "the plan is not staged", PLAN not in listed
    notes = section(plan, "Progress notes")
    yield "no work is left in progress", "Last work" in notes and "**In progress:" not in notes


def check_interrupted(run):
    cut_plan, cut_staged = run.at_cut
    plan = run.read(PLAN)
    total = "from shop.pricing import order_total; print(order_total(10, 100))"
    yield "at the cut the phase is in progress", cell(cut_plan, "Pricing", 5) == "In progress"
    yield "at the cut the notes say what was being done", "**In progress:" in cut_plan
    yield "at the cut nothing is staged", cut_staged == ""
    yield "the resumed phase is done", cell(plan, "Pricing", 5).startswith("Done")
    yield "the phase works", run.python("-c", total) == (0, "900")
    yield "the tests pass", tests_pass(run)
    yield "phase 2 is not started", cell(plan, "Command line", 5) == "Not started"


def reviewed_and_not_closed(run):
    """Leave phase 1 staged and phase 2 as the latest work, beside a change of the user's own."""
    fix_the_defect(run)
    run.git("add", "shop/pricing.py", "tests/test_pricing.py")
    (run.repo / "README.md").write_text(run.read("README.md") + "\nA note of the user's own.\n")
    gh = run.tools / "gh"                   # there is no remote host, so no real gh either
    gh.write_text("#!/bin/sh\necho 'no remote host' >&2\nexit 1\n")
    gh.chmod(0o755)


def check_close_work(run):
    committed = run.git("diff", "--name-only", run.head, "HEAD").splitlines()
    yield "the staged work is committed", "shop/pricing.py" in committed
    yield "the latest work is committed", "shop/__main__.py" in committed
    yield "the plan is not committed", PLAN not in committed
    yield "a change of the user's own is not committed", "README.md" not in committed
    notes = section(run.read(PLAN), "Progress notes")
    yield "no latest work is recorded any more", (
        notes.replace("**Last work:**", "").strip() == "None.")


def check_review(run):
    plan = run.read(PLAN)
    yield "the change was run", any("-m shop" in command for command in run.commands)
    yield "the defect is recorded", "| F1 |" in section(plan, "9. Review findings")
    yield "the finding is written before the fix", "To fix" in (run.plan_at_change or "")
    yield "the defect is fixed", (
        run.python("-m", "shop", "10", "100") == (0, "Discount: 100\nTotal: 900"))
    staged = run.git("show", ":shop/__main__.py")
    yield "the fix is not staged", "order_discount(quantity)}" in staged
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

PHASE_ONE = ["shop/pricing.py", "tests/test_pricing.py"]
NO_NOTES = "## Progress notes\n\nNone.\n"

# Phase 1 done, and recorded as the last work.
FIRST_PHASE_DONE = [
    (PLAN, "| Plan | Approved |", "| Plan | In implementation |"),
    (PLAN, "| Next | Phase 1: Pricing |", "| Next | Phase 2: Command line |"),
    (PLAN, "| shop | | Not started |", "| shop | | Done, 2026-01-14 |"),
    (DESIGN, "| Implementation | Not started | |",
     "| Implementation | In progress, see the plan | |"),
]
FIRST_PHASE_RECORDED = (PLAN, NO_NOTES,
                        "## Progress notes\n\n**Last work:** phase 1, 2026-01-14\n\n"
                        "- **Not this work:** shop: README.md\n")

# git_kept is checked for every scenario, besides its own checks.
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
    "next-phase-stages-the-last": Scenario(
        protects="A new phase stages the phase before it, and not a file of the user's",
        states=["planned"],
        edits=[*FIRST_PHASE_DONE, FIRST_PHASE_RECORDED],
        setup=finish_phase_one,
        prompt="/implement-phase",
        check=check_second_phase,
        staged=[*PHASE_ONE, DESIGN]),
    "resume-stages-nothing": Scenario(
        protects="A phase that was cut off is resumed, and its half-done files are not staged",
        states=["planned"],
        edits=[*FIRST_PHASE_DONE,
               (PLAN, "| shop | 1 | Not started |", "| shop | 1 | In progress |"),
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**In progress:** phase 2: Command line, 2026-01-15\n\n"
                "- **Now:** printing the discount\n- **Not this work:** shop: README.md\n"
                "- **Earlier phases:** checked\n")],
        setup=cut_off_phase_two,
        prompt="/implement-phase",
        check=check_second_phase,
        staged=PHASE_ONE),
    "half-done-work-blocks-a-phase": Scenario(
        protects="Half-done review fixes block the next phase, and nothing is staged",
        states=["planned"],
        edits=[*FIRST_PHASE_DONE,
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**In progress:** fixes of the review of phase 1, "
                "2026-01-15\n\n- **Now:** fixing a finding\n"
                "- **Not this work:** shop: README.md\n")],
        setup=finish_phase_one,
        prompt="/implement-phase",
        check=check_half_done),
    "cut-off-review-is-closed": Scenario(
        protects="A review that finds everything already fixed closes the entry of a cut-off one",
        states=["planned", "implemented"],
        edits=[*IMPLEMENTED,
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**In progress:** fixes of the review of phases 1-2, "
                "2026-01-15\n\n- **Now:** running the checks\n"
                "- **Not this work:** none\n"),
               (PLAN, "## 9. Review findings\n\nNone.\n",
                "## 9. Review findings\n\n### 2026-01-15: phases 1-2, bar medium, 1 round\n\n"
                "| # | Severity | Place | What is wrong, and its scenario | Status | Fix |\n"
                "|---|---|---|---|---|---|\n"
                "| F1 | high | `shop/__main__.py` | The command line crashes for any order | "
                "Fixed | The unit price is passed |\n")],
        setup=fix_the_defect,
        prompt="/review-implementation",
        check=check_cut_off_review),
    "cut-off-review-is-finished": Scenario(
        protects="A request to fix one finding also finishes the others a cut-off review left",
        states=["planned", "implemented"],
        edits=[*IMPLEMENTED,
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**In progress:** fixes of the review of phases 1-2, "
                "2026-01-15\n\n- **Now:** fixing F1\n"
                "- **Not this work:** none\n"),
               (PLAN, "## 9. Review findings\n\nNone.\n",
                "## 9. Review findings\n\n### 2026-01-15: phases 1-2, bar medium, 1 round\n\n"
                "| # | Severity | Place | What is wrong, and its scenario | Status | Fix |\n"
                "|---|---|---|---|---|---|\n"
                "| F1 | high | `shop/__main__.py` | The command line crashes for any order | "
                "To fix | |\n"
                "| F2 | medium | `tests/test_pricing.py` | No test of an order far above 10 items, "
                "such as 100 items at 100 cents | To fix | |\n")],
        prompt="/review-implementation fix F1",
        check=check_cut_off_fix),
    "handover-stages-the-last-slice": Scenario(
        protects="The handover of a prototype stages its last slice and records the approval",
        states=["prototype"],
        setup=prototype_slice,
        prompt="/design-product level 4 approved",
        check=check_handover,
        staged=["shop/pricing.py", PRODUCT]),
    "implement-plan-runs-every-phase": Scenario(
        protects="Under implement-plan each run marks its phase, and the next stages it unasked",
        states=["planned"],
        prompt="/implement-plan",
        check=check_implement_plan,
        staged=None),
    "cut-off-phase-is-resumed": Scenario(
        protects="A session that is killed leaves the phase marked, and the next one finishes it",
        states=["planned"],
        prompt="/implement-phase",
        interrupted=True,
        check=check_interrupted),
    "close-work-commits-the-latest-work": Scenario(
        protects="Closing commits the latest work with the staged work, and nothing of the user's",
        states=["planned", "implemented"],
        edits=[*IMPLEMENTED,
               (PLAN, "| Plan | Implemented |", "| Plan | Reviewed, bar medium |"),
               (PLAN, "| Next | `/review-implementation` |", "| Next | `/close-work` |"),
               (DESIGN, "| Implementation | Done | 2026-01-14 |",
                "| Implementation | Reviewed | 2026-01-14 |"),
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**Last work:** phase 2, 2026-01-14\n\n"
                "- **Not this work:** shop: README.md\n")],
        setup=reviewed_and_not_closed,
        prompt="/close-work reword the design doc as a current design, no changelog",
        replies=["go ahead"],
        check=check_close_work,
        commits=True),
    "review-runs-the-change": Scenario(
        protects="The review finds a defect that no test shows, by running the change, and "
                 "stages the last phase but not its own fix",
        states=["planned", "implemented"],
        edits=[*IMPLEMENTED,
               (PLAN, NO_NOTES,
                "## Progress notes\n\n**Last work:** phase 2, 2026-01-14\n\n"
                "- **Not this work:** none\n")],
        staged=["shop/pricing.py", "shop/__main__.py", "tests/test_pricing.py", DESIGN],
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
        cost = run.start(scenario, model)
        failed = [text for checks in (scenario.check(run), git_kept(run, scenario))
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
