#!/usr/bin/env python3
"""Reduce Claude Code session transcripts to a skeleton for a retrospective.

A transcript is a JSONL file under ~/.claude/projects/<project>/<session-id>.jsonl. It keeps
every record of the session, including what was removed from the context by compaction. This
script prints what a retrospective needs and leaves out the bulk:

  - every message the user typed, in full, including messages sent while the agent worked;
  - the agent's text, shortened;
  - questions the agent asked through a question tool, with the answers;
  - tool calls as one summary line per run of calls, and each failed call;
  - the points where the context was compacted.

Each line starts with the line number in the transcript and the time, to cite as evidence.

The record format is internal to Claude Code and changes between versions. The script reports
what it recognized. "format: not recognized" means the output cannot be trusted, not that the
session was uneventful.

Usage:
  session_skeleton.py <transcript.jsonl> [...]
  session_skeleton.py --session <session-id> [--last N]
  session_skeleton.py --task <KEY-123>
  session_skeleton.py ... --list          only list the transcripts that would be read
Options:
  --user-only       a first pass for long or many sessions: only what the user typed, each
                    with the agent text just before it, plus questions and compactions
  --agent-chars N   how much of each agent text to keep (default 500)
  --since <time>    skip records before this ISO time, for example 2026-01-31T14:00
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

WRAPPERS = re.compile(
    r"<(ide_opened_file|ide_selection|system-reminder|local-command-stdout|local-command-stderr)\b[^>]*>.*?</\1>",
    re.S,
)
NOT_TYPED = ("<task-notification", "<agent-message", "<local-command", "Caveat: The messages below")
COMMAND = re.compile(r"<command-name>\s*(/?[^<\s]+)\s*</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)


def projects_dir() -> Path:
    """The directory that holds the transcripts of all projects."""
    base = os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")
    return Path(base) / "projects"


def find_transcripts(args: argparse.Namespace) -> list[Path]:
    """Resolve the arguments to transcript files, oldest first."""
    found: list[Path] = [Path(p).expanduser() for p in args.paths]
    root = projects_dir()
    if args.task:
        key = re.escape(args.task).replace("\\-", "[-_]")
        pattern = re.compile(rf"(?<![A-Za-z0-9]){key}(?![0-9])", re.I)
        for directory in sorted(root.glob("*")):
            if directory.is_dir() and pattern.search(directory.name):
                found.extend(directory.glob("*.jsonl"))
    if args.session:
        own = list(root.glob(f"*/{args.session}.jsonl"))
        if args.last and own:
            siblings = sorted(own[0].parent.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
            found.extend(siblings[-args.last:])
        else:
            found.extend(own)
    unique = sorted({p.resolve() for p in found if p.is_file()}, key=lambda p: p.stat().st_mtime)
    return unique


def text_of(content) -> str:
    """The text of a message content, which is a string or a list of blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "\n".join(parts)
    return ""


def clean(text: str) -> str:
    """Remove what the harness wrapped around the user's own words."""
    return WRAPPERS.sub("", text).strip()


def typed_by_user(record: dict, file_has_origin: bool) -> bool:
    """Tell whether a user record holds words the user typed."""
    if record.get("isMeta") or record.get("isCompactSummary") or record.get("isSidechain"):
        return False
    if "toolUseResult" in record:
        return False
    origin = (record.get("origin") or {}).get("kind")
    if origin:
        return origin == "human"
    if file_has_origin:
        return False
    content = record.get("message", {}).get("content")
    if isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
        return False
    return not text_of(content).lstrip().startswith(NOT_TYPED)


