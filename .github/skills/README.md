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

Skills are grouped by category below. `S`-numbers (S00–S44) are **skill IDs**, defined in the [`edps-workflow-orchestrator`](edps-workflow-orchestrator/SKILL.md) Skill Catalogue; categories are referred to by name only (the former S1–S10 category labels are retired because they collided with skill IDs).

### Project Initialization
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-project-document-management` | Initialize project folder structure | Project details | Project folder tree | → `edps-requirements-ingest` |
| `edps-project-planning-tracking` | Assemble the project plan from the plan-* outputs and keep task tracking current | task-breakdown, effort-estimates, project-schedule | project-plan.md, task-tracking.md | → `edps-project-status-reporting` |
| `edps-project-status-reporting` | Generate status dashboards and reports | Project artifacts | Status reports | → Stakeholder review |

### Requirements Processing
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-requirements-sanitize` | Filter IT/operational noise; rewrite raw docs to business intent | Raw mixed-perspective doc | sanitized-requirements.md | → `edps-requirements-ingest` |
| `edps-requirements-ingest` | Normalize any format to structured requirements | Raw docs (PDF/Word/MD) or sanitized-requirements.md | requirements.json/md | → `edps-goals-extract` |
| `edps-requirements-merge` | Combine multiple requirement sources with conflict resolution | Multiple requirement docs | unified-requirements.json/md | → `edps-goals-extract` |
| `edps-goals-extract` | Extract business goals and success criteria | requirements.json | goals.json/md | → `edps-process-w5h` |
| `edps-process-w5h` | Who/What/When/Where/Why/How analysis | requirements.json | w5h-analysis.json/md | → `edps-domain-extractconcepts` |
| `edps-process-scopemin` | Define MVP and minimal viable scope | requirements.json, goals.json | scope-analysis.json/md | → Planning |

### Domain Analysis
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-domain-extractconcepts` | Identify domain entities and concepts | requirements.json | domain-concepts.json/md | → `edps-domain-alignentities` |
| `edps-domain-alignentities` | Align concepts with existing org domain models | domain-concepts.json | domain-alignment.json/md | → `edps-domain-proposenewconcepts` |
| `edps-domain-proposenewconcepts` | Propose new concepts to fill domain gaps | domain-alignment.json | domain-newconcepts.json/md | → `edps-diagram-generatecollaboration` |
| `edps-rules-extract` | Propose business rules and constraints for the orgModel: kind, strength, home model, targets and a trace-only source; check every model's rules and their citations | requirements.json, goals.json, w5h-analysis.json, domain-concepts.json, the orgModel | rules-proposal.json/md | → `edps-orgmodel-update` |
| `edps-entity-lifecycle` | Read and check entity lifecycles: a Mermaid state diagram per business entity in the Lifecycles section of the domain-model.md that defines its class | domain-model.md | lifecycle findings (LC-1 to LC-8) | → `edps-orgmodel-update` |

### Planning
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-plan-derivetasks` | Convert requirements into actionable tasks | requirements.json, goals.json | task-breakdown.json/md | → `edps-plan-estimateeffort` |
| `edps-plan-estimateeffort` | Generate effort estimates with confidence levels | task-breakdown.json | effort-estimates.json/md | → `edps-plan-buildschedule` |
| `edps-plan-buildschedule` | Generate project schedules with critical path | task-breakdown.json, effort-estimates.json | project-schedule.json/md | → Execution |

