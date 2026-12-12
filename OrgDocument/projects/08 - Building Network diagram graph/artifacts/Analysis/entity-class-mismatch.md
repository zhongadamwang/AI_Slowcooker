# Entity / Domain-Class Mismatch Report

**Project**: PRJ-08
**Task**: T05
**Date**: 2026-12-10
**Rule**: DD-003. A business entity's properties and relationship lines come from the domain-model class with the same name. When the names differ, `domain_class` on the entity node in `hierarchy-metadata.json` names the class (schema 1.3).

## Summary

| Process | Business entities | Matched by id | Linked by `domain_class` | No class |
|---|---|---|---|---|
| 01 - Skill Development Process | 12 | 0 | 2 | 10 |
| 02 - UI Prototype Skill Development Process | 0 (template diagram) | — | — | — |
| 03 - Network Diagram Graph Process | 0 (template diagram) | — | — | — |

## 01 - Skill Development Process

| Entity (id) | Label | Box boundary | Decision |
|---|---|---|---|
| MetadataStore | Hierarchy Metadata | Hierarchy Management System | **Linked** → `HierarchyMetadata` (label matches the class name) |
| Report | Assessment Report | — | **Linked** → `Assessment` (the assessment's results; the class holds type, result, notes, date) |
| HR | HR / Learning Dept | — | No class. Shown without properties |
| Registry | Skill Registry | EDPS Skill Navigator System | No class. Shown without properties |
| Context | Project Context | EDPS Skill Navigator System | No class. Shown without properties |
| Analysis | Analysis Artifacts | Change Management Pipeline | No class. Shown without properties |
| OrgModel | Org Model | Change Management Pipeline | No class. Shown without properties |
| TaskFiles | Local Task Files | Local Task Management | No class. Shown without properties |
| Issues | GitHub Issues | GitHub | No class. Shown without properties |
| DiagramOut | Diagram Output | diagram-generatecollaboration Skill | No class. Shown without properties |
| FolderOut | Sub-Folder Output | Hierarchy Management System | No class. Shown without properties |
| CompReport | Compliance Report | EDPS Compliance System | No class. Shown without properties |

Decision (project owner, 2026-12-10): link the two clear matches, and record the other ten. The map shows an unmatched entity with its label and box but no properties or relationship lines. Classes for them can be added later through `orgmodel-update`; after that, refreshing the metadata picks them up with no map change needed.

## Other decisions taken in T05

- **`Dev` label**: `Dev` was labelled "Developer Team Member" in the AI Skills Assessment diagram and "Developer" in four others. It is now "Developer" in all five (project owner, 2026-12-10). The edit is in `orgModel/01 - Skill Development Process/collaboration.md`.
- **`01 - Skill Development Process 2`**: an empty folder that exists only locally (git does not track empty folders). It is skipped and left untouched, and the index leaves out completely empty folders.
- **Processes 02 and 03**: they still have the template `collaboration.md`. Their metadata files are valid but empty, and they fill in when the diagrams are written and the refresh is run.
