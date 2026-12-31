# orgModel

The organization's models: its processes, their boundaries and, in each model folder, its process flow, collaboration diagram, domain model with entity lifecycles, rules and test cases. Start from the [hierarchy index](hierarchy-index.md), which names every model folder.

## Context Rule

> Work from the orgModel: its documents, including each model's `rules.md`, are meant to be enough. Source references (rule sources, Source Requirements lines, Requirements Source sections, links into `OrgDocument/projects/`) are for tracing only. Open a project's source materials or analysis only when the task is to trace something, or the user allows it.

Each model's business rules and constraints are in its `rules.md`, written from `rules.json`; the domain model's Business Rules section points to it. A rule governs its model and every model below it.

## How It Changes

Only `edps-orgmodel-update` writes these models, after the owner accepts a change; `edps-rules-extract` proposes rules, and `edps-rules-extract`'s `check_rules.py` and `edps-model-validatealignment` check them.
