# EDPS Skills Documentation

A comprehensive guide to using the Evolutionary Development Process System (EDPS) skills with GitHub Copilot.

## Quick Start 🚀

**Essential Prompt Pattern:**
```
@workspace Use the [skill-name] skill to [specific action] on [input description].

[Your content here]

Project ID: [YOUR-PROJECT-ID]
```

## Skills Overview

Skills are grouped by category below. `S`-numbers (S00–S42) are **skill IDs**, defined in the [`edps-workflow-orchestrator`](edps-workflow-orchestrator/SKILL.md) Skill Catalogue; categories are referred to by name only (the former S1–S10 category labels are retired because they collided with skill IDs).

### Project Initialization
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `project-document-management` | Initialize project folder structure | Project details | Project folder tree | → `requirements-ingest` |
| `project-planning-tracking` | Assemble the project plan from the plan-* outputs and keep task tracking current | task-breakdown, effort-estimates, project-schedule | project-plan.md, task-tracking.md | → `project-status-reporting` |
| `project-status-reporting` | Generate status dashboards and reports | Project artifacts | Status reports | → Stakeholder review |

### Requirements Processing
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `requirements-sanitize` | Filter IT/operational noise; rewrite raw docs to business intent | Raw mixed-perspective doc | sanitized-requirements.md | → `requirements-ingest` |
| `requirements-ingest` | Normalize any format to structured requirements | Raw docs (PDF/Word/MD) or sanitized-requirements.md | requirements.json/md | → `goals-extract` |
| `requirements-merge` | Combine multiple requirement sources with conflict resolution | Multiple requirement docs | unified-requirements.json/md | → `goals-extract` |
| `goals-extract` | Extract business goals and success criteria | requirements.json | goals.json/md | → `process-w5h` |
| `process-w5h` | Who/What/When/Where/Why/How analysis | requirements.json | w5h-analysis.json/md | → `domain-extractconcepts` |
| `process-scopemin` | Define MVP and minimal viable scope | requirements.json, goals.json | scope-analysis.json/md | → Planning |

### Domain Analysis
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `domain-extractconcepts` | Identify domain entities and concepts | requirements.json | domain-concepts.json/md | → `domain-alignentities` |
| `domain-alignentities` | Align concepts with existing org domain models | domain-concepts.json | domain-alignment.json/md | → `domain-proposenewconcepts` |
| `domain-proposenewconcepts` | Propose new concepts to fill domain gaps | domain-alignment.json | domain-newconcepts.json/md | → `diagram-generatecollaboration` |

### Planning
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `plan-derivetasks` | Convert requirements into actionable tasks | requirements.json, goals.json | task-breakdown.json/md | → `plan-estimateeffort` |
| `plan-estimateeffort` | Generate effort estimates with confidence levels | task-breakdown.json | effort-estimates.json/md | → `plan-buildschedule` |
| `plan-buildschedule` | Generate project schedules with critical path | task-breakdown.json, effort-estimates.json | project-schedule.json/md | → Execution |