### Design & Visualization
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-diagram-generatecollaboration` | Generate EDPS collaboration diagrams with stereotype classification and boundary validation (VR-1–VR-4 authoritative source) | domain artifacts | collaboration-diagrams.json/md, boundary_validation_report.json | → `edps-hierarchy-management` |
| `edps-hierarchy-management` | Decompose control-type participants into sub-processes; manage sub-folders, cross-references, hierarchy index, scale metrics, and `## System Boundary` declaration (boundary_type, PRJ-07) | collaboration.md | Level N+1 sub-folder, hierarchy-metadata.json, hierarchy-index.md | → `edps-documentation-automation` |
| `edps-documentation-automation` | Auto-generate level-calibrated main.md, process.md, collaboration.md, domain-model.md stubs for each hierarchy level | hierarchy-metadata.json, parent collaboration.md | Four doc files per level | → `edps-orgmodel-update` |
| `edps-org-model-map` | Build the Org Model Map data (format 2.2): models, levels, box boundaries, entities with domain-model properties, relationships; warns on entities with no class; cuts it to one model level (level data 3.0) for the per-level map pages | hierarchy-metadata.json + index, domain-model.md | org-model-map-data.json | → Org Model Map page |
| `edps-process-navigator` | Play each process level as a scene: the organization's own figures (a figure set designed from its model, neutral default otherwise), one message per step or played by itself, inputs and deliverables from entity messages, branch cards, step inside and back, flow, domain model and sub-process tabs; one self-contained page, or scene data for one model level (level scene format 2.0) for the per-level navigator pages | hierarchy-metadata.json + index, collaboration.md, process.md, domain-model.md, navigator-figure-set.js | scene-data.json, process-navigator.html | ↔ Org Model Map page |
| `edps-model-navigation` | Build an Org Model Map page and a Process Navigator page for every model level, in a Model navigation folder that mirrors the model folders; each page shows its own level and links to parent, children and siblings; shared scripts, figure set and model index written once; never writes into the orgModel | hierarchy-metadata.json + index, collaboration.md, domain-model.md, process.md, navigator-figure-set.js | Model navigation/ (pages, level-data.js, shared/) | ↔ both pages per level |
| `edps-migration-tools` | Convert trees with old model folder names to index-only folders and old use-case script names to `UC-[###].md`; non-destructively migrate flat Project 1 diagrams to hierarchical boundary format | An old-named model tree; existing collaboration.md files | Renamed tree with links, metadata and indexes rewritten, conversion report; enhanced diagrams, migration-log.md | → `edps-hierarchy-management` |
| `edps-usecase-generatemodel` | Generate a boundary-scoped use-case model and linked detailed scripts, for any explicitly-typed boundary (PRJ-07) | domain-model.md, process.md, collaboration.md, boundary_type | use-case-model.md/json, use-case-scripts/UC-[###].md | → `edps-ui-generatemodel` (software boundaries) |
| `edps-ui-generatemodel` | Generate a software-boundary UI Model (UIModel/UIModelEntry/Aggregation) from its use-case model, closing the prior manual-authoring gap (PRJ-07) | use-case-model.json, domain-model.md | ui-model.md/json | → `edps-model-validatealignment` |
| `edps-api-generatemodel` | Generate the API Model of a software boundary that other systems use: one operation per message an automated actor sends into it | use-case-model.json, collaboration.md, domain-model.md | api-model.md/json | → `edps-model-validatealignment` |
| `edps-model-validatealignment` | Validate cross-model entity/boundary alignment at the end of every modeling round; non-bypassable across solo/traditional and standard/rapid/compliance (PRJ-07) | domain/process/use-case/UI models in round scope | alignment-report-[round-id].md/json | → `edps-screen-generateinventory` (software boundaries with UI) |
| `edps-screen-generateinventory` | Generate a standalone, traceable screen inventory from a UI Model and requirements — entry point of the UI Prototyping pipeline | ui-model.json, requirements.json | screen-inventory.json/md | → `edps-screen-generatelayout` |
| `edps-screen-generatelayout` | Generate a literal, implementation-ready Markdown + embedded HTML/CSS layout specification per screen | screen-inventory.json, ui-model.json | layout-spec.md (per screen) | → `edps-screen-generatemockup` |
| `edps-screen-generatemockup` | Render a layout spec into a standalone, genuinely clickable HTML/JS mockup, opening via file:// with zero setup | layout-spec.md, screen-inventory.json | mockup.html (per screen) | → `edps-screen-generateflow` |
| `edps-screen-generateflow` | Diagram navigation across the screen set in Mermaid, manually verified edge-by-edge against real mockup `<a href>` links | screen-inventory.json, all mockup.html files | interaction-flows.md | → `edps-screen-assembledocument` |
| `edps-screen-assembledocument` | Assemble the consolidated UI design document (Markdown + JSON) summarizing and linking to all prior outputs — the durable handoff deliverable | screen-inventory.json, layout-spec.md, mockup.html, interaction-flows.md | design-document.md/json | → `edps-screen-discussfeedback` |
| `edps-screen-discussfeedback` | Present mockups as a stakeholder discussion surface, capture structured feedback, and route it into edps-change-management with no manual re-transcription | mockup.html, interaction-flows.md, stakeholder commentary | feedback-log.md → edps-change-management | → Gate & orchestrator registration |

**UI execution is conditional, Design & Visualization membership is not (PRJ-07, T06).** Every skill above is unconditionally catalogued under this category — `edps-usecase-generatemodel`/`edps-model-validatealignment` apply to *every* boundary (software or not), and the six `screen-*` skills plus `edps-ui-generatemodel` only ever *produce output* for explicitly `software`-typed boundaries with an actual UI requirement. A `standard`/`rapid`/`compliance` project with no software boundary at all still runs `edps-usecase-generatemodel` and `edps-model-validatealignment` against its non-software boundaries — it simply never reaches `edps-ui-generatemodel`/`screen-*` because nothing in its model ever satisfies their own boundary-type precondition. See [`edps-workflow-orchestrator`](edps-workflow-orchestrator/SKILL.md)'s Skill Catalogue for the DAG prerequisite IDs (S32, S39, S40 alongside the existing S33–S38) and the Modeling Rounds section for round/report lifecycle details.

### Process & Change Management
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-process-merge` | Merge process models with existing organizational models | Multiple process docs | process-merge.json/md | → `edps-model-integration` |
| `edps-process-findtopandupdate` | Identify and update top-level requirements in hierarchies | Analysis files, hierarchy | top-requirements-update.json/md | → `edps-orgmodel-update` |
| `edps-change-management` | Track, document, and manage requirement changes | Change requests (conversation) | Change documentation | → Update artifacts |
| `edps-change-impact-analysis` | Trace change propagation across hierarchy levels with risk classification | hierarchy-metadata.json, change inputs | change-impact-report.json/md | → `edps-orgmodel-update` |

### Model Integration
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-model-integration` | Integrate new domain models into existing org structures | domain-alignment.json, domain-newconcepts.json | model-integration.json/md | → `edps-orgmodel-update` |
| `edps-orgmodel-update` | Update organizational model documents (with EDPS-Hierarchy Guard preventing overwrite of hierarchy-aware files) | Model artifacts | orgModel document updates | → `edps-integration-testing` |

### Compliance & Validation
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-hierarchy-validation` | Validate hierarchy structural integrity — 15 rules across cross-level consistency, cross-reference integrity, naming/structure (authoritative structural source) | hierarchy-metadata.json + orgModel folders | hierarchy-validation-report.json/md | → `edps-compliance` |
| `edps-compliance` | Score EDPS methodology compliance — 18 rules (VR-1–4 delegated to `edps-diagram-generatecollaboration`; HR-2/6 and EP-1–4 native; HC-1/2, HE-1–5 and HT-1 imported from `edps-hierarchy-validation`), plus EP-5 coverage metrics; gates on `edps-hierarchy-validation` PASS | boundary_validation_report.json, hierarchy-validation-report.json | edps-compliance-report.json/md (0–100 score) | → `edps-integration-testing` |
| `edps-integration-testing` | Run the suite's executable checks (structure, catalogue, gate lint, tests, fixtures) and a project's gates | Skills folder, optional project | integration-test-report.md/json | → Fix failures |

### External Integration
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-github-issue-create-update` | Create and update GitHub Issues from local task markdown files | Local task files | GitHub Issues (created/updated) | ⇄ `edps-github-issue-sync-status` |
| `edps-github-issue-sync-status` | Sync local task status from GitHub Issue state changes | GitHub Issues | Updated local task files | ⇄ `edps-github-issue-create-update` |

### Orchestration & Meta
| Skill | Purpose | Input | Output | Next Step |
|-------|---------|-------|---------|-----------|
| `edps-workflow-orchestrator` | Coordinate end-to-end workflows: skill sequencing (DAG prerequisites), project state, completion gates, modeling rounds | Workflow archetype or resume request | Workflow plan, project state, gate results | → Execute next available skill |
| `edps-skill-navigator` | Recommend which skills to run, in order, from what the project already has | A goal or request | Recommended skill path | → Recommended skill or the orchestrator |
| `skill-creator` | Scaffold new EDPS-compliant skills following SKILL.md standard | Skill requirements | New SKILL.md + reference docs | → Implement skill |

## Common Workflows

### 🏁 New Project Setup (5 minutes)
```markdown
@workspace Use edps-project-document-management skill to initialize a new project structure:

Project Name: Customer Portal Redesign
Project ID: CPR-2024
Description: Modernize customer portal with improved UX and mobile support
Stakeholders: Product, Engineering, Design, Customer Success
```

### 📑 Requirements Analysis Pipeline (15 minutes)
```markdown
@workspace Execute this requirements analysis workflow:

1. Use edps-requirements-ingest skill on attached requirements document
2. Use edps-goals-extract skill on the resulting requirements
3. Use edps-process-w5h skill for comprehensive analysis
4. Use edps-domain-extractconcepts skill to identify key entities

Project ID: CPR-2024

[Attach your requirements document here]
```

### 🔄 Iterative Planning (10 minutes)
```markdown
@workspace Help me scope this project for MVP delivery:

1. Use edps-process-scopemin skill to identify core vs optional features
2. Use edps-plan-derivetasks, edps-plan-estimateeffort and edps-plan-buildschedule to create a delivery timeline
3. Generate initial task breakdown

Project: Customer Portal Redesign (CPR-2024)
Timeline: 3 months
Team Size: 5 developers, 1 designer
```

### 📊 Complete Planning Pipeline (20 minutes)
```markdown
@workspace Execute full planning workflow from requirements to schedule:

1. Use edps-plan-derivetasks skill to break down requirements into actionable tasks
2. Use edps-plan-estimateeffort skill to estimate effort for all tasks
3. Use edps-plan-buildschedule skill to generate project schedule with critical path

Project: Customer Portal Redesign (CPR-2024)
Team: 5 developers (3 senior, 2 junior), 1 designer
Deadline: 12 weeks from start
```

## Advanced Usage Patterns

### Skill Chaining
```markdown
@workspace Execute this complete requirements-to-design workflow:

1. Use edps-requirements-ingest → edps-goals-extract → edps-process-w5h → edps-domain-extractconcepts → edps-domain-alignentities → edps-diagram-generatecollaboration

Input: [Your requirements document]
Project: [PROJECT-ID]

Please chain these skills automatically and provide final collaboration diagrams.
```

### Change Management
```markdown
@workspace Handle this requirement change:

1. Use edps-change-management skill to document this change request
2. Update affected artifacts using edps-process-merge skill
3. Generate impact analysis with edps-project-status-reporting skill

Change: Add real-time notifications to the customer portal
Project: CPR-2024
```

## File Structure Convention

Every skill reads and writes under one project root, created by `edps-project-document-management`:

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

Organizational models (process hierarchies with `main.md`, `process.md`, `collaboration.md`, `domain-model.md`, and the use-case and UI models) live separately under `OrgDocument/orgModel/[NN]/`. Process and sub-model folders are named by their two-digit number only (`OrgDocument/orgModel/01/02/`), so that deep hierarchies stay within the Windows path limit; each model's name is its `main.md` heading (`# 02 - Order Service Boundary`), and `OrgDocument/orgModel/hierarchy-index.md` lists every model by number and name. See [`edps-hierarchy-management/references/folder-naming.md`](edps-hierarchy-management/references/folder-naming.md). Use-case scripts are named by their use case ID alone (`use-case-scripts/UC-001.md`, numbered 001 to 999 within one model). Trees made with earlier skill versions are converted with `edps-migration-tools`.

Path conventions used across the skills:
- In a `SKILL.md`, project paths are written in full from the repository root: `OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/requirements.json`.
- In a `gate.json`, artifact paths are relative to the project root: `artifacts/Analysis/requirements.json`.

What a skill folder may hold: `SKILL.md`, `gate.json`, `references/`, `scripts/` (with the skill's own tests), `assets/`, `examples/` (worked examples linked from `SKILL.md`) and `fixtures/` (test inputs and their expected results, read by the skill's tests). It never holds run output: test results, generated reports and test cases written while working on a project go to that project's `artifacts/Testing/`. A script that can save its results takes an output folder (for example `edps-model-validatealignment`'s `run_fixtures.py --out`) and writes nothing into the skill folder.

