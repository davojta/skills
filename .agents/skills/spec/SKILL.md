---
name: spec
description: Size a change (simple / smol / medium / big) and write the matching spec docs - plan mode, design.md, input→proposal→design, or research→proposal→design→tasks→validation. Use when the user asks to spec, plan, design, or scope a feature or change before coding, or invokes /ds:spec.
argument-hint: "[simple|smol|medium|big] <path/to/input.md | what to change> [slug: name]"
---

# spec

Turn a change request into the smallest spec that fits its size and risk.

## Style (all docs)

- Short, in full simple sentences. No filler, no marketing words.
- **Fix the what, leave the how.** Write the goal, limits, contracts, and checks. Leave internal
  steps, helpers, and private types to whoever builds it: written steps block better solutions.
- **One fact, one place.** Link to it from other docs, do not repeat it.
- **Delete empty sections.** A template is a menu, not a form.
- Length limits, in lines: `proposal.md` 50, `design.md` 80 (smol), 120 (medium), 160 (big),
  `research.md` 120, `tasks.md` 50. Over the limit? Cut detail first, then scope.
- Plain language: common words, short sentences, active voice. Say what happens, not an
  abstraction of it ("retry the download 3 times", not "add resilience").
- Explain each domain term or acronym once, on first use.
- Bullets and tables over prose. One idea per line.
- Real file paths and real type names from this repo. Read code before writing.
- Mark facts: ✅ verified in code, ⚠️ assumption, ❌ unknown.

## Design principles (proposal, design, tasks)

KISS. A tired developer must understand the design at 3 AM during an incident.

- Follow the project's existing design rules first. Read `CLAUDE.md`, `AGENTS.md`,
  `ARCHITECTURE.md` (and `docs/architecture*` if present) before designing. They win over
  the defaults below. If the change must break one, say so and ask the user.
- Pick the simplest solution that works today. No speculative design, no "for later".
- Prefer plain functions and data over patterns, layers, and frameworks. No interface
  with one implementation, no config for one value.
- Reuse what the repo already has before adding a new dependency or abstraction.
- Every complexity (new layer, pattern, cache, queue, concurrency, new dependency) must be
  justified by a real use case or domain constraint. Write it as a laconic comment next to it:
  `> Why complex: <use case / constraint>. Simpler option rejected: <option>, because <reason>.`
  The same reason goes into the code as a short comment when it is implemented.
- No justification, no complexity. Cut it.

## Success check (every tier)

Say how we will know the change worked, before saying how to build it.

- Name the check: a test, a command, or a number to beat. Add today's value if there is one;
  run the command to get it. Not run? Mark it ⚠️.
- Name what must not change: public API, output, data, existing tests.
- Only a human can judge it (looks, wording)? Say who looks at what.
- It lives in one place: the plan (simple), `design.md` (smol), `proposal.md` (medium, big).

**Scored change**: success is a number to beat (speed, accuracy, size). `Contracts` lists only
signatures that must stay as they are. `Stages` are: measure, try, keep a change only if the
number is clearly better and tests pass.

## 1. Pick the tier

Read the code the change touches. Estimate files and modules. Pick the tier by the
**highest** matching column. State the tier, the risk level, and a one-line reason for each
before writing anything, so the user can correct them. The input asks for several results that could ship alone? Propose a split first, and
spec only the first one. The user can force a tier as the first argument (`/ds:spec smol ...`).

| Tier | Files | Modules | Risk | Output |
|------|-------|---------|------|--------|
| simple | 1–10 | 1–3 | minimal | plan mode, no docs |
| smol | 11–20 | 4–10 | slight | `design.md` |
| medium | 21–40 | 11–20 | medium | `input.md` → `proposal.md` → `design.md` |
| big | 41+ | 21+ | high | `input.md` → `research.md` → `proposal.md` → `design.md` → `tasks.md` + `validation.md` |

Module = a top-level package or folder under the source root (e.g. `src/<pkg>/`), plus `tests/`,
`docs/`, CI, or packaging config.

