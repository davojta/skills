# Design: <name>

Tier: <smol | medium | big> · Date: <YYYY-MM-DD> · Proposal: [proposal.md](proposal.md) <!-- medium/big only -->

## Success check

<!-- smol only. medium/big: delete this section, it is in proposal.md. -->

- Check: `<test / command>` → <expected result>. Today: <value, or "n/a">
- Must not change: <API, output, data, existing tests>

## Data flow

<!-- 3–7 parts. Name real components. Add a line under it only for a part whose job is not clear from its name. -->

```
<input: Type> → [<Component A>] → [<Component B>] → <output: Type>
```

## Contracts

<!-- Only types and signatures that other code, data, or people depend on. Internal ones are the implementer's choice. -->

| Symbol | File | Before | After |
|--------|------|--------|-------|
| `<func / type>` | `<path>` | `<old signature, or "new">` | `<new signature>` |

## Complexity

<!-- Only parts beyond plain functions + data. None? Delete this section. -->

- `<cache / queue / pattern / dep>`. Why complex: <use case / constraint>. Simpler option rejected: <option>, because <reason>.

## Smoke test

<!-- The first slice: the thinnest path that really runs. Built first. -->

- Run: `<one command or URL>` → <expected result>, in <seconds / minutes>
- Proves: <the riskiest guess it tests>
- Hardcoded or left out for now: <list>

## Test scenarios

<!-- T1 is the slice. Add more only for a different risk. -->

- **T1 positive**: given <input>, <call / command> → <exact output or state>
- **T2 negative**: given <invalid or edge input>, <call / command> → <rejected how, nothing changed>
- **T3 error**: given <dependency fails>, <call / command> → <error / exit code, no partial writes>

## HITL

<!-- smol: delete this section. medium: 1–2. big: 3–5. -->

- **[HITL-1]** Check: <what>. Why: <risk if wrong>. How: <file / command / page>.

## Stages

<!-- big: delete this section, tasks.md has it. smol: 1–5 stages, Slice first, no Red/Green.
     medium: as below (SKILL.md section 6). Only Red ends with failing tests. -->

Full check (`<typecheck>`, `<lint>`, `<all tests>`): before stage 1, after Green (medium), and at the end. In between: typecheck and the unit tests for the change, once. More only for a stage marked `Risky`.

Agents: the leading session spawns the marked agent with the marked effort, and does not build itself.
`low-dev` failed? Once more with high effort, then `mid-dev`. Over 10 files or several modules in a stage?
Split it over parallel `low-dev` agents, then one check by `mid-dev`, or by `high-dev` if `Risky` or before HITL.

1. [mid-dev:medium] Slice: `<files>`. Done when: T1 and the smoke test pass. Then the explain stop: the user explains the change to a colleague in about 5 sentences, before the agent shows its own version. Ask 1–3 reviewer questions without fixes, then compare. Log what they missed in `~/.agent/learning-log.md`. "skip" is fine. <!-- smol, or already done: delete the stop -->
2. [mid-dev:medium] Red: `<files>`. Done when: T1 passes, new tests fail on the stub error only.
3. [low-dev:medium] Green: `<files>`. Done when: smoke test and full check pass. `high-dev` checks, then stop at [HITL-1].
4. [low-dev:medium] <rest>: `<files>`. Done when: full check passes.
