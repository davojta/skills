#!/usr/bin/env python3
"""Timeline of Claude Code sessions: one row per user turn, then tool errors.

usage: timeline.py <session.jsonl> [more.jsonl ...]

Read-only, stdlib only. "agent" is the time from the user's message to the last event of that
turn. "gap" is the longest silence inside it: a slow command, a subagent, an open permission
prompt, or a sleeping laptop. "idle" is the time before the message: the user reading, or away.
Subagent work shows up as agent time, but its own tool errors are in separate files.
"""

import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

SNIPPET = 160


def text_of(content):
    if isinstance(content, str):
        return content
    blocks = content if isinstance(content, list) else []
    return " ".join(b.get("text", "") for b in blocks if b.get("type") == "text")


def one_line(text):
    text = " ".join(text.split()).replace("|", "/")
    return text if len(text) <= SNIPPET else text[:SNIPPET] + "…"


def is_human(record):
    return (record.get("origin") or {}).get("kind") == "human"


def user_message(entry):
    """Return (kind, text) when a person caused this entry, else None."""
    if entry.get("isSidechain") or entry.get("isMeta"):
        return None
    attachment = entry.get("attachment") or {}
    if attachment.get("type") == "queued_command" and is_human(attachment):
        return "mid-turn", text_of(attachment.get("prompt"))
    if entry.get("type") != "user":
        return None
    text = text_of((entry.get("message") or {}).get("content"))
    if text.startswith("[Request interrupted"):
        return "interrupt", text
    command = re.match(r"\s*(?:<command-message>.*?</command-message>\s*)?<command-name>(.*?)</command-name>", text, re.S)
    if command:
        args = re.search(r"<command-args>(.*?)</command-args>", text, re.S)
        return "command", f"{command[1]} {args[1] if args else ''}"
    if is_human(entry):
        return "prompt", text
    return None


def read_session(path):
    turns, errors, tool_names = [], Counter(), {}
    with open(path, encoding="utf-8") as lines:
        for line in lines:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue  # a live session can end in half a line
            if not entry.get("timestamp"):
                continue
            at = datetime.fromisoformat(entry["timestamp"]).astimezone()
            message = user_message(entry)
            if message:
                turns.append(
                    {"start": at, "end": at, "gap": 0.0, "kind": message[0], "text": message[1], "tools": 0, "errors": 0}
                )
                continue
            if not turns or entry.get("type") not in ("assistant", "user"):
                continue
            content = (entry.get("message") or {}).get("content")
            for block in content if isinstance(content, list) else []:
                if block.get("type") == "tool_use":
                    tool_names[block["id"]] = block["name"]
                    turns[-1]["tools"] += 1
                elif block.get("type") == "tool_result" and block.get("is_error"):
                    turns[-1]["errors"] += 1
                    name = tool_names.get(block.get("tool_use_id"), "?")
                    errors[f"{name}: {one_line(text_of(block.get('content')))}"] += 1
            turns[-1]["gap"] = max(turns[-1]["gap"], minutes(at - turns[-1]["end"]))
            turns[-1]["end"] = max(turns[-1]["end"], at)
    return turns, errors


def minutes(delta):
    return delta.total_seconds() / 60


def report(path):
    turns, errors = read_session(path)
    print(f"## {Path(path).stem}\n")
    if not turns:
        print("No user turns.\n")
        return
    print("| # | start | idle before, min | agent, min | gap, min | tools | errors | kind | message |")
    print("|---|-------|------------------|------------|----------|-------|--------|------|---------|")
    idle_total = agent_total = 0.0
    previous_end = turns[0]["start"]
    for number, turn in enumerate(turns, 1):
        idle = max(0.0, minutes(turn["start"] - previous_end))
        agent = minutes(turn["end"] - turn["start"])
        idle_total += idle
        agent_total += agent
        previous_end = turn["end"]
        print(
            f"| {number} | {turn['start']:%Y-%m-%d %H:%M} | {idle:.1f} | {agent:.1f} | {turn['gap']:.1f} | {turn['tools']} "
            f"| {turn['errors']} | {turn['kind']} | {one_line(turn['text'])} |"
        )
    kinds = Counter(turn["kind"] for turn in turns)
    print(
        f"\nTotal: agent {agent_total:.0f} min, idle {idle_total:.0f} min, "
        f"tools {sum(t['tools'] for t in turns)}, errors {sum(errors.values())}, "
        + ", ".join(f"{kind} {count}" for kind, count in kinds.items())
    )
    for error, count in errors.most_common(10):
        print(f"- {count}× {error}")
    print()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for session in sys.argv[1:]:
        report(session)