Risk = what happens if the change goes wrong:

- **minimal**: easy to revert, and tests would catch it.
- **slight**: users could notice, but a revert fixes it.
- **medium**: it changes a public API, a schema, login or permissions, or something other teams or
  services use.
- **high**: a revert cannot undo it: data loss, a one-way migration, payments, leaked secrets.

**Small but high risk** (simple or smol by files and modules): use medium, not big. The dangerous
stage is marked `Risky`, and a HITL stop comes before it runs on real data or users.

## 2. Where docs go

- Argument is a path to an existing `input.md`: write all docs next to it, in its folder.
  Do not touch `input.md`. A doc you would write is already there? Ask before replacing it.
- Argument is free text: check `docs/tasks/` in the repo.
  - It exists and is not empty: write to `docs/tasks/<YYYY-MM-DD>-<slug>/`.
  - Missing or empty: call `AskUserQuestion` before writing. Options: `docs/tasks/<YYYY-MM-DD>-<slug>/`
    in this repo (Recommended), or a separate folder the user names (via "Other").
  - Use today's date. Slug is short kebab-case.

If `docs/tasks/ledger.toml` exists, also write `task.md` (template: `templates/task.md`).
Set `parent:` when the change belongs to an umbrella task.

## 3. Tier workflows

### simple

Call `EnterPlanMode`. The plan has: goal (1 line), success check, files to change, the
steps with their agent markers (section 7), and one test to add or run. No docs on disk.

### smol

1. Write `design.md` from `templates/design.md`.
2. Run the **design grill** (section 4), one round only.
3. Skip the `HITL` section.
4. `Stages`: 1–5, starting with **Slice** (section 6), each with an agent marker (section 7).

### medium

Write the docs in this order. Each one reads the previous one.

1. `input.md`: the user's input, free form, copied as given. No template, no rewording.
   Skip if it already exists.
2. `proposal.md` (`templates/proposal.md`): summary (1–3 sentences), why (1–3 sentences),
   high-level overview of what changes.
3. `design.md` (`templates/design.md`) with **1–2 HITL markers**. Run the **design grill**
   (section 4) first. `Stages` follow section 6, each with an agent marker (section 7).

Stop after `proposal.md` and run the **proposal gate** (below) before writing `design.md`.
Then run the **sketch stop**, and after the slice the **explain stop** (section 5).

**Proposal gate**

1. Summary in chat, 3–6 bullets: what changes, why, the riskiest part. Highlight (bold)
   anything unclear, risky, or costly to change later.
2. Grill (section 4) on the proposal: the direction itself, every `Open decisions` item,
   and any ⚠️ assumption or ❌ gap that matters.
3. Write the answers back to `proposal.md` (tick the decision, note the pick). Then continue.

### big

1. `input.md`: as for medium.
2. `research.md` (`templates/research.md`): existing patterns in the code, verified facts
   vs assumptions vs gaps, decision matrix, **first slice**. Use subagents for broad code
   search if needed.
3. `proposal.md`, as for medium. Run the proposal gate, and ask there: **slice first?** (below)
4. `design.md` with **3–5 HITL markers**. Run the **sketch stop** (section 5), then the
   **design grill** (section 4) first.
   No `Stages` section: `tasks.md` has them.
5. `tasks.md` (`templates/tasks.md`): phases follow section 6, tasks follow section 7.
6. `validation.md` (`templates/validation.md`): one block per HITL marker, with exact
   CLI commands to run or the URL to open, and the expected result.
7. Ask once: **visual plan?** (below)

**Slice first?** The slice runs end to end and tests the riskiest guess in `research.md`.
Make it as small as possible: smol if you can, medium at most.

- **Build it before the design**: recommend this when a ⚠️ or ❌ could change the design.
  Choosing it is the user's OK to implement the slice, and only the slice.
  1. Spec and build it as its own change in `<folder>-slice/`. With a ledger, set `parent:`.
  2. Write `Slice result` in `research.md` and correct `proposal.md`. The direction changed?
     Run the proposal gate again.
  3. Run the explain stop (section 5) here, not in the build. The slice's own spec has neither stop.
  4. Design the rest. The slice stays as real code, so the build starts at Red.
