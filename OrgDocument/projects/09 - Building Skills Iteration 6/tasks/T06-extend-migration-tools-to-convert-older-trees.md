# T06 - Extend migration-tools to Convert Older Trees

**Task ID**: T06
**Phase**: Phase 3 - Conversion
**Priority**: P0
**Estimated Effort**: 3.83 person-days (PERT 2/3/6, confidence 71%)
**Status**: Completed
**Assigned**: Unassigned
**Category**: development
**Created**: 2026-12-11
**Last Updated**: 2026-12-11  
**Started**: 2026-12-11  
**Completed**: 2026-12-11

## Description

Add a conversion mode to migration-tools that takes a document tree made with earlier skill versions and renames process and sub-model folders to index-only names, updates folder fields in the metadata, rewrites relative links that point into renamed folders, adds the number and name to each main.md, and writes the number-to-name index. Keep the preview mode that changes nothing, and report every rename and link change.

## Detailed Requirements

- **Requirements**: R-008, R-014, R-003, R-012 (see [requirements.md](../artifacts/Analysis/requirements.md))
- **Success criteria**: SC-004, SC-002 (see [goals.md](../artifacts/Analysis/goals.md))

## Acceptance Criteria

- [x] Preview lists every rename and link change and changes no file — *Done when: Unit test comparing the tree before and after preview*
- [x] Apply converts an old-named fixture with at least two sub-model levels into the same tree T03 builds for new projects — *Done when: Unit test*
- [x] No information is lost: every model name and every link target before conversion can be found after it — *Done when: Unit test that checks names and resolves every link*
- [x] Running apply twice changes nothing the second time — *Done when: Unit test*

## Deliverables

- Conversion mode in migration-tools, with tests and documentation

## Dependencies

- T03 - Update hierarchy-management for Index-Only Folders

## Risks

- Links written in unusual forms are not rewritten — *Mitigation: Resolve every link in the converted tree as part of the apply check and report unresolved ones*

## Outcome

`migration-tools` has a second operation: **Convert Model Folder Naming**, run by `scripts/convert_naming.py`. The rules are in `references/folder-naming-conversion.md`.

- **Preview (the default)** lists every change and writes nothing:
  - folder renames;
  - links, Mermaid `click` paths and link text;
  - JSON paths, `**Hierarchy Path**` lines, `folder-creation.log` entries, headings and `%% Decomposition:` comments.
- **What stops the run:** a clash between siblings, or a sub-model that cannot be linked to its participant. Nothing is written in either case.
- **`--apply`** writes the edited files and renames folders deepest first. It then rebuilds `hierarchy-metadata.json` and the process and orgModel indexes with `build_metadata.py`, and checks the result:
  - every link that resolved before still resolves;
  - every model name is unchanged;
  - the builder links every sub-model;
  - a second run changes nothing.
- **Outside the tree** (`--fix-links-in`), only link targets change, so records of finished work keep their wording (DD-007).

**Tests (9):**
- The old-named fixture has three levels. Converting it gives back, file for file, the tree hierarchy-management builds for a new project; 15 files are compared, with timestamps ignored.
- A preview changes no file.
- Names, links (including `%20` and `<...>` links from a project), `linked_orgmodel` and metadata folders survive the conversion.
- A second apply changes nothing.
- The other tests cover a single process folder, a clash, a sub-model that cannot be linked, and a model with neither a heading nor a label.

**Dry run on a copy of OrgDocument** (reports in `artifacts/Testing/T06-dry-run-*.md`):
- **orgModel:** 3 renames, 18 JSON paths and 20 links in other projects. All checks pass, and the longest path goes from 189 to 148 characters.
- **PRJ-08 sample:** 2 renames and 21 other changes. All checks pass, and the longest path goes from 284 to 231 characters, so HN-5 now passes.
- **Org Model Map:** its ids are identical before and after (4 models, 8 boundaries, 12 entities, 9 relationships).

All skill tests pass, the suite passes 101/101, and 43/43 gates lint clean. The skills README catalogue row has been updated.
