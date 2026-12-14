# What a Well-Developed orgModel Means

**Status**: Accepted by the owner 2026-12-13 ("Accept all recommendations"). This is the source for PRJ-10's requirements.  
**Drafted**: 2026-12-13, at the owner's request  
**Based on**: [orgmodel-gaps.md](orgmodel-gaps.md), the skill catalogue in `.github/skills/README.md`, and the rules in `hierarchy-management`, `hierarchy-validation`, `orgmodel-update` and `org-model-map`

Items marked **Proposed** were the drafter's suggestions. The owner accepted all of them, and the recommendation for each decision D-1 to D-5, on 2026-12-13. The decisions as accepted are at the end.

## 1. What the orgModel Is For

**Proposed**: the orgModel describes how this organization actually works. That is, how people and AI agent skills take a project from a request to a released result, and how the skills themselves are built and improved.

A well-developed model has three properties:
- a newcomer can understand the organization from it;
- the skills can read it, with no placeholders or broken structure;
- the org model map shows it in a useful way.

## 2. Which Processes Should Exist

### A finding to settle first

Model 01, "Skill Development Process", mixes two different subjects:
- **People's skills**: Team Member, Mentor, HR / Learning Dept, learning paths, assessments and mentoring. This is roughly process steps 1 to 8, the first three collaboration diagrams, and the Assessment, Learning Path, Mentoring and Knowledge Transfer test cases.
- **AI agent skills (EDPS)**: Skill Navigator, Requirements Ingest, GitHub integration, hierarchy decomposition and compliance. This is steps 9 to 17 and the remaining diagrams and test cases.

Every project in the registry is about the second subject.

### Proposed process set

Keep the existing folder numbers, because projects and links point at them.

| Model | Proposed subject | Change |
|---|---|---|
| 01 | **EDPS Skill Development Process**: how the organization builds, tests and releases its AI agent skills through iteration projects | Remove the people-training content (see D-1). Decompose into child models (section 3). |
| 02 | **UI Prototype Skill Development**: how UI prototypes are produced from requirements and process models | Either model it fully as a top-level process, or fold it into 01 as part of the Design & Visualization child (see D-2). |
| 03 | **Org Model Maintenance and Viewing**: how the orgModel is updated after a project, refreshed (hierarchy metadata) and viewed (org model map) | Rename it from "Network Diagram Graph Process" and model it fully (see D-3). |

## 3. How Deep Each Process Should Go

**Proposed**:
- **Model 01** gets one child model for each stage of the skill catalogue that the organization actually uses: Project Initialization, Requirements Processing, Domain Analysis, Planning, Design & Visualization, Process & Change Management, Model Integration, Compliance & Validation, External Integration, and Orchestration & Meta. Each becomes a `control` participant in 01's top collaboration diagram and is decomposed with `hierarchy-management`.
- **Go deeper only where it pays.** A child gets its own children only when its diagram has more than about 7 control steps, or when a step is itself a multi-skill workflow (for example, planning: derive, estimate, schedule, track). The aim is 2 to 3 levels, not a fixed depth.
- **Every decomposed model has its `boundary_type` confirmed** (`software`, `non-software` or `unknown` resolved), because the use-case and UI skills refuse to run on `unknown`.
- **Models 02 and 03:** one level, plus children only if the same rule calls for them.

## 4. What Every Model Folder Must Contain

**Proposed definition of done** for each model folder, at every level:

| File | Must have |
|---|---|
| `main.md` | Purpose, scope, stakeholders and requirement sources filled in, with no "To be defined" left; links to its sub-models |
| `process.md` | An activity diagram of the real steps, and a short description of each step |
| `collaboration.md` | One main diagram. Every participant is typed actor, boundary, control or entity. Each control participant is either decomposed (with its `%% Decomposition:` comment) or marked as intentionally not decomposed. Extra scenario diagrams may use only participants from the main diagram. |
| `domain-model.md` | A class for every `entity` participant, named the same way (DD-003 of PRJ-08), with properties and relationships, and with `classDef` styling |
| `vocabulary.md` | Every participant label and class name defined |
| `test-case-list.md` and `test-cases/` | At least one test case for each process step, traced to the step |
| `hierarchy-metadata.json` | Refreshed after edits, with no invalid status |

## 5. How We Know It Is Done

**Proposed checks**:
- `hierarchy-validation` reports no errors on the whole tree.
- `edps-compliance` passes.
- `build_metadata.py --index` reports no invalid or old-naming models.
- The org model map builds with **no "no class" warnings**, at least 3 levels show in its model tree, and entities are joined by relationships across models.
- The owner walks through the map and agrees it describes the organization.

## 6. Out of Scope

**Proposed**:
- Changing skills. If a skill gets in the way of good modeling, record it with change-management and decide then.
- PRJ-08's code.
- Models of other organizations, and the test models in PRJ-08's sample data.

## Decisions for the Owner

| ID | Question | Accepted decision (2026-12-13) |
|---|---|---|
| D-1 | What happens to the people-training content in model 01 (learning paths, mentoring, HR)? | Remove it from model 01. If the organization later finds it really trains people this way, it gets its own new top-level model 04. |
| D-2 | Does UI prototype skill development stay as model 02, or become part of 01's Design & Visualization child? | Fold it into 01, which matches the skill catalogue. Leave 02 as a short pointer until links are updated. |
| D-3 | Should model 03 describe org model maintenance and viewing? | Yes. Rename it and model the update-then-map cycle. |
| D-4 | Are the ten catalogue stages the right children for 01? | Yes, but merge any stage that has only one or two skills into the stage it works most closely with. See the child list below. |
| D-5 | Who is in the models: only roles (Developer, Project Owner) and skills, or named tools too (GitHub, Copilot)? | Roles, skills and external systems as boundaries. No named people. |

### D-4 Applied: the Children of Model 01

Skill counts per catalogue stage come from `.github/skills/README.md` on 2026-12-13. Two stages have two skills each and are merged: Model Integration joins Process & Change Management, because both feed `orgmodel-update`; External Integration joins Project Initialization, because GitHub issues carry the project's task tracking.

| Child | Stages | Skills |
|---|---|---|
| Project Initialization and Tracking | Project Initialization, External Integration | 5 |
| Requirements Processing | Requirements Processing | 6 |
| Domain Analysis | Domain Analysis | 3 |
| Planning | Planning | 3 |
| Design and Visualization | Design & Visualization, including UI prototyping from model 02 (D-2) | 15 |
| Process, Change and Model Integration | Process & Change Management, Model Integration | 6 |
| Compliance and Validation | Compliance & Validation | 3 |
| Orchestration and Meta | Orchestration & Meta | 3 |

By the depth rule in section 3, Design and Visualization (15 skills) is the one child expected to need its own children, for example modeling, use-case and UI models, and UI prototyping.
