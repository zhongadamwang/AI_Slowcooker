# Task Breakdown Structure

## Project Overview
- **Project**: 09 - Building Skills Iteration 6 (PRJ-09)
- **Total Tasks**: 9 in 4 phases
- **Sources**: requirements.json (R-001 to R-017), goals.json (SC-001 to SC-007), design-decisions.md (DD-001 to DD-006)
- **Scope**: model folders only; project folders keep their names (R-017, DD-006)

## Phase Breakdown

### Phase 1 - Inventory & Convention
Find every place that depends on model folder names and fix the new convention in detail.

| Task | Title | Category | Priority | Requirements | Depends On |
|---|---|---|---|---|---|
| T01 | Inventory Naming Dependencies | research | P0 | R-004, R-005, R-003, R-007 | None |
| T02 | Specify the Index-Only Naming Convention | design | P0 | R-002, R-010, R-011, R-012, R-013, R-015, R-016, R-003 | T01 |

### Phase 2 - Skills
Update the skills that create, read or refer to model folders, and add the path-length check.

| Task | Title | Category | Priority | Requirements | Depends On |
|---|---|---|---|---|---|
| T03 | Update hierarchy-management for Index-Only Folders | development | P0 | R-007, R-011, R-012, R-015, R-010, R-018 | T02 |
| T04 | Update Other Skills for the New Naming | development | P0 | R-007, R-011 | T03 |
| T05 | Add the Path-Length Check | development | P1 | R-001, R-016, R-018 | T02 |

### Phase 3 - Conversion
Extend migration-tools to convert older trees, then convert OrgDocument with it.

| Task | Title | Category | Priority | Requirements | Depends On |
|---|---|---|---|---|---|
| T06 | Extend migration-tools to Convert Older Trees | development | P0 | R-008, R-014, R-003, R-012 | T03 |
| T07 | Convert OrgDocument to the New Naming | integration | P0 | R-006, R-002, R-013, R-003, R-017 | T04, T06 |

### Phase 4 - Validation & Release
Check the whole result end to end and document it for people converting their own trees.

| Task | Title | Category | Priority | Requirements | Depends On |
|---|---|---|---|---|---|
| T08 | End-to-End Validation | testing | P0 | R-001, R-003, R-006, R-007, R-009, R-015, R-016 | T05, T07 |
| T09 | Write the Conversion Guide and Release Notes | documentation | P1 | R-008, R-014 | T06, T08 |

## Dependency Analysis

- **Provisional critical path**: T01 → T02 → T03 → T04 → T07 → T08 → T09
- **Parallel work**: T05 (path check) can run after T02 alongside T03; T06 (converter) can run after T03 alongside T04
- **Why this order**: the inventory (T01) and convention (T02) decide what every later task changes; hierarchy-management (T03) is the skill the others and the converter build on; OrgDocument is converted (T07) only once both the skills and the converter are ready, so the repository is never half-converted

## Coverage

All 17 in-scope requirements are covered. R-017 (out of scope: project folders) is checked by T07.

## Risk Assessment

- **T01**: A dependency is missed and breaks after the rename — *Mitigation: Search by several patterns (NN - Name, NN-NameBoundary, folder fields, link targets) and re-run the search after T07*
- **T02**: A schema change ripples into PRJ-08's org-model-map — *Mitigation: Check org-model-map ids against the convention in T01 and T02; keep ids from metadata, not folder names*
- **T03**: Old-named trees stop building before they are converted — *Mitigation: Have build_metadata.py report an old-named folder with a pointer to migration-tools instead of silently skipping it*
- **T04**: org-model-map ids change and break PRJ-08's pages — *Mitigation: Rebuild PRJ-08's pages and run its tests as part of this task*
- **T05**: Long file names (not folders) push a path over the limit — *Mitigation: Measure against the longest file name the skills write, not just folder depth*
- **T06**: Links written in unusual forms are not rewritten — *Mitigation: Resolve every link in the converted tree as part of the apply check and report unresolved ones*
- **T07**: Other branches (PRJ-08) still use the old folder names and conflict on merge — *Mitigation: Convert on this branch, which already holds PRJ-08's work, and resume PRJ-08 from it*
- **T08**: A failure late in the project forces rework in several skills — *Mitigation: Run the suite at the end of T03, T04 and T06, not only here*
- **T09**: Users convert without preview and lose links — *Mitigation: Guide makes preview the first step and explains the report*
