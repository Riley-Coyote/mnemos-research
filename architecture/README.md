# Architecture

Audits, proposals and mathematical models of Mnemos (track **G-02**, and later
proposals that grow from it).

## What goes here

- `A-001-g02-audit/` · the read-only architecture audit (**submitted
  2026-12-06**, Claude Code, mnemos-mcp@c54faa8). Contents, per the
  [assignment](G-02-assignment.md):
  - `map.md` · an implementation-grounded architectural map
  - `audit.md` · the detailed audit, with file and symbol references
  - `capability-matrix.md` · implemented / partial / absent / unverified
  - `candidate-mechanisms.md` · minimal learning mechanisms
  - `experiments.md` · proposed experiments and falsification criteria
  - `open-questions.md` · open questions and risks
  - `learning-map.html` · the illustrated map; schematic SVG in `assets/A-001-learning-map.svg`
  - `probes/` · scripts run against throwaway stores
- `A-###-slug.md` · later models, analyses and proposals.

## Rules for this folder

- **Pin the code.** Every claim about Mnemos names the `mnemos-mcp` commit
  SHA (or released version) and the file and symbol it rests on. The code at
  that commit decides; docs, wikis and memories only say where to look.
- **Separate fact from reading.** `[OBS]` for what the code does, verified by
  reading *and*, wherever possible, running it against a throwaway store;
  `[INF]` / `[SPC]` for what that might mean for development.
- **Retired designs are history, not current.** Mnemos's three-layer climb,
  functional memory in the wake, and the substrate with its handlers and
  modulators were retired in September–October 2026 (see `mnemos-mcp`'s
  `CLAUDE.md`). An audit may study them, labelled as retired.
- **Proposals don't touch production.** A proposal here becomes a
  `decisions/` record, then, if accepted, an ordinary pull request to
  `mnemos-mcp` under its rules.
