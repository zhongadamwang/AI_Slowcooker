---
name: edps-skill-navigator
description: Recommend which EDPS skill or sequence of skills fits a request, and what to run next on a project, by matching the request against the skill catalogue and checking which artifacts the project already has - then run the chosen skill if the user agrees. Use when the user asks which skill to use, what to do next, how to get from what they have to what they want (for example "turn these notes into a schedule"), or describes a goal in general terms without naming a skill. For running and tracking a whole multi-skill workflow with saved state, use edps-workflow-orchestrator.
license: MIT
metadata:
  version: 3.2.0
  last-updated: "2026-12-30"
---

# EDPS Skill Navigator

Answer "which skill, in what order, starting from here?" for a single request. The answer comes from two sources only: the skill catalogue and the project's actual files.

- **The catalogue**: the Skill Catalogue in [`edps-workflow-orchestrator/SKILL.md`](../edps-workflow-orchestrator/SKILL.md) gives every skill's ID, category, and prerequisites. It is the single source for the order skills run in; do not keep a separate dependency list here.
- **What each skill does and when to use it**: each skill's own `description`, listed in [`../README.md`](../README.md).
- **Where the project stands**: the files that exist under `OrgDocument/projects/[NN] - [Project Name]/` and the relevant `OrgDocument/orgModel/` folders.

When the request is about the organization's processes rather than a project's own work, answer from the orgModel, following the [alignment contract](../edps-model-validatealignment/references/cross-model-alignment-contract.md)'s context rule (Section 3.6):

> Work from the orgModel: its documents, including each model's `rules.md`, are meant to be enough. Source references (rule sources, Source Requirements lines, Requirements Source sections, links into `OrgDocument/projects/`) are for tracing only. Open a project's source materials or analysis only when the task is to trace something, or the user allows it.

## Workflow

### 1. Identify the goal

Restate what the user wants as an outcome ("a schedule", "use cases for the dispatch boundary", "validated alignment"). If the request could mean two different outcomes, ask one short question with the options instead of guessing; for example "clean up requirements" could mean `edps-requirements-sanitize` (remove technical noise) or `edps-requirements-merge` (reconcile several sources).

### 2. Find the target skill

Pick the skill whose description matches the outcome. If several skills each produce part of it, the target is the last one in the chain.

### 3. Work back to what exists

Walk the target's prerequisites in the catalogue. For each, check whether its output already exists in the project (for example `artifacts/Analysis/requirements.json` for `edps-requirements-ingest`). Stop at the first prerequisites whose outputs are present. The path is the skills between there and the target, in catalogue order.

Note conditions the catalogue states: `edps-usecase-generatemodel` needs a declared `boundary_type`; `edps-ui-generatemodel` and the `screen-*` skills apply only to software boundaries; `edps-requirements-sanitize` applies only to mixed-perspective sources.

### 4. Recommend

Give:

- the target skill and why it fits;
- the path of skills to run, each with the file it will read and the file it will write;
- which steps can be skipped because their output already exists, and which existing outputs look stale or incomplete (check them with `run_gate.py`, below);
- anything the user must decide or supply first (a source document, a boundary type, a stakeholder answer).

Keep it short: a few lines per step. Then offer to run the first step. Run nothing that writes files until the user agrees.

### 5. Hand over larger work

If the path is long (more than about four skills), the user wants to follow a whole archetype (`standard`, `rapid`, `compliance`), or the work will span sessions, recommend `edps-workflow-orchestrator`, which tracks progress in `project-state.json`.

## Checking existing outputs

To tell whether an existing output is complete enough to build on, run that skill's completion gate:

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py <skill-name> \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

A failed or incomplete gate means the step should be re-run or fixed before the steps after it.

## Pending decompositions

When the request concerns an orgModel process (what to do next on a model, or on a project linked to one), also read the process's `hierarchy-index.md`, which `edps-hierarchy-management`'s build/refresh writes:

- For each control under **Pending Sub-Models** (disposition `planned`), suggest **"decompose [control label]"** with `edps-hierarchy-management`, then `edps-documentation-automation` for the new sub-model. Give the control's id, its model and the rationale shown.
- If the **Decomposition Dispositions** table shows controls under **Not recorded**, suggest recording a disposition for each first: they fail `edps-hierarchy-validation`'s HC-1, and so the S10 gate. `python3 .github/skills/edps-hierarchy-validation/scripts/check_decomposition_coverage.py <process-folder>` lists them.

Leaf-by-decision and out-of-scope controls are finished; suggest nothing for them.

## Example

> "We have meeting notes about a new returns process. I need a delivery schedule."

- Target: `edps-plan-buildschedule`.
- Project has no `artifacts/Analysis/` outputs yet, and the notes mix business and IT detail.
- Path: `edps-requirements-sanitize` → `edps-requirements-ingest` → `edps-goals-extract` → (`edps-process-scopemin`, if an MVP cut is wanted) → `edps-plan-derivetasks` → `edps-plan-estimateeffort` → `edps-plan-buildschedule`.
- Seven steps: suggest `edps-workflow-orchestrator` with the `standard` archetype, or start with `edps-requirements-sanitize` on the notes.

## Integration

**Reads**: the orchestrator's Skill Catalogue, each skill's description, the project's files

**Hands over to**: the recommended skill, or `edps-workflow-orchestrator` for multi-step workflows