def shorten(text: str, limit: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def target_of(tool_input: dict) -> str:
    """The most telling argument of a tool call."""
    for key in ("command", "file_path", "path", "pattern", "url", "skill", "description", "prompt", "query"):
        if tool_input.get(key):
            return shorten(str(tool_input[key]), 120)
    return ""


def skeleton(path: Path, agent_chars: int, since: str | None, user_only: bool = False) -> None:
    lines = path.read_text(errors="replace").splitlines()
    records = []
    for number, line in enumerate(lines, 1):
        try:
            records.append((number, json.loads(line)))
        except json.JSONDecodeError:
            continue
    file_has_origin = any(isinstance(r.get("origin"), dict) for _, r in records if r.get("type") == "user")
    types = Counter(r.get("type", "?") for _, r in records)

    out: list[tuple[str, str]] = []  # (kind, line)
    counts = Counter()
    pending_tools: Counter = Counter()
    pending_first = None
    asked: dict[str, int] = {}

    def flush_tools() -> None:
        nonlocal pending_first
        if pending_tools:
            summary = ", ".join(f"{name}×{n}" for name, n in pending_tools.most_common())
            out.append(("tools", f"{pending_first}  TOOLS: {summary}"))
            pending_tools.clear()
            pending_first = None

    def stamp(number: int, record: dict) -> str:
        time = str(record.get("timestamp") or record.get("attachment", {}).get("timestamp") or "")[:19]
        return f"L{number:<6} {time:19}"

    for number, record in records:
        time = str(record.get("timestamp") or "")
        if since and time and time < since:
            continue
        kind = record.get("type")

        if kind == "system" and record.get("subtype") == "compact_boundary":
            flush_tools()
            trigger = (record.get("compactMetadata") or {}).get("trigger", "?")
            out.append(("mark", f"{stamp(number, record)}  --- context compacted ({trigger}) ---"))
            counts["compactions"] += 1

        elif kind == "user":
            content = record.get("message", {}).get("content")
            if typed_by_user(record, file_has_origin):
                flush_tools()
                raw = text_of(content)
                command = COMMAND.search(raw)
                if command:
                    arguments = COMMAND_ARGS.search(raw)
                    text = f"ran {command.group(1)} {arguments.group(1).strip() if arguments else ''}".rstrip()
                else:
                    text = clean(raw)
                if text:
                    label = "USER INTERRUPTED" if "[Request interrupted by user" in text else "USER"
                    out.append(("user", f"{stamp(number, record)}  {label}: {text}"))
                    counts["user messages"] += 1
            elif isinstance(content, list):
                for block in content:
                    if not (isinstance(block, dict) and block.get("type") == "tool_result"):
                        continue
                    result = shorten(text_of(block.get("content")), 300)
                    if block.get("tool_use_id") in asked:
                        flush_tools()
                        out.append(("user", f"{stamp(number, record)}  USER ANSWERED: {result}"))
                    elif block.get("is_error"):
                        flush_tools()
                        out.append(("tools", f"{stamp(number, record)}  TOOL FAILED: {result}"))
                        counts["failed tool calls"] += 1

        elif kind == "attachment":
            attachment = record.get("attachment") or {}
            if attachment.get("type") == "queued_command" and (attachment.get("origin") or {}).get("kind") == "human":
                flush_tools()
                prompt = attachment.get("prompt")
                text = clean(text_of(prompt))
                if text:
                    out.append(("user", f"{stamp(number, record)}  USER (sent while the agent was working): {text}"))
                    counts["user messages"] += 1

        elif kind == "assistant" and not record.get("isSidechain"):
            for block in record.get("message", {}).get("content") or []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "text" and block.get("text", "").strip():
                    flush_tools()
                    out.append(("agent", f"{stamp(number, record)}  AGENT: {shorten(block['text'], agent_chars)}"))
                    counts["agent texts"] += 1
                elif block.get("type") == "tool_use":
                    name = block.get("name", "?")
                    tool_input = block.get("input") or {}
                    counts["tool calls"] += 1
                    if "question" in name.lower():
                        flush_tools()
                        asked[block.get("id", "")] = number
                        for question in tool_input.get("questions") or [tool_input]:
                            wording = question.get("question") if isinstance(question, dict) else str(question)
                            out.append(("mark", f"{stamp(number, record)}  AGENT ASKED: {shorten(str(wording), 400)}"))
                        counts["questions asked with a tool"] += 1
                    elif name == "Skill":
                        flush_tools()
                        out.append(("mark", f"{stamp(number, record)}  AGENT LOADED SKILL: {target_of(tool_input)}"))
                    else:
                        if pending_first is None:
                            pending_first = stamp(number, record)
                        pending_tools[name] += 1
    flush_tools()

    recognized = counts["user messages"] > 0 and types.get("assistant", 0) > 0
    print("=" * 100)
    print(f"SESSION {path.stem}")
    print(f"file: {path}")
    print(f"records: {len(records)}  " + "  ".join(f"{name}: {n}" for name, n in sorted(counts.items())))
    if recognized:
        print("format: recognized")
    else:
        seen = ", ".join(f"{name}×{n}" for name, n in types.most_common(8))
        print(f"format: NOT RECOGNIZED. Do not treat this session as uneventful. Record types seen: {seen}")
    subagents = path.with_suffix("") / "subagents"
    if subagents.is_dir():
        print(f"sub-agent transcripts: {len(list(subagents.glob('*.jsonl')))} in {subagents}")
    print("=" * 100)
    if user_only:
        kept = []
        for index, (kind, line) in enumerate(out):
            if kind == "user":
                before = next((l for k, l in reversed(out[:index]) if k == "agent"), None)
                if before and before not in kept[-3:]:
                    kept.append(before)
                kept.append(line)
            elif kind == "mark":
                kept.append(line)
        print("\n".join(kept))
    else:
        print("\n".join(line for _, line in out))
    print()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", help="transcript files")
    parser.add_argument("--session", help="a session id")
    parser.add_argument("--last", type=int, help="with --session: the N most recent sessions of the same project")
    parser.add_argument("--task", help="a task key; every session whose project directory names it")
    parser.add_argument("--list", action="store_true", help="only list the transcripts")
    parser.add_argument("--user-only", action="store_true", help="only the user's messages, each with the agent text before it")
    parser.add_argument("--agent-chars", type=int, default=500)
    parser.add_argument("--since")
    args = parser.parse_args()

    transcripts = find_transcripts(args)
    if not transcripts:
        print(f"No transcript found under {projects_dir()} for these arguments.", file=sys.stderr)
        return 1
    if args.list:
        for path in transcripts:
            size = path.stat().st_size // 1024
            print(f"{path.stem}  {size:>7} KB  {path.parent.name}")
        return 0
    for path in transcripts:
        skeleton(path, args.agent_chars, args.since, args.user_only)
    return 0


if __name__ == "__main__":
    sys.exit(main())
