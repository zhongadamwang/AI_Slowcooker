# Requirements Analysis Report

**Project**: PRJ-10
**Source**: [well-developed-orgmodel.md](../Source%20Materials/well-developed-orgmodel.md) (accepted by the owner 2026-12-13); context from [orgmodel-gaps.md](../Source%20Materials/orgmodel-gaps.md)
**Generated**: 2026-12-13T16:00:00Z
**Total Requirements**: 46

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | 1. What the orgModel Is For | The orgModel shall describe how the organization actually works: how people and AI agent skills take a project from a request to a released result, and how the skills themselves are built and improved. | functional | high |
| R-002 | 1. What the orgModel Is For | A newcomer shall be able to understand the organization from the orgModel. | nonfunctional | medium |
| R-003 | 1. What the orgModel Is For | The skills shall be able to read the orgModel with no placeholder content left in it. | nonfunctional | high |
| R-004 | 1. What the orgModel Is For | The skills shall be able to read the orgModel with no broken structure. | nonfunctional | high |
| R-005 | 1. What the orgModel Is For | The org model map shall show the orgModel in a useful way. | nonfunctional | medium |
| R-006 | 2. Which Processes Should Exist | The existing model folder numbers 01, 02 and 03 shall be kept, because projects and links point at them. | constraint | high |
| R-007 | 2. Which Processes Should Exist | Model 01 shall be the EDPS Skill Development Process: how the organization builds, tests and releases its AI agent skills through iteration projects. | functional | high |
| R-008 | Decisions, D-1 | The people-training content (learning paths, mentoring, assessments, Team Member, Mentor, HR / Learning Dept) shall be removed from model 01. | functional | high |
| R-009 | Decisions, D-1 | A people-training model (a new top-level model 04) is created only if the organization later finds it really trains people this way; it is not part of this work unless that is established. | out-of-scope | medium |
| R-010 | Decisions, D-2 | UI prototype skill development shall be modeled as part of model 01's Design and Visualization child instead of as its own process. | functional | high |
| R-011 | Decisions, D-2 | Model 02 shall be left as a short pointer to the Design and Visualization child of model 01 for its process, collaboration and test cases, until the links to model 02 are updated; its domain-model.md and vocabulary.md stay as the home of the UI model classes (DD-001). | functional | high |
| R-012 | Decisions, D-3 | Model 03 shall be renamed from "Network Diagram Graph Process" to "Org Model Maintenance and Viewing". | functional | high |
| R-013 | Decisions, D-3 | Model 03 shall model the update-then-map cycle: how the orgModel is updated after a project, how its hierarchy metadata is refreshed, and how it is viewed in the org model map. | functional | high |
| R-014 | D-4 Applied | Model 01 shall have eight child models: Project Initialization and Tracking; Requirements Processing; Domain Analysis; Planning; Design and Visualization; Process, Change and Model Integration; Compliance and Validation; Orchestration and Meta. | functional | high |
| R-015 | 3. How Deep Each Process Should Go | Each child of model 01 shall be a control participant in model 01's top collaboration diagram and shall be decomposed with hierarchy-management. | functional | high |
| R-016 | 3. How Deep Each Process Should Go | A child model shall get its own children only when its diagram has more than about 7 control steps, or when one of its steps is itself a multi-skill workflow. | functional | medium |
| R-017 | 3. How Deep Each Process Should Go | The model hierarchy shall aim at 2 to 3 levels below the root, not a fixed depth. | nonfunctional | medium |
| R-018 | D-4 Applied | The Design and Visualization child of model 01 is expected to need its own children, for example modeling, use-case and UI models, and UI prototyping. | assumption | medium |
| R-019 | 3. How Deep Each Process Should Go | Every decomposed model shall have its boundary_type confirmed as software or non-software, not left as unknown. | functional | high |
| R-020 | 3. How Deep Each Process Should Go | Models 02 and 03 shall have one level, with children only if the depth rule for child models calls for them. | functional | high |
| R-021 | 4. What Every Model Folder Must Contain | Every model folder's main.md shall have its purpose, scope, stakeholders and requirement sources filled in, with no "To be defined" left. | functional | high |
| R-022 | 4. What Every Model Folder Must Contain | Every model folder's main.md shall link to its sub-models. | functional | high |
| R-023 | 4. What Every Model Folder Must Contain | Every model folder's process.md shall have an activity diagram of the real process steps. | functional | high |
| R-024 | 4. What Every Model Folder Must Contain | Every model folder's process.md shall give a short description of each process step. | functional | high |
| R-025 | 4. What Every Model Folder Must Contain | Every model folder's collaboration.md shall have one main diagram. | functional | high |
| R-026 | 4. What Every Model Folder Must Contain | Every participant in a collaboration diagram shall be typed actor, boundary, control or entity. | functional | high |
| R-027 | 4. What Every Model Folder Must Contain | Each control participant shall be either decomposed, with its %% Decomposition: comment, or marked as intentionally not decomposed. | functional | high |
| R-028 | 4. What Every Model Folder Must Contain | Extra scenario diagrams in a collaboration.md shall use only participants from that file's main diagram. | constraint | high |
| R-029 | 4. What Every Model Folder Must Contain | Every model folder's domain-model.md shall have a class for every entity participant, named the same way as the participant (PRJ-08 DD-003). | functional | high |
| R-030 | 4. What Every Model Folder Must Contain | Every domain-model class shall have its properties and relationships. | functional | high |
| R-031 | 4. What Every Model Folder Must Contain | Every class diagram shall include classDef styling. | constraint | high |
| R-032 | 4. What Every Model Folder Must Contain | Every model folder's vocabulary.md shall define every participant label and class name used in that folder. | functional | high |
| R-033 | 4. What Every Model Folder Must Contain | Every model folder shall have at least one test case for each process step, traced to the step, listed in test-case-list.md with its file in test-cases/. | functional | high |
| R-034 | 4. What Every Model Folder Must Contain | Every model folder's hierarchy-metadata.json shall be refreshed after edits and show no invalid status. | functional | high |
| R-035 | 5. How We Know It Is Done | hierarchy-validation shall report no errors on the whole orgModel tree. | nonfunctional | high |
| R-036 | 5. How We Know It Is Done | edps-compliance shall pass on the orgModel. | nonfunctional | high |
| R-037 | 5. How We Know It Is Done | build_metadata.py --index shall report no invalid or old-naming models. | nonfunctional | high |
| R-038 | 5. How We Know It Is Done | The org model map shall build from the orgModel with no "no class" warnings. | nonfunctional | high |
| R-039 | 5. How We Know It Is Done | The org model map's model tree shall show at least 3 levels. | nonfunctional | high |
| R-040 | 5. How We Know It Is Done | Entities in the org model map shall be joined by relationships across models. | nonfunctional | medium |
| R-041 | 5. How We Know It Is Done | The owner shall walk through the org model map and agree that it describes the organization. | nonfunctional | high |
| R-042 | 6. Out of Scope | Changing skills is out of scope; a skill that gets in the way of good modeling is recorded with change-management and decided then. | out-of-scope | high |
| R-043 | 6. Out of Scope | PRJ-08's code is out of scope. | out-of-scope | high |
| R-044 | 6. Out of Scope | Models of other organizations are out of scope. | out-of-scope | high |
| R-045 | 6. Out of Scope | The test models in PRJ-08's sample data are out of scope. | out-of-scope | high |
| R-046 | Decisions, D-5 | Model participants shall be roles, skills, and external systems modeled as boundaries; no named people. | constraint | high |

## Decisions Already Made

R-011 was clarified on 2026-12-13 by [DD-001](design-decisions.md): model 02 keeps its domain model and vocabulary.

The owner accepted D-1 to D-5 on 2026-12-13; see the source's Decisions table. They appear above as R-008 to R-014 and R-046.

## Open Questions

- R-002, R-005: no measure is stated for "a newcomer can understand" or "shown in a useful way". The owner walkthrough (R-041) is the only check given.
- R-016: "about 7 control steps" is approximate; is 7 a firm limit?
- R-040: how many cross-model relationships are enough is not stated.
- R-009: who decides whether the organization trains people this way, and when?

## Glossary Suspects

- EDPS
- orgModel
- org model map
- AI agent skill
- skill catalogue
- iteration project
- control participant
- boundary participant
- boundary_type
- hierarchy-management
- hierarchy-validation
- edps-compliance
- hierarchy-metadata.json
- build_metadata.py
- classDef
- Mermaid
- DD-003 (PRJ-08)
