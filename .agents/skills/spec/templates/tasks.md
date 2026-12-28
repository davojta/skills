# <name>: Tasks

Design: [design.md](design.md) · Validation: [validation.md](validation.md)

Format: `- [ ] T<NNN> [<agent>] [P?] <what>`: `<files>`
- Agent: `[low-dev]` haiku, `[mid-dev]` sonnet, `[high-dev]` opus. Effort: medium for all.
- `[P]`: can run in parallel (different files, no dependency).
- `HITL-n`: stop, ask the human, continue only after the check passes.
- Tests: each task runs only the tests for what it changed, once. The full suite runs once, at
  the end. Risky task (migration, data loss, concurrency)? Check as much as needed.

## Phase 1: Setup

- [ ] T001 [low-dev] <deps / config / scaffolding>: `<files>`

## Phase 2: Red (core stubs + tests)

- [ ] T002 [high-dev] Core types and function stubs from design.md (real signatures, bodies throw): `<files>`
- [ ] T003 [mid-dev] Core tests T1–T3 from design.md, against the stubs: `tests/...`
- [ ] T004 [low-dev] Run `<test command>`: tests fail on the stub error only, report anything else

## Phase 3: Green (core implementation)

- [ ] T005 [mid-dev] [P] <component A>: `<files>`
- [ ] T006 [mid-dev] [P] <component B>: `<files>`
- [ ] T007 [low-dev] Run `<test command>`: core tests pass. Red tests unchanged
- [ ] **HITL-1**: <check from design.md>

## Phase 4: Integration

- [ ] T008 [mid-dev] <wire components, CLI, errors>: `<files>`

## Phase 5: Polish

- [ ] T009 [low-dev] Run `<test command>` and `<lint command>`, report failures
- [ ] T010 [low-dev] [P] Update docs: `<files>`

## Dependencies

- T002 blocks T003; T003 blocks T004
- T004 blocks T005, T006 (Red before Green)
- T005, T006 block T007; Green before integration and polish

## Task detail

<!-- Only for tasks that need more than one line. -->

### T002 <name>

- Goal: <one line>
- Do: <steps>
- Done when: <test / check>
