<!-- Identifier: tc-maint-003 -->
<!-- Last Updated: 2026-12-13 -->

# tc-maint-003: The map builds from the refreshed metadata with every entity matched to a class

| Field | Value |
|---|---|
| Category | Functional |
| Process step | [3. Build the map](../process.md) |
| Skill | edps-org-model-map |
| Status | Planned |
| Origin | Written by PRJ-10 T08 |

## Before you start
A refreshed model tree.

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Run `build_navigation.py --refresh` (edps-model-navigation). | Each level's map and navigator are written into `Model navigation`; the build lists the files it wrote and prints no 'no domain-model class' warning. |
