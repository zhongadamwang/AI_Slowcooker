# Open Question Answers

**Project**: PRJ-16 Extract rules
**From**: Project owner, in conversation ("Follow your recommendations to kick off the project")
**Date**: 2026-12-30
**Status**: Original source; kept unchanged.

| ID | Question | Owner's answer |
|---|---|---|
| OQ-1 | Where should rules live? | **rules.md/.json**: a separate readable page plus data for the checks, in each model folder, like the API model |
| OQ-2 | What counts? | **Organization rules**: rules and constraints on the organization's processes and data, including regulatory ones; project-only constraints (budget, deadline, mandated technology) stay in the project's goals |
| OQ-3 | How detailed is a source reference? | **Full trace**: project, document path, requirement ID, plus an optional quote |
| OQ-4 | How far do trace-only references go? | **Define and check**: define and check that references are trace-only, plus the context rule; do not rewrite the existing Source Requirements lines in this project |
| OQ-5 | Migrate the existing sections? | **Migrate all** in this project, as real proof |
| OQ-6 | Which models cite rules? | **Use-case scripts and API errors**, checked; lifecycle transitions optionally |
| OQ-7 | Skill shape? | **New extraction skill**, with `edps-orgmodel-update` applying the accepted rules |
