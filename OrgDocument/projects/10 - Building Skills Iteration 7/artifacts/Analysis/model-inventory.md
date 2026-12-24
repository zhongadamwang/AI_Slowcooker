# Model Inventory — PRJ-10 T01

**Task**: [T01 - Inventory the Current Models](../../tasks/T01-inventory-the-current-models.md)  
**Date**: 2026-12-13  
**Scope**: `OrgDocument/orgModel/01`, `02` and `03`, as of commit `45ea0cc`  
**Requirements**: R-001, R-006, R-008, R-014, R-029, R-046

This inventory says where every part of today's models goes in the accepted structure ([well-developed-orgmodel.md](../Source%20Materials/well-developed-orgmodel.md)). T02 designs the target from it. T03 to T08 then carry each item over.

## Destination Codes

| Code | Destination |
|---|---|
| **TOP** | Model 01's top level (EDPS Skill Development Process) |
| **C1** | Child: Project Initialization and Tracking (including GitHub issues) |
| **C2** | Child: Requirements Processing |
| **C3** | Child: Domain Analysis |
| **C4** | Child: Planning |
| **C5** | Child: Design and Visualization (including UI prototyping from model 02) |
| **C6** | Child: Process, Change and Model Integration |
| **C7** | Child: Compliance and Validation |
| **C8** | Child: Orchestration and Meta |
| **M03** | Model 03, Org Model Maintenance and Viewing |
| **X** | Remove: people-training content (D-1, R-008) |

The child codes give a working order only. T02 fixes the child order and therefore the folder numbers.

## Summary

| What | Total | X (remove) | Carried to |
|---|---|---|---|
| Process steps (01 `process.md`) | 17 | 8 | C1 2, C2 2, C5 2, C6 1, C7 1, C8 1 |
| Diagrams (01 `collaboration.md`) | 10 | 2 | TOP 1, C1 1, C2 1, C5 2, C6 1, C7 1, C8 1 |
| Participants (unique labels, 01) | 38 | 7 | the rest (see below) |
| Classes (01 `domain-model.md`) | 35 | 10 | the rest (see below) |
| Business rules (01) | 30 | 7 | the rest follow their classes |
| Vocabulary terms (01, including abbreviations) | 62 | 20 | the rest (see below) |
| Test cases (01 `test-case-list.md`) | 74 | 17 | C1 6, C2 4, C5 34, C6 3, C7 10 |
| Classes (02 `domain-model.md`) | 14 | 0 | C5 (see finding F-1) |
| Vocabulary terms (02) | 26 | 0 | C5 |
| Content in model 03 | 0 | 0 | Every file is a placeholder |

