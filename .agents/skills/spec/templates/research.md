# <name>: Research

Input: [input.md](input.md) · Status: <draft | complete | blocked>

## Question

<!-- One sentence. What we must find out before we design. -->

## Existing patterns

**<pattern name>**: `<path/to/file.py:line>`
```<lang>
# short real snippet
```
- Works: <why it fits>
- Does not apply: <limits>

## Findings

- ✅ <verified in code or docs, with ref>
- ⚠️ <assumption, needs check>
- ❌ <gap, unknown>

## Conflicts

<!-- Where the input, docs, and code disagree. Write "none" if they agree. -->

- <A> says <X> (`<ref>`), <B> says <Y> (`<ref>`). Use: <X, because ...> or ❌ ask the user

## Decision matrix

| Option | Pros | Cons | Effort | Pick |
|--------|------|------|--------|------|
| A | | | S/M/L | ✅ |
| B | | | | |

Decision: <option>. Why: <1–2 lines>.

## First slice

<!-- The smallest part that runs end to end and tests the riskiest ⚠️ or ❌ above. Real code, not a throwaway. -->

- Path: <one real input> → <real entry point> → <real output>. Size: <smol | medium>, ~<n> files
- Tests the guess: <⚠️ / ❌>. If wrong: <what changes in the design>
- Build it before the design: <yes | no>, because <reason>

## Slice result

<!-- Only after the slice is built. Otherwise delete. -->

- Proved: <what works, with the command and output>
- Broke: <guess that was wrong> → <change to the design>

## References

- <file paths, doc URLs, issues>