- **Design it all now**: recommend this when the path is already proven in this repo.
  The slice is then phase 1, cut down to one task.

**Visual plan?** A page that shows the plan and tracks progress. Recommend it only when the work
spans several sessions or people. If yes, write `explainer.html` from `templates/explainer.html`.
At the end of each phase, update `tasks.md` first, then the page.

## 4. Grill

Ask before you write, so the doc holds no guesses.

- **Proposal grill** (in the proposal gate): direction, scope, out of scope, open decisions.
- **Design grill** (before `design.md`): data flow, types and signatures on the critical
  path, error handling, test scenarios, anything the code read left ⚠️ or ❌.

Steps:

1. List open points that change the doc. Drop points with an obvious default; write the
   default in the doc instead.
2. Drop points the user already answered in this session, in `input.md`, or at an earlier
   gate. Never ask twice.
3. Call `AskUserQuestion`: 1–4 questions, most important first, 2–4 options each,
   recommended option first with "(Recommended)".
4. Answers open new points? Ask again. Stop when none is left, or after 3 rounds (smol: 1).
   Put what is still open under `Open decisions` with its default, and go on.
5. Write each answer into the doc it shaped.

## 5. You first (medium, big)

Two short stops where the user thinks before the agent shows its answer, so they can defend the
design and explain it to colleagues. On by default. The user says "skip": go on, no second ask.

**Sketch stop**: after the proposal gate, before the design grill. Ask the user for a rough sketch:

- the data flow, and the 2–4 main modules with what each one hides
- what breaks first: edge cases, load, bad input
- why this is not one prompt

**Explain stop**: after the slice passes, before Red. Ask the user to explain the change to a
colleague who has not seen it, in about 5 sentences: what changes and why, what the slice proved,
and what is still missing (edge cases, performance, tests, docs).

Both stops work the same way:

1. Ask in chat as text, not with `AskUserQuestion`. Do not show or hint at your own answer: no
   design, no options, no recommendation.
2. Reply with the 1–3 weakest points, as questions and without fixes. At the explain stop, ask what
   a strict reviewer would ask. The user revises once.
3. Now show your answer and where the two differ. For each difference, say which one is better and
   why. The user's can be the better one.
4. Use the result. Sketch: it feeds the design grill, so do not ask again what it settled. Explain:
   the user's final text, in their words, starts the PR description. It shows the design is wrong?
   Fix the design first.
5. Add a block to `~/.agent/learning-log.md` (create it if missing): date, task folder, stop, and
   what the user missed, or "skipped". It is private: never copy it into the repo or a PR.

One attempt, one round of feedback. No questions about syntax or trivia. Unattended run? Move the
explain stop to the first HITL stop, so it does not block the build.

## 6. Build order

Get something real running first. smol: Slice, then the rest. medium and big: all four.
"Core" = the functions and types in `Contracts`.

1. **Slice.** The thinnest path that really runs: one real input, the real entry point, a real
   output. Make the `Smoke test` pass first, then write test T1 for that path. Hardcode the rest.
   It is one task.
   Too big? Cut cases and options, not layers. A refactor moves one caller.
   Done when: T1 and the `Smoke test` pass. If it shows the design is wrong, fix the design first.
   medium and big: then the explain stop (section 5).
2. **Red.** The other core types and functions with real signatures and bodies that throw,
   plus the other core tests. Done when: T1 passes, and the new tests fail on the stub error
   only, not on import, syntax, or setup errors.
3. **Green.** Fill the stubs. Do not edit the tests to make them pass; if one looks wrong, say why
   and ask first. Done when: smoke test and full check pass.
4. **Rest.** Remaining wiring, errors, docs. Done when: the full check passes.

**Check little, on purpose.** Models over-check by default, and that costs more time than it saves:

- **Full check** (typecheck, lint, all tests) at three points only: before the first change, after a
  big chunk that crosses modules (usually Green), and at the end. The first run shows what already fails:
  report it, do not fix it.