Some stages have no content today and must be modeled from the skills themselves. They are listed under [Gaps](#gaps-stages-with-no-content-today).

## 1. Model 01 Process Steps

Source: `01/process.md`, steps 1 to 17 and the flowchart.

| # | Step | Destination | Note |
|---|---|---|---|
| 1 | Skills Gap Analysis | X | People competency |
| 2 | Define Learning Objectives | X | |
| 3 | Create Learning Path | X | |
| 4 | Assign Learning Resources | X | Mentors, budget |
| 5 | Execute Learning Activities | X | |
| 6 | Apply Skills in Practice | X | |
| 7 | Assess Skill Acquisition | X | |
| 8 | Continuous Improvement | X | People learning. The skill-evolution loop it hints at is covered by the TOP pipeline (diagram 3). |
| 9 | Change Management Integration | C6 | Rewrite: today it is framed around learning paths |
| 10 | Skill Navigator Orchestration | C8 | "Personalized learning path suggestions" is dropped |
| 11 | Incremental Requirements Processing | C2 | |
| 12 | GitHub Integration Workflow | C1 | |
| 13 | Requirements Merging | C2 | |
| 14 | Hierarchical Diagram Generation | C5 | diagram-generatecollaboration |
| 15 | Hierarchical Process Decomposition | C5 | hierarchy-management and documentation-automation (Design & Visualization in the catalogue) |
| 16 | EDPS Compliance Validation | C7 | |
| 17 | Project Documentation Management | C1 | Its planning-tracking part links to C4 |

The flowchart nodes follow their steps. A to M and N to R are learning-path nodes (X). The Navigator, GitHub, diagram and compliance branches go with steps 10, 12, 14 and 16.

## 2. Model 01 Collaboration Diagrams

Source: `01/collaboration.md`.

| # | Diagram | Destination | Note |
|---|---|---|---|
| 1 | Core Skill Development Flow | X | Team Member, Team Lead, Skill Manager, Mentor, HR |
| 2 | AI Skills Assessment Workflow | X | Competency self-assessment of developers: people skills, despite the name |
| 3 | AI Skills Development Pipeline (flowchart) | **TOP** | The real skill lifecycle: need, specification, implementation, documentation, testing, release, monitoring, evolution. Basis for model 01's top `process.md`. "Deploy to VS Code" is out of date (F-4). |
| 4 | EDPS Skill Navigator Orchestration | C8 | Navigator boundary, AI Agent Skills control, Skill Registry and Project Context entities |
| 5 | Change Management Integration (flowchart) | C6 | Basis for C6's `process.md` |
| 6 | Incremental Requirements Integration | C2 | Its Change Management boundary is C6's entry point; link the two |
| 7 | GitHub Integration Workflow | C1 | GitHub is already a boundary box. "GitHub Copilot" actor: see F-4. |
| 8 | Hierarchical Diagram Generation with Boundary Support | C5 | |
| 9 | Hierarchical Process Decomposition Workflow | C5 | Mentions schema v1.1 (now 1.3) |
| 10 | EDPS Compliance and Hierarchy Validation Workflow | C7 | |

The "Key Interactions" prose (lines 445 to 570) follows the same split. Its first eight subsections (Team Member through Team) are X. The rest go with diagrams 3 to 10.

## 3. Model 01 Participants

| Participant (id: label) | Type | Destination |
|---|---|---|
| TM: Team Member | actor | X |
| TL: Team Lead | actor | X |
| SM: Skill Manager | control | X |
| M: Mentor | control | X |
| HR: HR / Learning Dept | entity | X |
| SF: Skill Framework | control | X |
| Report: Assessment Report | entity | X |
| PO: Project Owner | actor | TOP (approves releases and changes); also C6 |
| Dev / User: Developer | actor | TOP and every child (one label, "Developer") |
| Stakeholder: Requirement Source | actor | C2 |
| Copilot: GitHub Copilot | actor | Recast as a role (F-4) |
| Navigator: Skill Navigator | boundary | C8 |
| Skills: AI Agent Skills | control | C8. At TOP, the eight stage controls replace it. |
| Registry: Skill Registry | entity | C8 |
| Context: Project Context | entity | C8 |
| CM: Change Management | boundary | C6 (entry for C2's incremental flow) |
| RI: Requirements Ingest | control | C2 |
| Analysis: Analysis Artifacts | entity | C2 |
| OrgModel: Org Model | entity | C6 and M03 |
| CreateSkill: github-issue-create-update | boundary | C1 |
| SyncSkill: github-issue-sync-status | control | C1 |
| TaskFiles: Local Task Files | entity | C1 |
| API: GitHub REST API | boundary | C1 (external system, D-5) |
| Issues: GitHub Issues | entity | C1 |
| Classifier: Participant Classifier | boundary | C5 |
| BoxGen: Box Syntax Generator | control | C5 |
| Validator: Boundary Validator | control | C5 |
| DiagramOut: Diagram Output | entity | C5 |
| HierarchyGateway: Hierarchy Gateway | boundary | C5 |
| DecompEngine: Decomposition Engine | control | C5 |
| MetadataStore: Hierarchy Metadata | entity | C5 and M03 |
| FolderOut: Sub-Folder Output | entity | C5 |
| CompGateway: Compliance Gateway | boundary | C7 |
| CompChecker: Compliance Checker | control | C7 |
| CompReport: Compliance Report | entity | C7 |
| DelegRouter: Delegation Router | boundary | C7 |
| DiagramSkill: diagram-generatecollaboration | control | C7 (as a delegate; owned by C5) |
| HierarchyVal: hierarchy-validation | control | C7 |

The table has 38 rows, one per label. Dev and User are two ids for the same label, "Developer". The diagrams declare participants 44 times in all.

**No participant names a person** (D-5 is already met). One actor names a product: "GitHub Copilot" (F-4).

### Entities without a same-named class (R-029)

The org model map build on 2026-12-13 reports 12 entities, 3 of them with a class: Assessment Report, Org Model and Hierarchy Metadata. The other 9 have no class:

| Entity | Destination | Note |
|---|---|---|
| HR / Learning Dept | X | Removed, so its warning goes too |
| Skill Registry | C8 | Needs a class |
| Project Context | C8 | Needs a class |
| Analysis Artifacts | C2 | Needs a class |
| Local Task Files | C1 | Needs a class (today's GitHubIntegration class describes the skill, not the files) |
| GitHub Issues | C1 | Needs a class |
| Diagram Output | C5 | Needs a class |
| Sub-Folder Output | C5 | Needs a class |
| Compliance Report | C7 | Needs a class (today's EDPSComplianceChecker class describes the skill, not the report) |

Assessment Report also goes (X), so 7 entities that stay need a class, plus every entity the new diagrams add. See F-2.

## 4. Model 01 Classes

Source: `01/domain-model.md`, the class diagram (35 classes: 26 classes and 9 enumerations), with prose for 24 of them.

| Class | Stereotype | Destination |
|---|---|---|
| TeamMember, TeamLead, Mentor | actor | X |
| ProjectOwner | actor | TOP |
| Skill, SkillProfile, LearningPath, Assessment, SkillFramework | entity | X (people competency). AIAgentSkill no longer extends Skill. |
| AssessmentType, ProficiencyLevel | enum | X |
| AIAgentSkill | ai | TOP (the core class of model 01) |
| SkillCategory | enum | TOP (values become the catalogue stages) |
| AutomationLevel | enum | TOP (review in T02) |
| GitHubIntegration, ProjectManagementSkill | ai | C1 |
| SyncDirection | enum | C1 |
| RequirementsMerger | ai | C2 |
| BoundaryValidator, HierarchyManagementSkill, DocumentationAutomation, MigrationTools | ai | C5 |
| ProcessNode | entity | C5 |
| ParticipantStereotype | enum | C5 |
| HierarchyMetadata | entity | C5 and M03 |
| ChangeManagementProcess, ChangeImpactAnalyzer | entity / ai | C6 |
| RiskLevel | enum | C6 |
| OrgModel | entity | C6 and M03 |
| EDPSComplianceChecker, HierarchyValidator | ai | C7 |
| ComplianceGroup, ValidationGroup | enum | C7 |
| SkillNavigator, SkillCreator | ai / entity | C8 |

**Key relationships** (31): the 9 that involve Team Member, Team Lead, Mentor, Skill Manager, Skill Profile, Learning Path or Assessment are X. The others follow their classes. "AIAgentSkill extends Skill" is dropped.

**Business rules** (30): rules 1 to 5, 7 and 9 are X. Rule 8 ("AIAgentSkills require additional validation") goes to TOP. Rule 6 (Project Owner approval) is reworded for skill releases and goes to TOP. Rules 10 to 30 follow their classes.

## 5. Model 01 Vocabulary

Source: `01/vocabulary.md`.

| Section | Terms | Destination |
|---|---|---|
| Core Concepts | Skill, Skill Framework, Skill Profile, Learning Path, Skill Gap, Proficiency Level | X |
| Core Concepts | AI Agent Skill | TOP |
| Process Terms | Skills Assessment, Skill Validation, Knowledge Transfer, Mentoring, Learning Activity | X |
| Process Terms | Requirements Ingest, Requirements Merge, W5H Analysis | C2 |
| Process Terms | Change Management | C6 |
| Roles | Skill Manager, Subject Matter Expert, Learning Facilitator | X |
| Roles | Project Owner | TOP |
| Evolutionary Development | Evolutionary Development, Feedback Loop | TOP |
| Evolutionary Development | Adaptive Planning | C4 |
| Evolutionary Development | Continuous Integration, Refactoring | X (code practices, not modeled) |
| AI Skills and Automation | Skill Navigator, Natural Language Orchestration, Skill Registry, Workflow Template, Context Awareness, Skill Creator | C8 |
| AI Skills and Automation | GitHub Issue Sync | C1 |
| AI Skills and Automation | Participant Stereotype, Box Boundary, Boundary Validator | C5 |
| Change Management | Change Classification, Impact Assessment, Reference Management | C6 |
| Change Management | Incremental Requirement Updates | C2 |
| Project Management | Project Document Management, Project Planning Tracking, Project Status Reporting | C1 |
| Hierarchical Process Management | Hierarchy Management, Process Node, Process Decomposition, Breadcrumb Navigation, Hierarchy Index, Complexity Metrics, Decomposition Candidate, Documentation Automation, Level Content Guide, Content Guard, Migration Tools | C5 |
| Hierarchical Process Management | EDPS Compliance, Compliance Group, Hierarchy Validation | C7 |
| Hierarchical Process Management | Change Impact Analysis, Risk Level | C6 |
| Abbreviations | SME, LP, KT, CI/CD | X |

## 6. Model 01 Test Cases

Source: `01/test-case-list.md`. Model 01 has **no `test-cases/` folder**: every case is a list entry only (F-3).

| Group | Cases | Destination |
|---|---|---|
| Assessment | tc-assess-001 to 004 | X |
| Learning Path | tc-path-001 to 004 | X |
| Mentoring | tc-mentor-001 to 003 | X |
| Knowledge Transfer | tc-transfer-001 to 003 | X |
| Integration | tc-integration-001 to 003 | X (people training cycle, multi-team, external training) |
| GitHub Integration | tc-github-001 to 006 | C1 |
| Hierarchical Diagram Generation | tc-diagram-001 to 008 | C5 |
| Boundary Validation | tc-bv-001 to 014 | C5 |
| Requirements Merge | tc-merge-001 to 004 | C2 |
| Hierarchy Management | tc-hierarchy-001 to 008 | C5 |
| EDPS Compliance | tc-compliance-001 to 006 | C7 |
| Hierarchy Validation | tc-hv-001 to 004 | C7 |
| Documentation Automation | tc-docauto-001 to 004 | C5 |
| Change Impact Analysis | tc-impact-001 to 003 | C6 |

The "Role Coverage" checklist (Team Member, Team Lead, Skill Manager, Mentor, HR) is X.

## 7. Model 02

| File | Content | Destination |
|---|---|---|
| `main.md` | Placeholder overview; requirement source PRJ-06 | Pointer (T07); PRJ-06 stays its source |
| `process.md`, `collaboration.md` | Template placeholders only | Nothing to move |
| `domain-model.md` | 14 classes: Screen, ScreenInventory, LayoutSpec, InteractiveMockup, InteractionFlow, UIModel, UIModelEntry, Aggregation, DesignDocument, Changelog, FeedbackItem, DesignSpecification, ComponentInventory, GateCheck; with prose, relationships and business rules | C5. Three skills read it in place: see **F-1** |
| `vocabulary.md` | 26 terms (Screen to Partial Import / Gap Detection; abbreviations UI, SCR, UME) | C5 |
| `test-case-list.md` | Empty | Nothing to move |

## 8. Model 03

Every file is a placeholder: `main.md`, `process.md`, `collaboration.md`, `domain-model.md`, `vocabulary.md`, `test-case-list.md` and `test-cases/main.md`. There is nothing to carry over. Model 03 is modeled new in T08, reusing the OrgModel and HierarchyMetadata classes and the cycle described in PRJ-08's [org-model-map guide](../../../08%20-%20Building%20Network%20diagram%20graph/artifacts/Documentation/org-model-map-guide.md).

## Gaps: Stages With No Content Today

These stages, or their skills, appear nowhere in today's models and must be modeled from the skills' own `SKILL.md` files.

| Destination | Missing |
|---|---|
| TOP | The eight stages as control participants; how an iteration project moves through them |
| C1 | project-status-reporting (only named) |
| C2 | requirements-sanitize, goals-extract, process-w5h, process-scopemin |
| C3 | All of it: domain-extractconcepts, domain-alignentities, domain-proposenewconcepts |
| C4 | All of it: plan-derivetasks, plan-estimateeffort, plan-buildschedule |
| C5 | org-model-map, usecase-generatemodel, ui-generatemodel, model-validatealignment, and the six screen-* skills |
| C6 | process-merge, process-findtopandupdate, model-integration, orgmodel-update |
| C7 | integration-testing |
| C8 | edps-workflow-orchestrator, edps-skill-navigator as a skill (today only the Navigator system) |

## Links Into Models 02 and 03

For T07 (model 02) and T08 (model 03). "Generated" files are rewritten by the metadata refresh or the map build. "History" entries record past work and stay as they are.

| File | Points at | Kind | Action |
|---|---|---|---|
| `OrgDocument/projects/06 - Building UI Prototype skills/main.md` | `orgModel/02/main.md`, with the 02 name | Link | T07: keep the link; reword it to say UI prototyping now lives in model 01 |
| `.../06 - Building UI Prototype skills/README.md` | `orgModel/02/main.md`, with the 02 name | Link | T07: same |
| `.../06 - Building UI Prototype skills/project-metadata.json` | `linked_orgmodel: OrgDocument/orgModel/02` | Metadata | T07: keep; add a note if the schema allows |
| `.github/skills/edps-ui-generatemodel/SKILL.md` | `orgModel/02/domain-model.md` | Skill | F-1 |
| `.github/skills/edps-screen-generateinventory/SKILL.md` | `orgModel/02/` domain model | Skill | F-1 |
| `.github/skills/edps-model-validatealignment/references/cross-model-alignment-contract.md` | `orgModel/02/domain-model.md` | Skill | F-1 |
| `OrgDocument/projects/07 - Building Skills Iteration 5/artifacts/Analysis/implementation-analysis.md` | `orgModel/02/domain-model.md` | Link | Keep if F-1 keeps the file |
| `OrgDocument/projects/08 - Building Network diagram graph/main.md` | `orgModel/03/main.md`, with the old 03 name | Link | T08: update the name |
| `.../08 - Building Network diagram graph/README.md` | `orgModel/03/main.md`, with the old 03 name | Link | T08: update the name |
| `.../08 - Building Network diagram graph/project-metadata.json` | `linked_orgmodel: OrgDocument/orgModel/03` | Metadata | Keep (same folder) |
| `.../08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json` | 02 and 03 files | Generated | Rebuilt by the map build |
| `OrgDocument/orgModel/hierarchy-index.md` and `.json` | 02 and 03 names | Generated | Rebuilt by `build_metadata.py --index` |
| `OrgDocument/projects/projects.md` | 03 name in the PRJ-08 row | Registry | T08: update the name |
| PRJ-06 analysis and documentation (`ui-prototyping-conventions.md`, `domain-alignment.md`, `collaboration-diagrams.md`, example `ui-model.md`) | 02 name | History | Keep |
| PRJ-08 analysis and testing (`entity-class-mismatch.md`, `domain-alignment.*`, `validation-report.md`, task T05) | 03 name | History | Keep |
| PRJ-09 reports (`T06-dry-run-orgModel.md`, `T07-conversion-report.md`, `inventory.md`, `naming-convention.md`, `release-notes.md`, `T04-*`) | 02 and 03 paths and names | History | Keep |

## Findings for T02 and the M1 Review

| ID | Finding | Effect | Proposed resolution |
|---|---|---|---|
| **F-1** | Three skills (`ui-generatemodel`, `screen-generateinventory`, and the `model-validatealignment` alignment contract) name `orgModel/02/domain-model.md` as the definition of UIModel, UIModelEntry and Aggregation | Moving those classes out of model 02 (D-2, R-011) would break the skills' references. Changing the skills is out of scope (R-042). | **Keep `02/domain-model.md` as the home of the UI model classes.** Model 02 becomes a pointer for its process, collaboration and tests, and C5 refers to these classes instead of copying them. Otherwise, move them and raise a change request for the three skills. **Owner decision at M1.** |
| **F-2** | Today's classes mostly describe skills (HierarchyValidator, EDPSComplianceChecker, GitHubIntegration), while the entity participants are the artifacts the skills produce (Compliance Report, Local Task Files) | This is why 9 entities have no class | T02: entity participants are artifacts, each with a class of the same name; skills are controls and need no class |
| **F-3** | Model 01 has a test-case list but no `test-cases/` folder; 57 kept cases have no file | R-033 needs a file per case | T03 to T06 create `test-cases/` and files for the cases they carry |
| **F-4** | Out-of-date tool references: "Deploy to VS Code" (diagram 3), "GitHub Copilot" actor (diagram 7) | D-5 allows roles and external systems, not product names as actors | T02: replace with a role, for example "AI Assistant", and keep GitHub as an external-system boundary |
| **F-5** | Stale numbers: hierarchy-validation is called 14 rules in the vocabulary and the domain model, and 15 in the skill; diagram 9 says schema v1.1 (now 1.3) | Wrong facts in the model | Fix when the content is carried over |
| **F-6** | diagram-generatecollaboration's boundary checks appear in both C5 (generation) and C7 (delegated compliance) | Risk of duplicated steps | C5 owns the rules and their test cases (tc-bv); C7 shows only the delegation |

## How This Inventory Was Made

Every file of models 01 to 03 was read in full. The entity and class checks and the link list came from these commands, run from the repository root:

```bash
python3 .github/skills/edps-org-model-map/scripts/build_map_data.py --out /tmp/map.json
grep -rnE "orgModel/0[23]([/)#\"]|$)|\.\./0[23]/" --include='*.md' --include='*.json' --include='*.py' --include='*.js' OrgDocument .github
grep -rln "Network Diagram Graph Process\|UI Prototype Skill Development" --include='*.md' --include='*.json' OrgDocument .github
```
