# <name>: Tasks

Design: [design.md](design.md) · Validation: [validation.md](validation.md)

Format: `- [ ] T<NNN> [<agent>:<effort>] [P?] <goal>`: `<files>`. Done when: <check>
- Agent: `low-dev` haiku, `mid-dev` sonnet, `high-dev` opus. Effort: `low`, `medium`, or `high`.
  The leading session spawns them and does not build itself.
  `low-dev` failed? Once more with `high` effort, then `mid-dev`.
- `[P]`: can run in parallel. Everything else runs in order.
- `HITL-n`: stop, ask the human, continue only after the check passes.
- Full check (`<typecheck>`, `<lint>`, `<all tests>`): before T001, after Green, and at the end.
  Each task in between: typecheck and the unit tests for what it changed, once. No re-runs of passing tests. Only a task marked `Risky` gets more checks.

## Phase 1: Slice

<!-- Already built? Delete this phase. -->

- [ ] T001 [mid-dev:medium] <thinnest path through the real entry point>: `<files>`. Done when: T1 and the smoke test pass
- [ ] **Explain stop**: the user explains the change to a colleague in about 5 sentences, before the agent shows its own version. Ask 1–3 reviewer questions without fixes, then compare. Log what they missed in `~/.agent/learning-log.md`. "skip" is fine.

## Phase 2: Red

- [ ] T002 [mid-dev:medium] Other core stubs and tests: `<files>`. Done when: T1 passes, new tests fail on the stub error only

## Phase 3: Green

- [ ] T003 [low-dev:medium] [P] <component A>: `<files>`. Done when: <its tests> pass
- [ ] T004 [low-dev:high] [P] <component B>: `<files>`. Done when: <its tests> pass
- [ ] T005 [high-dev:medium] Check before HITL-1, one round. Done when: full check and smoke test pass, no open findings
- [ ] **HITL-1**: <check from design.md>

## Phase 4: Rest

- [ ] T006 [low-dev:medium] <remaining wiring, errors, docs>: `<files>`. Done when: <check>
- [ ] T007 [mid-dev:medium] Final check, fix small problems. Done when: full check passes