### Design & Visualization
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `diagram-generatecollaboration` | Generate EDPS collaboration diagrams with stereotype classification and boundary validation (VR-1–VR-4 authoritative source) | domain artifacts | collaboration-diagrams.json/md, boundary_validation_report.json | → `hierarchy-management` |
| `hierarchy-management` | Decompose control-type participants into sub-processes; manage sub-folders, cross-references, hierarchy index, scale metrics, and `## System Boundary` declaration (boundary_type, PRJ-07) | collaboration.md | Level N+1 sub-folder, hierarchy-metadata.json, hierarchy-index.md | → `documentation-automation` |
| `documentation-automation` | Auto-generate level-calibrated main.md, process.md, collaboration.md, domain-model.md stubs for each hierarchy level | hierarchy-metadata.json, parent collaboration.md | Four doc files per level | → `orgmodel-update` |
| `org-model-map` | Build the Org Model Map data (format 1.0): models, levels, box boundaries, entities with domain-model properties, relationships; warns on entities with no class | hierarchy-metadata.json + index, domain-model.md | org-model-map-data.json | → Org Model Map page |
| `migration-tools` | Convert trees with old model folder names to index-only folders and old use-case script names to `UC-[###].md`; non-destructively migrate flat Project 1 diagrams to hierarchical boundary format | An old-named model tree; existing collaboration.md files | Renamed tree with links, metadata and indexes rewritten, conversion report; enhanced diagrams, migration-log.md | → `hierarchy-management` |
| `usecase-generatemodel` | Generate a boundary-scoped use-case model and linked detailed scripts, for any explicitly-typed boundary (PRJ-07) | domain-model.md, process.md, collaboration.md, boundary_type | use-case-model.md/json, use-case-scripts/UC-[###].md | → `ui-generatemodel` (software boundaries) |
| `ui-generatemodel` | Generate a software-boundary UI Model (UIModel/UIModelEntry/Aggregation) from its use-case model, closing the prior manual-authoring gap (PRJ-07) | use-case-model.json, domain-model.md | ui-model.md/json | → `model-validatealignment` |
| `model-validatealignment` | Validate cross-model entity/boundary alignment at the end of every modeling round; non-bypassable across solo/traditional and standard/rapid/compliance (PRJ-07) | domain/process/use-case/UI models in round scope | alignment-report-[round-id].md/json | → `screen-generateinventory` (software boundaries with UI) |
| `screen-generateinventory` | Generate a standalone, traceable screen inventory from a UI Model and requirements — entry point of the UI Prototyping pipeline | ui-model.json, requirements.json | screen-inventory.json/md | → `screen-generatelayout` |
| `screen-generatelayout` | Generate a literal, implementation-ready Markdown + embedded HTML/CSS layout specification per screen | screen-inventory.json, ui-model.json | layout-spec.md (per screen) | → `screen-generatemockup` |
| `screen-generatemockup` | Render a layout spec into a standalone, genuinely clickable HTML/JS mockup, opening via file:// with zero setup | layout-spec.md, screen-inventory.json | mockup.html (per screen) | → `screen-generateflow` |
| `screen-generateflow` | Diagram navigation across the screen set in Mermaid, manually verified edge-by-edge against real mockup `<a href>` links | screen-inventory.json, all mockup.html files | interaction-flows.md | → `screen-assembledocument` |
| `screen-assembledocument` | Assemble the consolidated UI design document (Markdown + JSON) summarizing and linking to all prior outputs — the durable handoff deliverable | screen-inventory.json, layout-spec.md, mockup.html, interaction-flows.md | design-document.md/json | → `screen-discussfeedback` |
| `screen-discussfeedback` | Present mockups as a stakeholder discussion surface, capture structured feedback, and route it into change-management with no manual re-transcription | mockup.html, interaction-flows.md, stakeholder commentary | feedback-log.md → change-management | → Gate & orchestrator registration |

**UI execution is conditional, Design & Visualization membership is not (PRJ-07, T06).** Every skill above is unconditionally catalogued under this category — `usecase-generatemodel`/`model-validatealignment` apply to *every* boundary (software or not), and the six `screen-*` skills plus `ui-generatemodel` only ever *produce output* for explicitly `software`-typed boundaries with an actual UI requirement. A `standard`/`rapid`/`compliance` project with no software boundary at all still runs `usecase-generatemodel` and `model-validatealignment` against its non-software boundaries — it simply never reaches `ui-generatemodel`/`screen-*` because nothing in its model ever satisfies their own boundary-type precondition. See [`edps-workflow-orchestrator`](edps-workflow-orchestrator/SKILL.md)'s Skill Catalogue for the DAG prerequisite IDs (S32, S39, S40 alongside the existing S33–S38) and the Modeling Rounds section for round/report lifecycle details.

### Process & Change Management
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `process-merge` | Merge process models with existing organizational models | Multiple process docs | process-merge.json/md | → `model-integration` |
| `process-findtopandupdate` | Identify and update top-level requirements in hierarchies | Analysis files, hierarchy | top-requirements-update.json/md | → `orgmodel-update` |
| `change-management` | Track, document, and manage requirement changes | Change requests (conversation) | Change documentation | → Update artifacts |
| `change-impact-analysis` | Trace change propagation across hierarchy levels with risk classification | hierarchy-metadata.json, change inputs | change-impact-report.json/md | → `orgmodel-update` |

### Model Integration
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `model-integration` | Integrate new domain models into existing org structures | domain-alignment.json, domain-newconcepts.json | model-integration.json/md | → `orgmodel-update` |
| `orgmodel-update` | Update organizational model documents (with EDPS-Hierarchy Guard preventing overwrite of hierarchy-aware files) | Model artifacts | orgModel document updates | → `integration-testing` |

### Compliance & Validation
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `hierarchy-validation` | Validate hierarchy structural integrity — 15 rules across cross-level consistency, cross-reference integrity, naming/structure (authoritative structural source) | hierarchy-metadata.json + orgModel folders | hierarchy-validation-report.json/md | → `edps-compliance` |
| `edps-compliance` | Score EDPS methodology compliance — 18 rules (VR-1–4 delegated to `diagram-generatecollaboration`; HR-2/6 and EP-1–4 native; HC-1/2, HE-1–5 and HT-1 imported from `hierarchy-validation`), plus EP-5 coverage metrics; gates on `hierarchy-validation` PASS | boundary_validation_report.json, hierarchy-validation-report.json | edps-compliance-report.json/md (0–100 score) | → `integration-testing` |
| `integration-testing` | Run the suite's executable checks (structure, catalogue, gate lint, tests, fixtures) and a project's gates | Skills folder, optional project | integration-test-report.md/json | → Fix failures |

### External Integration
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `github-issue-create-update` | Create and update GitHub Issues from local task markdown files | Local task files | GitHub Issues (created/updated) | ⇄ `github-issue-sync-status` |
| `github-issue-sync-status` | Sync local task status from GitHub Issue state changes | GitHub Issues | Updated local task files | ⇄ `github-issue-create-update` |

### Orchestration & Meta
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-workflow-orchestrator` | Coordinate end-to-end workflows: skill sequencing (DAG prerequisites), project state, completion gates, modeling rounds | Workflow archetype or resume request | Workflow plan, project state, gate results | → Execute next available skill |
| `edps-skill-navigator` | Recommend which skills to run, in order, from what the project already has | A goal or request | Recommended skill path | → Recommended skill or the orchestrator |
| `skill-creator` | Scaffold new EDPS-compliant skills following SKILL.md standard | Skill requirements | New SKILL.md + reference docs | → Implement skill |

## Common Workflows

### 🏁 New Project Setup (5 minutes)
```markdown
@workspace Use project-document-management skill to initialize a new project structure:

Project Name: Customer Portal Redesign
Project ID: CPR-2024
Description: Modernize customer portal with improved UX and mobile support
Stakeholders: Product, Engineering, Design, Customer Success
```

### 📑 Requirements Analysis Pipeline (15 minutes)
```markdown
@workspace Execute this requirements analysis workflow:

1. Use requirements-ingest skill on attached requirements document
2. Use goals-extract skill on the resulting requirements
3. Use process-w5h skill for comprehensive analysis
4. Use domain-extractconcepts skill to identify key entities

Project ID: CPR-2024

[Attach your requirements document here]
```

### 🔄 Iterative Planning (10 minutes)
```markdown
@workspace Help me scope this project for MVP delivery:

1. Use process-scopemin skill to identify core vs optional features
2. Use plan-derivetasks, plan-estimateeffort and plan-buildschedule to create a delivery timeline
3. Generate initial task breakdown

Project: Customer Portal Redesign (CPR-2024)
Timeline: 3 months
Team Size: 5 developers, 1 designer
```

### 📊 Complete Planning Pipeline (20 minutes)
```markdown
@workspace Execute full planning workflow from requirements to schedule:

1. Use plan-derivetasks skill to break down requirements into actionable tasks
2. Use plan-estimateeffort skill to estimate effort for all tasks
3. Use plan-buildschedule skill to generate project schedule with critical path

Project: Customer Portal Redesign (CPR-2024)
Team: 5 developers (3 senior, 2 junior), 1 designer
Deadline: 12 weeks from start
```

## Advanced Usage Patterns

### Skill Chaining
```markdown
@workspace Execute this complete requirements-to-design workflow:

1. Use requirements-ingest → goals-extract → process-w5h → domain-extractconcepts → domain-alignentities → diagram-generatecollaboration

Input: [Your requirements document]
Project: [PROJECT-ID]

Please chain these skills automatically and provide final collaboration diagrams.
```

### Change Management
```markdown
@workspace Handle this requirement change:

1. Use change-management skill to document this change request
2. Update affected artifacts using process-merge skill
3. Generate impact analysis with project-status-reporting skill

Change: Add real-time notifications to the customer portal
Project: CPR-2024
```

## File Structure Convention

Every skill reads and writes under one project root, created by `project-document-management`:

```
OrgDocument/projects/[NN] - [Project Name]/
├── artifacts/
│   ├── Analysis/          # Generated analysis and planning outputs
│   │   ├── requirements.json/md
│   │   ├── goals.json/md
│   │   ├── w5h-analysis.json/md
│   │   ├── scope-analysis.json/md
│   │   ├── domain-concepts.json/md
│   │   ├── domain-alignment.json/md
│   │   ├── collaboration-diagrams.json/md
│   │   ├── task-breakdown.json/md
│   │   ├── effort-estimates.json/md
│   │   ├── project-schedule.json/md
│   │   └── alignment-report-[round-id].json/md
│   ├── Source Materials/  # Original input documents, transcripts, references, and drafts
│   ├── Changes/           # [DATE]-[TYPE]-CHG-[NUM]-[description].md
│   ├── Documentation/     # Standard and hierarchical projects only
│   ├── Sample Data/
│   ├── Testing/           # Test cases, test results and generated test reports
│   └── UI Prototype/      # Only when the screen-* skills are in use
├── tasks/                 # task-tracking.md, T[NN]-[task-name].md
├── project-plan.md
├── project-metadata.json
└── main.md
```

Organizational models (process hierarchies with `main.md`, `process.md`, `collaboration.md`, `domain-model.md`, and the use-case and UI models) live separately under `OrgDocument/orgModel/[NN]/`. Process and sub-model folders are named by their two-digit number only (`OrgDocument/orgModel/01/02/`), so that deep hierarchies stay within the Windows path limit; each model's name is its `main.md` heading (`# 02 - Order Service Boundary`), and `OrgDocument/orgModel/hierarchy-index.md` lists every model by number and name. See [`hierarchy-management/references/folder-naming.md`](hierarchy-management/references/folder-naming.md). Use-case scripts are named by their use case ID alone (`use-case-scripts/UC-001.md`, numbered 001 to 999 within one model). Trees made with earlier skill versions are converted with `migration-tools`.

Path conventions used across the skills:
- In a `SKILL.md`, project paths are written in full from the repository root: `OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/requirements.json`.
- In a `gate.json`, artifact paths are relative to the project root: `artifacts/Analysis/requirements.json`.

What a skill folder may hold: `SKILL.md`, `gate.json`, `references/`, `scripts/` (with the skill's own tests), `assets/`, `examples/` (worked examples linked from `SKILL.md`) and `fixtures/` (test inputs and their expected results, read by the skill's tests). It never holds run output: test results, generated reports and test cases written while working on a project go to that project's `artifacts/Testing/`. A script that can save its results takes an output folder (for example `model-validatealignment`'s `run_fixtures.py --out`) and writes nothing into the skill folder.