## Completion Gates

Each skill has a `gate.json` stating what its output must contain. Check a skill's output with the gate runner (from the repository root):

```bash
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py edps-requirements-ingest \
    --project "OrgDocument/projects/[NN] - [Project Name]"
```

Cross-model alignment has its own validator, which the `edps-model-validatealignment` gate depends on:

```bash
python3 .github/skills/edps-model-validatealignment/scripts/validate_alignment.py --round-id ROUND-001 \
    --root "OrgDocument/orgModel/[NN]" \
    --output-dir "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis"
```

See [`edps-workflow-orchestrator/references/gate-schema.md`](edps-workflow-orchestrator/references/gate-schema.md) for the gate format.

To check the whole suite (structure, catalogue, gate lint, all tests, and fixtures) after changing any skill:

```bash
python3 .github/skills/edps-integration-testing/scripts/run_suite.py
```

## Tips for Success 💡

### Effective Prompting
- **Be specific**: Include project IDs and clear input descriptions
- **Chain related skills**: Use workflows instead of individual skills when possible
- **Validate outputs**: Check generated artifacts before proceeding to next steps
- **Iterate**: Refine inputs based on skill outputs for better results

### Project Organization
- **Start with structure**: Always use `edps-project-document-management` first
- **Follow the pipeline**: Requirements → Goals → Analysis → Domain → Planning
- **Version control**: Skills create timestamped outputs for change tracking
- **Review outputs**: Each skill generates both JSON (machine) and MD (human) formats

### Common Patterns
```markdown
# Quick Analysis
@workspace Quick requirements analysis using edps-requirements-ingest and edps-goals-extract skills:
[Content]

# Full Domain Analysis  
@workspace Complete domain analysis pipeline (edps-requirements-ingest → edps-goals-extract → edps-process-w5h → edps-domain-extractconcepts):
[Content]

# Change Request
@workspace Process this change using edps-change-management skill and update project status:
[Change description]
```

## Next Steps

1. **Browse individual skill guides**: Each skill has detailed documentation in its folder
2. **Try the examples**: Start with simple single-skill invocations
3. **Build workflows**: Chain skills together for comprehensive analysis
4. **Customize**: Adapt prompt patterns to your specific domain and needs

See [`INDEX.md`](INDEX.md) for navigation by use case, and ask `edps-skill-navigator` which skill, or sequence of skills, fits a request.