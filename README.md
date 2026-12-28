# Dzianis Sheka Skills

| Skill | Description |
| --- | --- |
| [`spec`](.agents/skills/spec/SKILL.md) | Size a change (simple / smol / medium / big) and write only the spec docs that fit it. |
| [`grill-design`](.agents/skills/grill-design/SKILL.md) | Challenge a proposal or design before building it: faster path to a result, cheap validation, big unknowns, unjustified complexity, deep modules, and whether an HTML explainer is worth it. Asks in short rounds, then edits the docs. Question rounds based on [mattpocock/skills](https://github.com/mattpocock/skills). |
| [`grug-review`](.agents/skills/grug-review/SKILL.md) | Review a diff for proven bugs and for code a tired developer cannot follow at 3 AM. Small diffs (1–15 files) go to one `grug` agent on opus; big ones go to parallel `grug` agents on sonnet, one per batch. Inspired by [`grug-review`](https://github.com/stepankuzmin/skills/blob/main/.agents/skills/grug-review/SKILL.md) and [The Grug Brained Developer](https://grugbrain.dev/). |
| [`visual-review`](.agents/skills/visual-review/SKILL.md) | One-page HTML overview of a PR with diagrams, before/after code, and a grug review. Adapted from [visual-explainer](https://github.com/nicobailon/visual-explainer) by Nico Bailon. |
| [`diagram-design`](.agents/skills/diagram-design/SKILL.md) | One standalone HTML page with an inline SVG diagram or chart: architecture, flowchart, sequence, data flow, timeline, bar, waterfall, line, heatmap, scatter, sankey. Adapted from [diagram-design](https://github.com/cathrynlavery/diagram-design) by Cathryn Lavery. |
| [`dream`](.agents/skills/dream/SKILL.md) | Memory consolidation: mines recent Claude Code sessions for corrections, preferences and decisions, then proposes edits to your global memory and applies the ones you approve. |
| [`showboat-evidence`](.agents/skills/showboat-evidence/SKILL.md) | After a task, write a runnable [Showboat](https://github.com/simonw/showboat) script that proves each acceptance criterion, for you to run and post as PR evidence. |
| [`retro-for-speckit-task`](.agents/skills/retro-for-speckit-task/SKILL.md) | Retro on one finished `spec` / speckit task: compares the plan with what happened, reviews decisions and memory, finds what cost time and caused errors, then proposes at most five fixes and applies the ones you approve. |

Agent:

- `grug` gives a simplicity second opinion and reviews diffs for `grug-review`.

It rates findings with 12 pains (checked against *A Philosophy of Software Design* and *Tidy First?*), the Grug Scale, and a 0–10 grade.

## Sources

- [stepankuzmin/skills#7c3fa2c0275bcee7c1633a3ab6b0374e1a059b6e](https://github.com/stepankuzmin/skills/tree/7c3fa2c0275bcee7c1633a3ab6b0374e1a059b6e/.agents): repo layout, `cli.ts`, `grug` agent; `grug-review` adapts its `grug-review` skill
- Stepan Kuzmin's `grug` Claude Code plugin: the big-review batching flow
- [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer): `visual-review` layout, Mermaid zoom, and section structure (MIT)
- [cathrynlavery/diagram-design#0b9b10c](https://github.com/cathrynlavery/diagram-design/tree/0b9b10cab3dbf695642fa1a6c4b4f60df9083689/skills/diagram-design): `visual-review` architecture delta diagram and verifier, plus `diagram-design` and its `types/` reference files for flowchart, data-flow, timeline, bar, heatmap, sequence, line, sankey, scatter, waterfall, architecture (MIT)
- [mattpocock/skills#6634aff](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling): `grill-design` question rounds are based on its `grilling` skill

## Install

Claude Code and Codex install the whole `ds` plugin: `spec`, `grill-design`, `grug-review`, `visual-review`, `diagram-design`, `dream`, `showboat-evidence`, `retro-for-speckit-task`, and the `grug` agent. Only the Skills CLI can install a single skill.

### spec only

Skills CLI:

```bash
npx skills add davojta/skills --skill spec
```

### grug-review and agents

Skills CLI (skill only, no agents; it reviews inline with its bundled `rules.md`):

```bash
npx skills add davojta/skills --skill grug-review
```

### visual-review only

Skills CLI:

```bash
npx skills add davojta/skills --skill visual-review
```

### diagram-design only

Skills CLI:

```bash
npx skills add davojta/skills --skill diagram-design
```

### dream only

Skills CLI:

```bash
npx skills add davojta/skills --skill dream
```

### Whole plugin

Claude Code, including the grug agent:

```bash
claude plugin marketplace add davojta/skills
claude plugin install ds@davojta
```

Codex:

```bash
codex plugin marketplace add davojta/skills
codex plugin add ds@davojta
```

### From a local clone

Pass the clone path instead of `davojta/skills`:

```console
❯ claude plugin marketplace add /Users/alex/projects/skills
✔ Successfully added marketplace: davojta (declared in user settings)

❯ claude plugin install ds@davojta
✔ Successfully installed plugin: ds@davojta (scope: user)
```

After editing a skill, refresh it:

```bash
claude plugin marketplace update davojta
claude plugin update ds@davojta
```

## Usage

### spec

```bash
/ds:spec path/to/task/input.md        # skill picks the tier
/ds:spec smol path/to/task/input.md   # force a tier: simple | smol | medium | big
/ds:spec Add retry to S3 downloader   # free text, no input file
```

With a free-form `input.md` kept outside the repo, force the `medium` tier:

```bash
/ds:spec medium /Users/alex/ai_tasks/ai-super-duper-web-service/2026-10-24-speedup-debug-tool-deployment/input.md
```

`proposal.md` and `design.md` go next to `input.md`. The skill stops after `proposal.md` to ask about open decisions.

Every build starts with a first slice: the thinnest path that really runs, checked with one smoke test. For a `big` change, the skill can build that slice before it writes the design, and can add `explainer.html`, a page that tracks progress.

For `medium` and `big`, you think first at two short stops: you sketch the design before the skill shows its own, and you explain the change to a colleague after the first slice. Say "skip" to pass. What you missed goes to `~/.agent/learning-log.md`, a private file outside the repo.

With free text, docs go to `docs/tasks/<date>-<slug>/` if the repo already has `docs/tasks/`. If it does not, the skill asks whether to create that folder or use one you name.

### grill-design

```bash
/ds:grill-design docs/tasks/2026-10-24-faster-deploy/   # all docs in a task folder
/ds:grill-design path/to/design.md                      # one doc
/ds:grill-design                                        # the plan in this conversation
```

### grug-review

```bash
/ds:grug-review                       # review the current diff; skill picks small or big
/ds:grug-review 42                    # review PR #42
/ds:grug-review big 42                # force parallel batches
```

### visual-review

```bash
/ds:visual-review                     # current branch vs main
/ds:visual-review 42                  # PR #42
/ds:visual-review HEAD                # uncommitted changes
```

Writes `~/.agent/diagrams/visual-review/<repo>/<pr-N or branch>/overview.html` and opens it.

Review of PR #3, light theme (summary, numbers, files) and dark theme (flow):

![visual-review, light theme](docs/images/visual-review-light.png)
![visual-review, dark theme](docs/images/visual-review-dark.png)

The page uses:

- Theme: tweakcn [DE-Swiss-Design](https://tweakcn.com/r/themes/cmluqysmw000204ji34jja0ul) on the [shadcn/ui](https://ui.shadcn.com) token structure
- Diagrams: [pele](https://github.com/obsidianmd/pele) 1.3.0 (MIT), which renders Mermaid syntax
- Icons: [Lucide](https://lucide.dev) via `lucide-static` 0.460.0 (ISC)
- Font: [Inter](https://fonts.google.com/specimen/Inter) (Google Fonts)

### retro-for-speckit-task

```bash
/ds:retro-for-speckit-task docs/tasks/2026-10-24-faster-deploy/      # finds the PR and sessions itself
/ds:retro-for-speckit-task docs/tasks/2026-10-24-faster-deploy/ 42   # with the PR number
```

Writes `retro.md` in the task folder. Session timings come from Claude Code logs in `~/.claude/projects`; without them it uses git and the PR only.

It also asks for your own reflection: what was painful, where you relied on AI too much, and what to do by hand next time. Your answers go to `~/.agent/learning-log.md`, never to `retro.md`.

## Release

Bump the version in a PR. Merging it publishes the release.

```bash
npm version <patch|minor|major> --no-git-tag-version --ignore-scripts=false
```