- **Quick check** for everything in between: typecheck and the unit tests for the change, once.
- Do not re-run passing tests, add benchmarks, or compare old and new output unless the spec asks.
- Found other work? List it at the end, do not do it.
- Risky part (migration, data loss, security, concurrency)? Mark it `Risky` in its stage or task,
  and check it as much as needed.

## 7. Markers

**HITL** (human in the loop). A point where a human must check before work continues.
Describe it once in the `HITL` section, and put `[HITL-1]` in the stage or task list where work stops.

Good HITL spots: data loss or destructive ops, public API or schema changes, security
and secrets, choices between options with real trade-offs, outputs that need human taste
(e.g. LLM output quality).

The human gets work that already passes. Before each HITL stop (skip this when the stop only asks
for a choice or for taste):

1. `high-dev` (opus) runs the tests and the HITL check, and reviews the diff since the last stop.
   It reports only problems that break a check, a contract, or `Must not change`.
2. The lead drops wrong findings. `low-dev` or `mid-dev` fixes the rest, and `high-dev` checks
   only what was fixed. One round is normal; a second only for a `Risky` part.
3. Show the human the result, what is still open, and what to decide. Wait for the OK.

**Delegation** (every tier). The session that runs the spec leads: it hands out the work, reads the
results, and runs the full checks unless a checking agent did. Agents build. Put one marker on each plan step (simple), stage
(smol, medium), or task (big), with the cheapest agent and effort that can do it:

| Marker | Agent | Use for |
|--------|-------|---------|
| `[low-dev:low]` | `low-dev` (haiku) | one decided edit repeated over many files, renames, docs, config |
| `[low-dev:medium]` | `low-dev` (haiku) | the default. Fill stubs that have failing tests, wiring: 1–3 files |
| `[low-dev:high]` | `low-dev` (haiku) | 1–3 files with real logic or edge cases, and a clear check |
| `[mid-dev:medium]` | `mid-dev` (sonnet) | Slice, Red, components of 4–10 files, checking a big chunk |
| `[high-dev:medium]` | `high-dev` (opus) | the check before each HITL stop and of `Risky` parts, a hard refactor or tricky bug |

- **Hand over a goal and a check**, not a list of steps: the goal, the files, the contract, and the
  test that must pass.
- **`low-dev` failed?** Try once more with `high` effort and the error. Failed again? Give it to `mid-dev`.
- **Check big chunks only.** A chunk is big when it has over 10 files or crosses modules. `mid-dev`
  checks it once, or `high-dev` if it is `Risky` or ends at a HITL stop. Never both. For smaller
  work, the tests are the check.
- **Few, big pieces.** One stage or task = one or more whole components with their tests and docs.
  A stage too big for one `low-dev` goes to several in parallel, split by component. `tasks.md` has
  5–10 tasks, and none of them only runs tests or updates docs. Project limits, such as PR size, win.
- `[P]`: can run in parallel (different files, no dependency).

Spawn the marked agent with the marked `effort`. If those agents do not exist, use a
general-purpose agent with the model from the table. For a long unattended run, start the leading
session on the strongest model you have (`fable` in Claude Code).

## 8. Finish

- Re-read every doc once. Cut any line that does not help someone implement or review, any
  step the implementer can work out, and anything said twice. Check the length limits.
- Check that file paths and type names exist (or are marked as new).
- Check design principles: every complex part has a `Why complex` line, or is cut.
- Check that the first stage or phase is the Slice (unless already built), and that the smoke
  test is one command or page that uses the real entry point.
- Check that every plan step, stage, or task has an agent marker, and most of the building is on `low-dev`.
- Report: the tier, the doc paths, the HITL list. Highlight (bold) what is unclear or
  important. Ask remaining open questions with `AskUserQuestion` (Grill rules, section 4),
  not as prose. Do not start implementing unless the user asks.
- big tier: next step is "execute tasks.md in <folder>" (see Markers for agents and HITL stops).