## Completion Gates

Each skill has a `gate.json` stating what its output must contain. Check a skill's output with the gate runner (from the repository root):

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py requirements-ingest \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

Cross-model alignment has its own validator, which the `model-validatealignment` gate depends on:

```bash
python3 .github/skills/model-validatealignment/scripts/validate_alignment.py --round-id ROUND-001 \
    --root "OrgDocument/orgModel/[NN]" \
    --output-dir "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis"
```

See [`edps-workflow-orchestrator/references/gate-schema.md`](edps-workflow-orchestrator/references/gate-schema.md) for the gate format.

To check the whole suite (structure, catalogue, gate lint, all tests, and fixtures) after changing any skill:

```bash
python3 .github/skills/integration-testing/scripts/run_suite.py
```

## Tips for Success 💡

### Effective Prompting
- **Be specific**: Include project IDs and clear input descriptions
- **Chain related skills**: Use workflows instead of individual skills when possible
- **Validate outputs**: Check generated artifacts before proceeding to next steps
- **Iterate**: Refine inputs based on skill outputs for better results

### Project Organization
- **Start with structure**: Always use `project-document-management` first
- **Follow the pipeline**: Requirements → Goals → Analysis → Domain → Planning
- **Version control**: Skills create timestamped outputs for change tracking
- **Review outputs**: Each skill generates both JSON (machine) and MD (human) formats

### Common Patterns
```markdown
# Quick Analysis
@workspace Quick requirements analysis using requirements-ingest and goals-extract skills:
[Content]

# Full Domain Analysis  
@workspace Complete domain analysis pipeline (requirements-ingest → goals-extract → process-w5h → domain-extractconcepts):
[Content]

# Change Request
@workspace Process this change using change-management skill and update project status:
[Change description]
```

## Next Steps

1. **Browse individual skill guides**: Each skill has detailed documentation in its folder
2. **Try the examples**: Start with simple single-skill invocations
3. **Build workflows**: Chain skills together for comprehensive analysis
4. **Customize**: Adapt prompt patterns to your specific domain and needs

See the [`examples/`](examples/) folder for usage walkthroughs and prompt patterns, and [`INDEX.md`](INDEX.md) for navigation by use case.