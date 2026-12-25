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

## Follow-Up: Other Folders in the Skills Folder (2026-12-24)

Owner request: review the folders the rename left out; move what a skill needs, delete what none needs.

| Folder | Finding | Action |
|---|---|---|
| `examples/` | Six prompt guides (about 2,700 lines). No skill or script used them; only `INDEX.md` linked to them. | Deleted. `INDEX.md` (2.9.0) and the skills `README.md` point to `edps-skill-navigator` instead. Two past project records still link to the guides. |
| `skill-creator/` | A skill itself (Anthropic, Apache License), catalogued as S41, with its own gate; no other skill depends on it. | Kept where it is (owner decision). |

Also found: 131 untracked copies named `<file> 2.<ext>` (for example `SKILL 2.md`, `test_place_classes 2.py`), made at 13:44 by a file-sync tool, not by git. Each was identical to the file beside it, so they were deleted; their duplicated tests had raised `run_suite.py` from 105 to 121 checks. `run_suite.py`: 105 of 105 after the cleanup.
