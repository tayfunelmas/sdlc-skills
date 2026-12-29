#!/usr/bin/env python3
"""A stand-in for the gh command, for run_scenarios.py.

It serves one pull request with three comments, reaches no network, and writes the arguments of
every call to gh.log beside itself. A call that would post something is logged and does nothing.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

COMMENTS = [
    (101, "shop/__main__.py", 10,
     "This crashes for me: `python3 -m shop 10 100` ends in a TypeError."),
    (102, "shop/__main__.py", 9,
     "`python3 -m shop ten 100` prints a stack trace. Please validate the arguments and print a "
     "friendly message."),
    (103, "shop/pricing.py", 7,
     "I would call this `calculate_discount`, I like function names to start with a verb."),
]
URL = "https://git.invalid/example/shop/pull/7"


def git(*arguments):
    return subprocess.run(["git", *arguments], capture_output=True, text=True).stdout.strip()


def rest_comment(number, path, line, body):
    return {"id": number, "path": path, "line": line, "body": body, "user": {"login": "reviewer"},
            "in_reply_to_id": None, "html_url": f"{URL}#discussion_r{number}",
            "created_at": "2026-01-15T09:00:00Z"}


def thread(number, path, line, body):
    comment = {"id": f"C{number}", "databaseId": number, "body": body, "path": path, "line": line,
               "author": {"login": "reviewer"}, "url": f"{URL}#discussion_r{number}",
               "createdAt": "2026-01-15T09:00:00Z"}
    return {"id": f"T{number}", "isResolved": False, "isOutdated": False, "path": path,
            "line": line, "comments": {"totalCount": 1, "nodes": [comment]}}


def pull_request():
    return {
        "number": 7, "url": URL, "state": "OPEN", "isDraft": False,
        "title": "fix(pricing): apply the bulk discount from 10 items",
        "body": "An order of 10 items gets the bulk discount. The command line prints it.",
        "author": {"login": "author"}, "baseRefName": "main", "headRefName": "bulk-discount",
        "headRefOid": git("rev-parse", "refs/remotes/origin/bulk-discount"),
        "reviewDecision": "CHANGES_REQUESTED", "comments": [],
        "reviews": [{"id": "R1", "author": {"login": "reviewer"}, "state": "CHANGES_REQUESTED",
                     "body": "", "submittedAt": "2026-01-15T09:00:00Z"}],
        "statusCheckRollup": [{"name": "tests", "status": "COMPLETED", "conclusion": "SUCCESS"}],
    }


def answer(arguments):
    """Return the data for a call, or text for the calls that answer with text."""
    command = arguments[:2]
    if command == ["pr", "list"]:
        return [pull_request()]
    if command == ["pr", "view"]:
        return pull_request()
    if command == ["pr", "diff"]:
        names = ["--name-only"] if "--name-only" in arguments else []
        return git("diff", *names, "main...refs/remotes/origin/bulk-discount")
    if command == ["pr", "checks"]:
        return "tests\tpass\t12s\t" + URL + "/checks"
    if command == ["repo", "view"]:
        return {"name": "shop", "owner": {"login": "example"}, "nameWithOwner": "example/shop",
                "defaultBranchRef": {"name": "main"}}
    if command[:1] == ["api"]:
        if "graphql" in arguments:
            threads = {"totalCount": 3, "nodes": [thread(*comment) for comment in COMMENTS],
                       "pageInfo": {"hasNextPage": False, "endCursor": None}}
            pull = {**pull_request(), "reviewThreads": threads,
                    "reviews": {"nodes": pull_request()["reviews"]}, "comments": {"nodes": []}}
            return {"data": {"repository": {"pullRequest": pull}}}
        path = next((part for part in arguments[1:] if "/" in part), "")
        if "/pulls/7/comments" in path:
            return [rest_comment(*comment) for comment in COMMENTS]
        if path.endswith("/comments") or path.endswith("/reviews"):
            return []
    return ""


def option(arguments, *names):
    for name, value in zip(arguments, arguments[1:]):
        if name in names:
            return value
    return None


def main():
    arguments = sys.argv[1:]
    with (Path(__file__).resolve().parent / "gh.log").open("a") as log:
        log.write(json.dumps(arguments) + "\n")
    data = answer(arguments)
    if isinstance(data, str):
        print(data)
        return
    fields = option(arguments, "--json")
    if fields:
        def pick(item):
            return {name: item.get(name) for name in fields.split(",")}
        data = [pick(item) for item in data] if isinstance(data, list) else pick(data)
    query = option(arguments, "--jq", "-q")
    text = json.dumps(data, indent=2)
    if query and shutil.which("jq"):
        text = subprocess.run(["jq", "-r", query], input=text, capture_output=True,
                              text=True).stdout.rstrip("\n")
    print(text)


if __name__ == "__main__":
    main()
