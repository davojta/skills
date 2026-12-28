---
name: retro-for-speckit-task
description: Retrospective on one finished spec-driven task (a /ds:spec or speckit task folder) - compare plan with what happened, review the decisions and memory it used, find what cost time and what caused errors, then propose a few fixes. Use when the user asks for a retro, retrospective, or lessons learned on a task, or invokes /ds:retro-for-speckit-task.
argument-hint: "[path/to/task-folder] [PR number]"
---

# retro for speckit task

One task in, at most five changes out, so the next task goes faster and breaks less.

`dream` tidies global memory across many sessions. This skill looks at one task, and compares its docs
with what really happened.

**No evidence, no finding.** Every claim points to a commit, a `file:line`, a PR comment, or a user
quote with its session and time. Numbers come from a command. Never estimate how long something took.

Retro on the process, not on people. One exception: the user's own reflection (section 4).

## 1. Collect

**Task folder.** Use the argument. None given? Use the newest folder in `docs/tasks/` and say which one
you picked. Call its name `<task-id>`.

| Source | How | Gives |
|--------|-----|-------|
| Plan | every doc in the folder, plus `git log -p -- <folder>` | decisions, stages, file map, and how the docs changed |
| Code | PR number if given, else `gh pr list --state all --search "<slug>"`; then `git log --stat` for its commits | what was really built, fix-up commits |
| Review and CI | `gh pr view <n> --json reviews,comments,commits,statusCheckRollup,createdAt,mergedAt`, `gh api repos/{owner}/{repo}/pulls/<n>/comments` | what was caught late |
| Sessions | `rg -l --glob '*.jsonl' --glob '!**/subagents/**' "<task-id>" ~/.claude/projects` | corrections, waits, tool errors |
| Memory | `~/.claude/projects/<repo path, with / and . as ->/memory/`, and the repo's `CLAUDE.md` and `AGENTS.md` | what the agent was told |

A session can mention the task without working on it. Keep a session only if it edited the task's docs or
files. More than 5 left? Show the list and ask which ones count.

Session files are huge. Never read or grep their content into this conversation. Run the script in this
skill's folder:

```bash
python3 <this skill's folder>/timeline.py <session.jsonl> ...
```

Need more than the snippet for a turn? Send one subagent the file path, the turn's start time, and one
question. It returns the answer and a short quote.

A source is missing (no PR, no session logs, another harness)? Go on without it and list it under
`Not checked`. The task is not finished? Say so, and cover only the finished stages.

## 2. Compare

**Decisions.** One row for each decision in `proposal.md`, `design.md`, and `research.md`, each HITL
marker, and each big choice made in a session but missing from the docs.

| Verdict | Means |
|---------|-------|
| held | built as decided |
| changed | replaced during the work. Say what new fact changed it, and how it could have been known earlier |
| wrong | shipped, then fixed or reverted |
| did not matter | either option would have done. Next time, take the default and do not ask |
| not written down | made in a session only. Say where it should live |

**Plan against result.** Files in the file map against files in the diff. Stages against commits. Tier picked
against real size. ⚠️ and ❌ items: which ones turned out to be a problem?

**Memory and rules.** For each memory or `CLAUDE.md` rule about this work: did it help, was it ignored, or was
it wrong? What did the user have to say that a rule should have said already?

## 3. Find the causes

**Errors and rework**: user corrections (`mid-turn` and `interrupt` rows are strong signals), failed CI, review
comments that led to a change, fix-up commits, the same tool error twice. Trace each to its first cause:

| Cause | Typical fix |
|-------|-------------|
| Unclear input or spec | a question to ask, or a line in the spec template |
| Wrong assumption | check it in research, or a spike before stage 1 |
| Missing context | a `CLAUDE.md` line, or a pointer to the right file |
| No check, or a late one | a test, a lint rule, a hook, an earlier stage check |
| Tool or environment | fix the setup, or add an allowed command |
| Scope changed | nothing to fix, unless the input already showed it |

**Time**: start from the longest rows in the timeline. Look for work done twice, the same code explored
again in each session, independent stages run one after another, slow checks run too often, a question that
stopped the agent and could have been asked earlier, and docs nobody used.
Long idle time may only mean the user was away. A long `gap` inside a turn can be a slow command, or a
permission prompt nobody saw. Find out which before you count it as agent time.

## 4. The user's reflection

For the user alone, about how they worked with AI. They answer first. Ask in chat as text, all at once,
before you show any finding about them:

1. What was painful in this task?
2. Where did you rely on AI too much? What could you not explain to a colleague without it?
3. Where should you use your own brain more next time?

Then add what the evidence shows, at most three points, each with its quote or ref:

- what they missed at the sketch and explain stops, from this task's blocks in `~/.agent/learning-log.md`
- decisions they accepted without a reason that later changed or were wrong
- what they caught that the agent missed

A quick "yes" is not proof of relying too much: the recommendation may have been good. Ask, do not judge.

Agree on **one** thing to do by hand in the next task. Add the answers and that one thing to
`~/.agent/learning-log.md` (create it if missing). Never put them in `retro.md`, the repo, or a PR: colleagues
can read those. The user says "skip"? Go on.

## 5. Pick the fixes

At most **five**, the biggest saving first. Use the strongest kind of fix that works:

1. **Automatic check**: test, lint rule, type, hook, CI step.
2. **Template or skill**: a line in the spec template or a skill, if it applies to every task.
3. **Project rule**: `CLAUDE.md` or `AGENTS.md`, if it applies to this repo.
4. **Memory**: a fact or preference that fits nowhere above. Also **fix or delete** memory that was wrong.

- Each fix has the target file, the exact text or diff, and the evidence. "Be more careful" is not a fix.
- Happened once and cheap to repair? Leave it out.
- Look for a rule that already says it. If it was ignored, a second copy will not help: move it up this
  list, or make it shorter.
- Removing a step, a question, or a doc that did not help counts as a fix. Look for at least one.
- Nothing worth fixing? Say so and stop there.

## 6. Write and approve

Write `retro.md` in the task folder from `templates/retro.md`. One page. Delete empty sections.

Show the headline and the numbered fixes in chat, then ask which to apply. Apply only those, and mark
each one in `retro.md` as applied or declined. Do not change finished task docs to match what happened: the
difference is the lesson. A fix in another repo, such as a skill from a plugin, is a suggestion with its text
ready to paste.

Do not commit unless the user asks. `retro.md` can quote session logs, so leave out secrets and private data.
