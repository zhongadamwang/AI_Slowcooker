<!-- Identifier: tc-map-001 -->
<!-- Last Updated: 2026-12-13 -->

# tc-map-001: The org model map shows every model, and every entity with its class

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [6. Build the org model map](../process.md) |
| Skill | edps-org-model-map |
| Status | Planned |
| Origin | Written by PRJ-10 T06 |

## Before you start
A model tree whose metadata has been refreshed with `build_metadata.py --index`.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `python3 .github/skills/edps-org-model-map/scripts/build_map_page.py --refresh --out org-model-map.html`. | The page opens from the file system; the build reports every model and level, and no 'no domain-model class' warnings. |
