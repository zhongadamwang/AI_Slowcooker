# Requirements Analysis Report

**Project**: PRJ-09
**Source**: Source Materials/model-folder-naming-issue.md; Analysis/design-decisions.md (DD-001 to DD-003)
**Generated**: 2026-12-11T00:00:00Z
**Total Requirements**: 18

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Path length | Paths in the organisation's document tree shall stay within the Windows path length limit as model hierarchies get deeper. | nonfunctional, constraint | high |
| R-002 | Folder naming | A model folder shall be named by its hierarchy index number only, without the model name. | functional | high |
| R-003 | Folder naming | The folder naming change shall cause no loss of information. | nonfunctional | high |
| R-004 | Folder naming | All information carried by a model folder's name (such as the model name) is already held in the model's metadata files. | assumption | medium |
| R-005 | OrgDocument update | The whole OrgDocument folder shall be reviewed for the effects of the naming change. | functional | high |
| R-006 | OrgDocument update | The OrgDocument folder shall be updated to adopt the new model folder naming. | functional | high |
| R-007 | Skills update | All skills that create, read or refer to model folders shall be updated for the new naming. | functional | high |
| R-008 | Converting older trees | A skill shall convert other document trees created with earlier skill versions to the new naming. | functional | high |
| R-009 | Readability | People reading the document tree shall still be able to tell which model a folder holds after the model name is removed from the folder name. | nonfunctional | low |
| R-010 | Folder naming | Sub-model folders shall be named with the 2-digit index only (01, 02, …), replacing the [NN]-[Name]Boundary pattern. | functional, constraint | high |
| R-011 | Folder naming | Tools shall recognise a sub-model folder as a folder whose name is exactly two digits. | functional | high |
| R-012 | Folder naming | A model's name shall be kept in its main.md and in hierarchy-metadata.json. | functional | high |
| R-013 | Folder naming | Top-level process folders in OrgDocument/orgModel shall be named with the 2-digit index only, replacing the [NN] - [Process Name] pattern. | functional, constraint | high |
| R-014 | Converting older trees | Converting document trees made with earlier skill versions shall be done by extending the existing migration-tools skill, not by a new skill. | constraint | high |
| R-015 | Readability | Every model folder's main.md shall start with the model's number and name, and a generated index shall list number → name for the whole tree. | functional | high |
| R-016 | Path length | At least 10 sub-model levels below a process folder shall fit within the 260-character Windows path limit when the repository is cloned to a folder path of up to 100 characters. | nonfunctional, constraint | high |
| R-017 | Scope | Project folders (OrgDocument/projects/NN - Name) shall keep their names; only model folders are renamed. | out-of-scope | high |
| R-018 | Path length | The skills shall not limit the depth of a model hierarchy; only each file's actual path length is checked against the Windows limit. | constraint, nonfunctional | high |

## Sources

- R-001 to R-009: [model-folder-naming-issue.md](../Source%20Materials/model-folder-naming-issue.md) (the owner's description; sentence numbers in its one paragraph)
- R-010 to R-018: [design-decisions.md](design-decisions.md) (decisions taken with the owner on 2026-12-11; R-015 to R-017 added from DD-004 to DD-006, R-018 from DD-010)

## Open Questions

- R-004 is an assumption to verify: whether any ID, link or tool output is derived from a folder name (for example `hierarchy-index.json`, the `org-model-map` model ids, and links from project documents into `orgModel`).
- Settled 2026-12-11: R-009 by DD-004 (R-015), R-001's target by DD-005 (R-016), project-folder scope by DD-006 (R-017).

## Glossary Suspects

- OrgDocument
- orgModel
- hierarchy-metadata.json
- hierarchy index
- Windows path length limit (MAX_PATH, 260 characters)
- migration-tools
- main.md
- boundary / sub-model folder
