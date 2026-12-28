---
name: grill-design
description: Grill an existing proposal or design before anyone builds it - faster path to a result, cheap validation, big unknowns, unjustified complexity, deep modules, and whether an HTML explainer is worth it. Use when the user asks to grill, challenge, stress-test, or simplify a proposal, design, or plan, or invokes /ds:grill-design.
argument-hint: "[path/to/task-folder | proposal.md | design.md]"
---

# grill design

Find what to cut, what to prove first, and what we do not know, while changes are still cheap.

`spec` writes the docs. This skill challenges docs that already exist, then edits them.
It does not implement anything.

The question rounds are based on `grilling` from [mattpocock/skills](https://github.com/mattpocock/skills).

## 1. Load

- Argument is a folder: read every doc in it, and the parent proposal or design it links to.
- Argument is a file: read it and the docs next to it.
- No argument: use the plan in this conversation. None? Ask which doc.

Then read the project's rules (`CLAUDE.md`, `AGENTS.md`, `ARCHITECTURE.md`) and the code the design touches.

Do not ask again what the docs, or the user in this session, already decided. Reopen a decision
only with evidence the docs do not mention, such as a code fact, and show it.

## 2. Check the six lenses

Do this alone, before the first question. **Facts are your job, decisions are the user's.**
If code, docs, or a quick read-only command can answer it, look it up. Anything that installs,
writes, or takes more than a few minutes is a spike: propose it.

| Lens | Ask | A finding looks like |
|------|-----|----------------------|
| **Faster** | What is the smallest version that gives a real result? Which stage gives it? What will force a second round of work or review? | "Stage 4 is the first one a user can try. Move it to 1, with a hardcoded config." |
| **Validation** | What one command or page shows it works? How long does it take? What does it give today, before the change? Can each stage be checked alone? | "T1–T3 mock the API, so a broken client passes. Add one real call." |
| **Unknowns** | Which assumption (⚠️ in `spec` docs), gap (❌), or claim with no source would change the design if it is wrong? | "Assumes the API returns stable ids. Nobody checked. The dedupe depends on it." |
| **Complexity** | Remove this part: which real use case of today breaks? | "The queue handles 5 jobs a day. A loop does it." |
| **Deep modules** | Which decision can hide behind a small interface? Which modules only pass data through? | "Three callers know the retry rule. Put it inside `fetch(url)`." |
| **Explainer** | Would a picture make the review faster than the text does? (section 4) | "5 components, 2 reviewers: yes." |

Notes:

- **Unknowns.** An unknown is **big** when a wrong guess changes the design, not just the code.
  Each big one gets one way out: look it up now, a throwaway spike (one question, a time limit,
  a pass/fail result), ask a named person, or accept the risk. Spikes go before any stage that
  depends on them.
- **Deep modules.** Deep = small interface, much hidden behind it. Write the signature and list what
  the caller no longer needs to know. The list is empty? Do not extract. Prefer merging two shallow
  modules over adding a new one. One implementation needs no abstract interface.
- **Complexity.** "For later" is not a use case. If the use case is real, record it as the
  design's `Why complex` line and move on.

## 3. Grill

First show the result of the check, one short block per lens: ✅ fine, or ❗ with one line per finding
and its evidence (`file:line` or doc section). The explainer lens gets "yes" or "no" with the reason.
No ❗ and explainer "no"? Say "nothing to grill" and stop. Do not invent questions.

Then ask in **rounds**. A round holds only questions that do not depend on each other's answers.
Questions that depend on an open answer wait for the next round.

```
❓ **Q1 · Faster: ship without the cache?** Stage 2 adds a cache, but nothing measured a slow read.
➡️ Yes, cut stage 2. Gives up: repeat reads stay at about 300 ms.

❓ **Q2 · Unknowns: spike the id format first?** Dedupe breaks if ids change between calls.
➡️ Yes, call the API twice and diff the ids, before stage 1.
```

- Ask in chat as text, not in a picker. The user must be free to answer something you did not list.
- "Yes" accepts your recommendation, so always say what it gives up.
- Most deleted work first: scope, then unknowns, then validation, then structure. No detail questions about a part that may be cut.
- At most 5 questions a round. Each ❓ is 2 short sentences at most, plus one ➡️ line.
- Usually 1–3 rounds. More open points than that means the scope is too big: propose a split.
- "I don't know" is an answer. It becomes an unknown with a way out, not a guess.
- Talking cannot settle how something should look or feel. Propose a throwaway prototype instead.
- The user says "wrap up": stop, use your recommendations for the rest, and list them as assumed.

## 4. HTML explainer: yes or no

Recommend **yes** when at least two are true:

- 4 or more running parts (services, processes, modules with their own state) interact.
- The change moves data along a new path.
- Someone other than the author must approve the design.
- The work spans several sessions or people, so progress needs one place to look.

`explainer.html` already exists (`spec` can write one)? Do not ask. Update it after the edits in section 5.

If yes, ask it as the last question of the last round. Otherwise the answer is **no**: the Markdown docs are enough, and a page is one more thing to keep true.

If the user agrees, write `explainer.html` next to the design, after the edits in section 5.
One self-contained file, light and dark, readable on a phone, top to bottom:

1. The problem and the result, 2–3 sentences.
2. Before → after diagram. Follow the `diagram-design` skill in this plugin for its style.
3. Decisions, each with its reason. Unknowns, each with its way out.
4. **Progress**: one row per stage with status (todo, doing, done, blocked), its check, and a link to the proof (commit, PR, or output).

The docs stay the source of truth, and the page only mirrors them. Add this line under `Stages`
in `design.md` (or at the top of `tasks.md`), so whoever implements it keeps the page current:

`> After each stage: mark it here first, then update Progress in explainer.html.`

## 5. Write it back

An answer that stays in the chat is lost. When no question is open:

1. List the edits in chat, one line each: doc, section, change. Wait for the user's OK.
2. Edit the docs:
   - Decisions: `proposal.md` (`design.md` if there is no proposal), with a one-line reason.
   - Cut parts: delete them from the design, and add a line to `Out of scope` if someone could add them back by mistake.
   - Spikes: first in `Stages` or `tasks.md`, with their pass/fail result.
   - Checks: `Test scenarios`, or `Done when` of the stage.
   - `input.md` is the user's text. Never edit it.
3. Read the edited docs once more. Contracts, stages, tasks, and tests must match what was cut.

The plan lives only in the chat? Reply with the revised plan instead of editing files.

## 6. Report

```
Verdict: build | spike first | split | rethink. <one-line reason>
Cut: <parts removed>
First result: stage <n>, checked with `<command>`
Big unknowns: <each with its way out, or "none">
Assumed: <recommendations the user did not confirm, or "none">
Explainer: <path, or "no, because ...">
```
