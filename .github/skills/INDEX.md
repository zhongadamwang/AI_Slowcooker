# EDPS Skills Documentation Index

Complete navigation guide for EDPS (Evolutionary Development Process System) skills documentation.

**Version**: 2.8.0 | **Last Updated**: 2026-11-15 | **Skills**: every folder in this directory with a `SKILL.md` (skill IDs S00–S42, see the [orchestrator's Skill Catalogue](edps-workflow-orchestrator/SKILL.md#skill-catalogue); `edps-migration-tools` is deprecated)

> **Update (November 2026)**: Added `edps-usecase-generatemodel` (S32), `edps-model-validatealignment` (S39), and `edps-ui-generatemodel` (S40) (Project 07), and listed the six `screen-*` skills and `edps-workflow-orchestrator` in the category tables below. Fixed the per-skill documentation links, which pointed at a non-existent nested `.github/skills/` path.

> **Update (October 2026)**: Added `edps-screen-discussfeedback` (S38) — the sixth UI Prototyping skill (Project 06), presenting mockups as a stakeholder discussion surface and routing captured feedback into `edps-change-management`'s existing schema with no manual re-transcription. Confirmed during authoring (TR-09.1) that `edps-change-management`'s existing change-type taxonomy fully accommodates UI-specific feedback (e.g., mapping to `REQ-CHG` with the screen's `layout-spec.md` as an affected document) — no schema extension was needed. Supports solo-mode role-play reusing `edps-process-w5h`'s exact documentation pattern. Completes the MVP generation-and-discussion pipeline; only gate/orchestrator registration (T10) and end-to-end validation (T11) remain.

> **Update (October 2026)**: Added `edps-screen-assembledocument` (S37) — the fifth UI Prototyping skill (Project 06), assembling the consolidated UI design document (Markdown + JSON) that summarizes and links to the screen inventory, layout specs, mockups, and interaction flows without duplicating them. This is the project's primary durable handoff deliverable; its gate includes a `handoff_sanity_check_performed` check (via `stakeholder_confirmation`, self-verified in solo mode) confirming the document is readable by someone unfamiliar with the generating session.

> **Update (October 2026)**: Added `edps-screen-generateflow` (S36) — the fourth UI Prototyping skill (Project 06), diagramming navigation across the screen set in Mermaid. Deliberately uses `flowchart LR` rather than `edps-diagram-generatecollaboration`'s `sequenceDiagram` style, since screen-to-screen navigation is not a time-ordered message exchange between system components. Every edge is manually verified against a real `<a href>` link in the generated mockups (logged in a Verification Log), per the mockup-is-ground-truth principle — automating this check is the Phase 2 Enhancement feature R-603a, not yet built.

> **Update (October 2026)**: Added `edps-screen-generatemockup` (S35) — the third UI Prototyping skill (Project 06), rendering layout specs into standalone, genuinely clickable HTML/JS mockups that open via `file://` with zero setup. Its `portability_tested` gate check reuses the existing `stakeholder_confirmation` mechanism as a self-verification pattern (confirming the developer actually opened the file in a browser, not just reviewed the code) — the first UI Prototyping skill to use this check type.

> **Update (October 2026)**: Added `edps-screen-generatelayout` (S34) — the second UI Prototyping skill (Project 06), generating literal Markdown + embedded HTML/CSS layout specifications per screen, consuming `edps-screen-generateinventory`'s output.

> **Update (October 2026)**: Added `edps-screen-generateinventory` (S33) — the first skill in the new UI Prototyping category (Project 06), generating a standalone, traceable screen inventory from a project's UI Model and requirements. Further UI Prototyping skills (layout, mockup, flow generation) are planned.

> **Update (May 2026)**: Added `edps-requirements-sanitize` (S00) — a pre-ingestion sanitization skill that filters IT/infrastructure/operational noise and rewrites raw documents to focus on business processes and target system capabilities. `edps-requirements-ingest` now references it as a recommended upstream step for mixed-perspective sources.

## 📚 Documentation Structure

### 🚀 Getting Started
- **[Main Skills README](README.md)** - Overview and quick start guide
- **[Prompt Patterns Reference](examples/prompt-patterns-reference.md)** - Quick reference for common prompt patterns  
- **[Best Practices Guide](examples/best-practices-guide.md)** - Expert guidance and troubleshooting

### 📖 Detailed Usage Guides
- **[Requirements Processing Examples](examples/requirements-processing-examples.md)** - Document ingestion, analysis, and goal extraction
- **[Domain Modeling Examples](examples/domain-modeling-examples.md)** - Concept extraction, alignment, and visualization
- **[Planning & Management Examples](examples/planning-and-management-examples.md)** - Project setup, planning, and change control
- **[Workflow Integration Examples](examples/workflow-integration-examples.md)** - Advanced skill combinations and orchestration

---

## 🎯 Quick Navigation by Use Case

### 👋 New to EDPS Skills?
**Start here**: [Main README](README.md) → [Requirements Processing Examples](examples/requirements-processing-examples.md)

**Learning path**:
1. Read overview and essential prompt patterns
2. Try basic single-skill examples  
3. Practice simple skill chains
4. Advance to complex workflows

### 📋 Processing Requirements?
**Go to**: [Requirements Processing Examples](examples/requirements-processing-examples.md)

**Key patterns**:
- Document ingestion: `edps-requirements-ingest`
- Goal extraction: `edps-goals-extract`  
- Stakeholder analysis: `edps-process-w5h`
- Pipeline: `edps-requirements-ingest → edps-goals-extract → edps-process-w5h`

### 🎯 Domain Modeling?
**Go to**: [Domain Modeling Examples](examples/domain-modeling-examples.md)

**Key patterns**:
- Concept extraction: `edps-domain-extractconcepts`
- System alignment: `edps-domain-alignentities`
- Innovation planning: `edps-domain-proposenewconcepts`
- Visualization: `edps-diagram-generatecollaboration`

### 📊 Project Management?
**Go to**: [Planning & Management Examples](examples/planning-and-management-examples.md)

**Key patterns**:
- Project setup: `edps-project-document-management`
- Planning: `edps-plan-derivetasks` → `edps-plan-estimateeffort` → `edps-plan-buildschedule`; tracking: `edps-project-planning-tracking`
- Scope management: `edps-process-scopemin`
- Change control: `edps-change-management`
- Status reporting: `edps-project-status-reporting`

### 🔄 Advanced Workflows?
**Go to**: [Workflow Integration Examples](examples/workflow-integration-examples.md)

**Key patterns**:
- Full project lifecycle (90+ minutes)
- MVP definition workflows  
- Change impact assessment
- Enterprise portfolio integration
- Continuous improvement processes

### 🔧 Need Help?
**Go to**: [Best Practices Guide](examples/best-practices-guide.md)

**Troubleshooting**:
- Common issues and solutions
- Quality assurance practices
- Performance optimization
- Expert-level tips

---

## 🎨 Skills by Category

### 📋 Requirements & Analysis
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-requirements-sanitize** | Remove IT/operational/infrastructure noise; rewrite to business intent (run before ingest for mixed-perspective sources) | [Individual skill docs](edps-requirements-sanitize/SKILL.md) |
| **edps-requirements-ingest** | Transform any format to structured requirements | [Individual skill docs](edps-requirements-ingest/SKILL.md) |
| **edps-goals-extract** | Extract business goals and success criteria | [Individual skill docs](edps-goals-extract/SKILL.md) |
| **edps-process-w5h** | WHO/What/When/Where/Why/How analysis | [Individual skill docs](edps-process-w5h/SKILL.md) |
| **edps-process-merge** | Merge multiple requirement sources | [Individual skill docs](edps-process-merge/SKILL.md) |
| **edps-process-findtopandupdate** | Identify and update top-level requirements in hierarchies | [Individual skill docs](edps-process-findtopandupdate/SKILL.md) |
| **edps-requirements-merge** | Combine multiple requirement sources with conflict resolution | [Individual skill docs](edps-requirements-merge/SKILL.md) |

### 🎯 Domain Modeling
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-domain-extractconcepts** | Identify domain entities and concepts | [Individual skill docs](edps-domain-extractconcepts/SKILL.md) |
| **edps-domain-alignentities** | Align concepts with existing systems | [Individual skill docs](edps-domain-alignentities/SKILL.md) |
| **edps-domain-proposenewconcepts** | Propose new concepts for gaps | [Individual skill docs](edps-domain-proposenewconcepts/SKILL.md) |
| **edps-diagram-generatecollaboration** | Generate system interaction diagrams | [Individual skill docs](edps-diagram-generatecollaboration/SKILL.md) |
| **edps-model-integration** | Integrate new domain models into existing organizational structures | [Individual skill docs](edps-model-integration/SKILL.md) |
| **edps-hierarchy-management** | Decompose control-type participants into sub-processes; manage folder structure, metadata, and cross-reference navigation; `--op migrate` absorbs `edps-migration-tools` for non-destructive P1→P3 upgrades | [Individual skill docs](edps-hierarchy-management/SKILL.md) |
| **edps-documentation-automation** | Auto-generate `main.md`, `process.md`, `collaboration.md`, and `domain-model.md` for each process hierarchy level with level-appropriate content; takes precedence over `edps-orgmodel-update` for the four shared files in hierarchy-managed folders | [Individual skill docs](edps-documentation-automation/SKILL.md) |
| **edps-org-model-map** | Build and check the Org Model Map data from the orgModel's hierarchy metadata and class diagrams | [Individual skill docs](edps-org-model-map/SKILL.md) |
| **edps-migration-tools** | ~~DEPRECATED~~ — superseded by `edps-hierarchy-management --op migrate`; retained for backward compatibility during transition | [Individual skill docs](edps-migration-tools/SKILL.md) |

### 🖥️ Use-Case, UI Modeling & Prototyping
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-usecase-generatemodel** | Generate a boundary-scoped use-case model and linked detailed scripts for any explicitly-typed boundary | [Individual skill docs](edps-usecase-generatemodel/SKILL.md) |
| **edps-ui-generatemodel** | Generate a software boundary's UI Model from its use-case and domain models | [Individual skill docs](edps-ui-generatemodel/SKILL.md) |
| **edps-model-validatealignment** | Validate cross-model entity/boundary alignment at the end of every modeling round | [Individual skill docs](edps-model-validatealignment/SKILL.md) |
| **edps-screen-generateinventory** | Generate a traceable screen inventory from a UI Model and requirements | [Individual skill docs](edps-screen-generateinventory/SKILL.md) |
| **edps-screen-generatelayout** | Generate a literal HTML/CSS layout specification per screen | [Individual skill docs](edps-screen-generatelayout/SKILL.md) |
| **edps-screen-generatemockup** | Render layout specs into standalone, clickable HTML/JS mockups | [Individual skill docs](edps-screen-generatemockup/SKILL.md) |
| **edps-screen-generateflow** | Diagram verified navigation and dialog flows across the screen set | [Individual skill docs](edps-screen-generateflow/SKILL.md) |
| **edps-screen-assembledocument** | Assemble the consolidated UI design handoff document | [Individual skill docs](edps-screen-assembledocument/SKILL.md) |
| **edps-screen-discussfeedback** | Review prototypes with stakeholders and route feedback to `edps-change-management` | [Individual skill docs](edps-screen-discussfeedback/SKILL.md) |

### ✅ Compliance & Validation
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-compliance** | Validate EDPS methodology compliance (VR-1–4 delegated to `edps-diagram-generatecollaboration`, structural checks delegated to `edps-hierarchy-validation` via pre-condition gate); own rules: HR-2/HR-6 and EP-1–4; generates scored reports with remediation guidance | [Individual skill docs](edps-compliance/SKILL.md) |
| **edps-hierarchy-validation** | **Authoritative structural integrity checker.** Validates cross-level type consistency (HV-1–5), cross-reference link integrity (HX-1–5), and naming/structure rules (HN-1–4). All other skills delegate file/link integrity checks here. Supports full-tree and incremental single-branch modes with `--fix` auto-repair | [Individual skill docs](edps-hierarchy-validation/SKILL.md) |
| **edps-change-impact-analysis** | Trace change propagation across hierarchy levels (CI-1–5, CR-1–3); emits `change-impact-report.json` with `normalized_risk_level` field directly consumable by `edps-change-management`; supports `--mode what-if` (safe preview) and `--mode apply` (auto-fix navigational links) | [Individual skill docs](edps-change-impact-analysis/SKILL.md) |

### 📊 Planning & Management  
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-project-document-management** | Initialize project structure | [Individual skill docs](edps-project-document-management/SKILL.md) |
| **edps-project-planning-tracking** | Assemble the project plan and keep task tracking current | [Individual skill docs](edps-project-planning-tracking/SKILL.md) |
| **edps-project-status-reporting** | Generate status reports | [Individual skill docs](edps-project-status-reporting/SKILL.md) |
| **edps-plan-derivetasks** | Convert requirements into actionable development tasks | [Individual skill docs](edps-plan-derivetasks/SKILL.md) |
| **edps-plan-estimateeffort** | Generate effort estimates using multiple methodologies | [Individual skill docs](edps-plan-estimateeffort/SKILL.md) |
| **edps-plan-buildschedule** | Generate project schedules with dependencies and critical path | [Individual skill docs](edps-plan-buildschedule/SKILL.md) |
| **edps-process-scopemin** | Define MVP and scope boundaries | [Individual skill docs](edps-process-scopemin/SKILL.md) |
| **edps-change-management** | Track and manage changes; accepts `change-impact-report.json` with `normalized_risk_level` from `edps-change-impact-analysis` directly as `risk_level` in `affected_documents` | [Individual skill docs](edps-change-management/SKILL.md) |

### 🔗 Integration & Automation
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-github-issue-create-update** | Create and update GitHub Issues from local task files with dual CLI/API support | [Individual skill docs](edps-github-issue-create-update/SKILL.md) |
| **edps-github-issue-sync-status** | Sync local task status from GitHub Issue state changes with format preservation | [Individual skill docs](edps-github-issue-sync-status/SKILL.md) |

### 🧠 Meta Skills
| Skill | Purpose | Documentation |
|-------|---------|---------------|
| **edps-workflow-orchestrator** | Coordinate end-to-end workflows: skill sequencing, project state, completion gates, modeling rounds | [Individual skill docs](edps-workflow-orchestrator/SKILL.md) |
| **edps-skill-navigator** | Recommend which skills to run next for a request | [Individual skill docs](edps-skill-navigator/SKILL.md) |
| **skill-creator** | Create new EDPS skills | [Individual skill docs](skill-creator/SKILL.md) |
| **edps-integration-testing** | Run the suite's executable checks and a project's gates | [Individual skill docs](edps-integration-testing/SKILL.md) |
| **edps-orgmodel-update** | Update organizational model documents and folder structures | [Individual skill docs](edps-orgmodel-update/SKILL.md) |

---

## 🚀 Common Workflows Quick Reference

### ⚡ 15-Minute Quick Start
```markdown
@workspace Execute quick project foundation:
1. Use edps-project-document-management → project structure
2. Use edps-requirements-ingest → process requirements  
3. Use edps-goals-extract → business objectives

Project: [PROJECT-NAME] ([PROJECT-ID])
[Input requirements]
```

### 🎯 30-Minute MVP Definition
```markdown
@workspace Define MVP scope:
1. Use edps-process-w5h → stakeholder analysis
2. Use edps-process-scopemin → feature prioritization
3. Use edps-plan-derivetasks → edps-plan-buildschedule → MVP timeline

Business constraints: [timeline/budget/resources]
Input: OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/requirements.json
```

### 🔄 45-Minute Domain Analysis
```markdown
@workspace Complete domain modeling:
1. Use edps-domain-extractconcepts → identify entities
2. Use edps-domain-alignentities → align with existing systems  
3. Use edps-domain-proposenewconcepts → fill gaps
4. Use edps-diagram-generatecollaboration → visualize

Industry: [INDUSTRY-TYPE]
Integration: [EXISTING-SYSTEMS]
Input: OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/
```

### 📊 60-Minute Full Analysis Pipeline
```markdown
@workspace Execute complete analysis pipeline:
edps-requirements-ingest → edps-goals-extract → edps-process-w5h → edps-domain-extractconcepts → edps-domain-alignentities → edps-diagram-generatecollaboration → edps-process-scopemin

Project: [PROJECT-NAME] ([PROJECT-ID])
[Input requirements document]
```

### 🚀 Full Analysis-to-Planning Pipeline (End-to-End)
```markdown
@workspace Execute full EDPS analysis-to-planning pipeline:

Phase 1 — Setup:    edps-project-document-management
Phase 2 — Ingest:   edps-requirements-ingest → edps-goals-extract ‖ edps-process-w5h → edps-process-scopemin
Phase 3 — Domain:   edps-domain-extractconcepts → edps-domain-alignentities → edps-domain-proposenewconcepts
Phase 4 — Design:   edps-diagram-generatecollaboration → edps-hierarchy-management → edps-documentation-automation
Phase 5 — Process:  edps-process-merge → edps-process-findtopandupdate ‖ edps-change-impact-analysis
Phase 6 — Model:    edps-model-integration → edps-orgmodel-update
Phase 7 — Plan:     edps-plan-derivetasks → edps-plan-estimateeffort → edps-plan-buildschedule
Phase 8 — Validate: edps-hierarchy-validation → edps-compliance ‖ edps-integration-testing → edps-project-status-reporting

(‖ = parallel steps; the orchestrator's Skill Catalogue gives every prerequisite)

Project: [PROJECT-NAME] ([PROJECT-ID])
[Input requirements document]
```

---

## 📖 Reading Guide by Experience Level

### 🆕 Beginner (New to EDPS)
**Recommended reading order**:
1. [Main README](README.md) - Understand skills overview and basic patterns
2. [Prompt Patterns Reference](examples/prompt-patterns-reference.md) - Learn essential prompt structures
3. [Requirements Processing Examples](examples/requirements-processing-examples.md) - Start with basic document processing
4. Practice with simple single-skill invocations

**First skills to master**: `edps-requirements-ingest`, `edps-goals-extract`, `edps-project-document-management`

### 🚀 Intermediate (Familiar with Individual Skills)
**Focus areas**:
1. [Domain Modeling Examples](examples/domain-modeling-examples.md) - Learn concept extraction and alignment
2. [Planning & Management Examples](examples/planning-and-management-examples.md) - Master project management workflows
3. [Workflow Integration Examples](examples/workflow-integration-examples.md) - Practice skill chaining
4. [Best Practices Guide](examples/best-practices-guide.md) - Improve quality and efficiency

**Skills to develop**: Domain modeling skills, project management integration, workflow orchestration

### 💡 Advanced (Regular EDPS User)
**Advanced topics**:
1. [Workflow Integration Examples](examples/workflow-integration-examples.md) - Master complex orchestration
2. [Best Practices Guide](examples/best-practices-guide.md) - Expert-level optimization  
3. Enterprise-scale pattern development
4. Custom skill creation with [skill-creator](skill-creator/SKILL.md)

**Focus**: Enterprise integration, portfolio management, continuous improvement

### 🏢 Enterprise (Organization-Wide Implementation)
**Strategic guidance**:
1. Portfolio-level skill orchestration
2. Enterprise domain alignment strategies
3. Governance and compliance integration  
4. Training and adoption programs
5. Custom skill development for organizational needs

---

## 🔗 Related Resources

### Individual Skill Documentation
Each skill has detailed documentation in its respective folder:
- **Skill Definition**: Core purpose and capabilities
- **Input/Output Specifications**: Detailed parameter and format information
- **Usage Examples**: Skill-specific examples and patterns
- **Integration Guidance**: How skill connects to workflows

### GitHub Integration
- **Repository Structure**: How skills integrate with project management
- **Change Management**: Version control and artifact tracking
- **Collaboration Patterns**: Team usage and review workflows

### Development Resources
- **Skill Creation**: Guidelines for building new EDPS skills
- **Testing Patterns**: Quality assurance and validation approaches
- **Integration APIs**: Technical integration with external systems

---

## 📞 Getting Help

### Documentation Issues
- Missing examples or unclear guidance
- Request for additional use cases
- Suggestions for improvement

### Skill Usage Questions
- How to combine skills effectively
- Troubleshooting poor output quality  
- Optimization for specific domains

### Advanced Implementation
- Enterprise-scale deployment
- Custom skill development  
- Integration with existing tools

**Remember**: EDPS skills work best when used as integrated workflows with rich context. Start simple, build competency, then advance to complex orchestration patterns.

---

**Quick Start**: [Main README](README.md) | **Examples**: [Prompt Patterns](examples/prompt-patterns-reference.md) | **Help**: [Best Practices](examples/best-practices-guide.md)