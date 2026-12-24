# CHG-002 — edps- Prefix for the Owner's Skills

**Date**: 2026-12-24
**Source**: Owner request: "add prefix edps- to all skills built by myself"
**Status**: Applied

## Decisions (owner, 2026-12-24)

| Question | Decision |
|---|---|
| Which skills | All 39 skills without the prefix, except `skill-creator`, which comes from Anthropic under the Apache License. `edps-compliance`, `edps-skill-navigator` and `edps-workflow-orchestrator` already had it. |
| Project records | Leave the text of past project records as written; repoint their links to `.github/skills/<old name>/`. This project's working files are updated in full. |
| Branch | `process-navigator` |

## What Changed

1. **Skill folders.** Each of the 39 folders was moved with `git mv` to `edps-<name>`, so its history follows it.
2. **Full update** of every whole-word skill name in `.github/skills` (frontmatter `name`, `gate.json` `skill_name`, the orchestrator's catalogue, cross-references, script paths, tests), `OrgDocument/orgModel`, `OrgDocument/instructions.md`, the root `README.md`, and this project's working files.
3. **Links only** in past project records, this project's Source Materials, `.specstory` and `EDPS_Skills_Validation_Report.md`: `.github/skills/<old name>` became `.github/skills/edps-<old name>`. Four links in PRJ-08's sample data already pointed to a folder that never existed (`.github/skills/edps/model-validatealignment`); they now point to `edps-model-validatealignment`.

## Kept As They Were

- **Artifact file names** that share a skill's name: `model-integration.json`/`.md`, `process-merge.json`/`.md`, `org-model-map.html`, `hierarchy-validation-report.*`, `orgmodel-update-summary.md`.
- **The map data's format id**, `"format": "org-model-map"`: a data contract that stored map data relies on, not the skill's name.
- **A shell command** quoted in a `.specstory` log.

## Verification

- `edps-integration-testing`'s `run_suite.py`: 105 of 105 checks pass (structure, catalogue, gates, every test suite, fixtures).
- No `edps-edps-`, and every `.github/skills/...` link in the repository resolves.
- orgModel 01, 02 and 03: metadata `UNCHANGED`; HC, HE and HT results as before (process 01's 8 known HE-3 warnings); the map page rebuilt.
