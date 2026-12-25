# CHG-003 — Figure Sets Designed for Each Organization

**Date**: 2026-12-24
**Source**: Owner, in conversation: "Just want to make sure we are building a skill to create a navigator for an organization based on the model. The figure mocks are for demo in this organization only. When other organization uses the skills, the figures will be regenerated upon the context and model."
**Status**: Applied
**Affects**: R-021 (revised), SC-003, T16 (rescoped), the scene design note

## The Change

The skill must not ship one fixed set of figures. The drawings first made in T16 (a chat-screen front desk, hard-hat skill workers, icons for skills, GitHub issues and task files) fit this organization only. Every organization that uses the skill gets figures and item icons designed from its own context and model.

## Decisions (owner, 2026-12-24)

| Question | Decision |
|---|---|
| Where an organization's set lives | With its org model: `OrgDocument/orgModel/navigator-figure-set.js`, one set per organization, reused by every build and regenerated when the model changes. A single file, because the orgModel's folders are read as model folders |
| A default set in the skill | Yes: a neutral default with no organization's context, so the page always builds; the workflow then offers to design the organization's own set |

## What Changed

**In the skill** (`edps-process-navigator` 0.3.0):

- `assets/figure-core.js` — what every organization shares: drawing helpers, colour tokens (light and dark, overridable per set), item badges that differ by shape, message tokens, the **new** badge, the step-inside sign, and `load(set)`, which checks a set against the contract.
- `assets/default-figure-set.js` — the neutral default set.
- `references/figure-set.md` — the contract (file format, helpers, rules) and how to design a set from an organization's models.
- `scripts/check_figures.py` — checks any set against the contract; with `--orgmodel` it reports how each entity gets its icon, and `--strict` fails when one is not listed.
- `scripts/build_figure_sheet.py` with `assets/figure-sheet.html` — the figure sheet an owner reviews.
- `scripts/test_figures.py` — 15 tests, on the default set and on sets the tests write; none use an organization's own set.
- SKILL.md: workflow steps 1 (design or update the figure set) and 2 (show the owner the figure sheet).

**In this organization**: the drawings from T16 became `OrgDocument/orgModel/navigator-figure-set.js`, "AI-assisted skill development", with an explicit icon for all 45 entities in today's diagrams (`check_figures.py --orgmodel --strict` passes). The 01/03 mock uses it.

**In this project**: R-021 revised; SC-003 and goals.md's constraint follow it; T16 rescoped to the figure core, default set, contract, checker, sheet and this organization's set; the scene design note says where figures come from.

## Verification

- `check_figures.py` passes for the default set and, with `--orgmodel --strict`, for this organization's set (45 of 45 entities listed).
- `run_suite.py`: 108 of 108.
- `build_metadata.py --index OrgDocument/orgModel --check`: index unchanged by the new file.
