# Rules Review — Answering from the orgModel Alone

**Project**: 16 - Extract rules  
**Task**: T13  
**Date**: 2026-12-30  
**Status**: Confirmed by the owner 2026-12-30

## How it was run

A fresh agent, with no context from the project's conversation, was given five questions chosen with the owner and one instruction: read only `OrgDocument/orgModel/`, never `OrgDocument/projects/` or `.github/`, and do not follow source references. It had to name the rule behind each answer and list every file it opened.

## Files opened

17 files, all in the orgModel: `README.md`, `hierarchy-index.md`, `01/main.md`, and the `rules.md` of all 14 models. No project file, no skill file and no `rules.json` was opened; the agent listed the rules files with `find` (paths only).

## Answers

| # | Question | Answer (abridged) | Rules cited | Checked |
|---|---|---|---|---|
| 1 | Can a model integration plan be applied before anyone accepts it? Who accepts in solo mode? | No. The process owner accepts it; in solo mode the developer, stated explicitly. Only the Org Model Update step writes to the orgModel | BR-041, BR-040 (01/06); BR-005 (01); BR-055 (03) | Correct |
| 2 | When may a task, and a skill in a workflow, be marked complete? | A task when its acceptance criteria are met, each testable; a skill when its completion gate passes, and the skills that need it wait; a completed skill is not re-run | BR-007 (01/01); BR-018 (01/04); BR-049, BR-051 (01/08); BR-003 (01) | Correct |
| 3 | What happens to dependent screens when a UI model entry changes? | They are regenerated with a changelog entry, not just flagged; screens trace to UI model entries, never to entities directly | BR-037, BR-035 (01/05/03) | Correct; the agent noted the rules do not say who starts the regeneration or when |
| 4 | Must every use case trace to a requirement? | It *should*, not must; the changelog says it was made *should* on purpose | BR-032 (01/05/02); compared with BR-013 (01/02), BR-015 (01/03) | Correct |
| 5 | Which rules apply to Compliance and Validation, inherited ones included? | Its own BR-045 to BR-048, and BR-001 to BR-005 from the process root; nothing from siblings | 01/07, 01 | Correct, and it applied "a rule governs its model and every model below it" without being told twice |

## Observations

- **The rules were enough.** No answer needed a domain model, a project file or a rule source. The changelog of a model's rules (question 4) was useful context.
- **BR-048 names "model 05/01"**, a path relative to the process. The agent read it correctly, but "01/05/01" (or the model's name) would be clearer. A small fix: revise BR-048's statement.
- **Question 3 exposed a gap, not an error.** The rules say screens are regenerated, not who starts it. That belongs in the process or use-case models, not in a rule; no change proposed.

## Owner's feedback

2026-12-30: the owner said the rules look right, confirmed the rules read correctly and the answers needed no project file, and asked for the BR-048 fix.

## Fixes made

- **BR-048** revised through `apply_rules.py` ([rules-proposal-review.json](../Analysis/rules-proposal-review.json)): "…uses the boundary validation of the Process Modeling and Hierarchy model (01/05/01)…". 01/07's rules changelog has version 1.1 "Owner review: revise BR-048". Rules check: 0 errors.
- **`rules_model.py --render`** wrote every proposal's Markdown to `rules-proposal.md`, so rendering the review proposal overwrote the migration's. It now writes beside the JSON under the same name (`rules.json` still gives `rules.md`); a test covers a second proposal in the same folder. The migration's `rules-proposal.md` was restored from git.
