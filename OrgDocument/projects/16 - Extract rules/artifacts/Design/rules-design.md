# Business Rules in the orgModel — Design

**Project**: PRJ-16 Extract rules
**Task**: T01
**Date**: 2026-12-30
**Status**: Approved by the owner 2026-12-30, with D-1 to D-5 as recommended
**Sources**: [requirements](../Analysis/requirements.md) R-001 to R-024, [open-question answers](../Source%20Materials/open-question-answers.md)

## 1. What it is

A model's **rules** are the business rules and constraints that govern what happens in that model: who may do what, in which order, and what an entity's data and states must respect. Each rule is stated once, in plain business language, in the model it belongs to. Other models cite it by ID instead of restating it. Each rule also records where it came from, but only for tracing: the statement alone is enough to use it.

Rules sit beside the model's other files:

```
[model folder]/
├── main.md, process.md, collaboration.md        ← unchanged
├── domain-model.md                              ← its "## Business Rules" section becomes a pointer (Section 6)
├── use-case-scripts/, api-model.json            ← may cite rules (Section 7)
└── rules.md / rules.json                        ← NEW: the model's rules
```

`rules.json` is what the checks read; `rules.md` is written from it by the skill's script and is what people and agents read.

## 2. What counts as a rule

| Kind | What it constrains | Example from this orgModel |
|---|---|---|
| `business-rule` | How the process is run: who may do what, approvals, order, what must happen before what | No plan is applied to the orgModel before it is accepted |
| `entity-constraint` | An entity's data, identity, values or states | A change record keeps its ID; a rejected change stays recorded |
| `external-constraint` | A limit set outside the organization: law, regulation, contract, a standard the organization must follow | (none in this orgModel today; for example "Personal data is kept no longer than the law allows") |

Each rule also has a **strength**: `must` (a breach is an error) or `should` (a recommendation; for example VR-4 in 01/05/01, "a warning only").

Not rules, and so not kept (R-018, R-024):
- **Project constraints**: budget, deadline, mandated technology for one project. They stay in that project's goals.
- **Design decisions** about how a model or a skill is built, for example 02's "No Target Framework Assumption". If a decision still governs the process, it is rewritten as a rule; otherwise it is left out, and T09 records why.
- **Executable logic.** A rule is a statement, not a condition a machine evaluates.

## 3. rules.json

```json
{
  "model_path": "01/06",
  "generated_at": "ISO-8601",
  "changelog": [{ "version": "1.0", "date": "2026-12-30", "change": "Migrated from the domain model's Business Rules section" }],
  "rules": [
    {
      "rule_id": "BR-023",
      "title": "No plan applied before acceptance",
      "statement": "No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly.",
      "kind": "business-rule",
      "strength": "must",
      "applies_to": [
        { "type": "participant", "ref": "OrgModelUpdate" },
        { "type": "entity", "ref": "OrgModelUpdatePlan" },
        { "type": "entity", "ref": "IntegrationPlan" },
        { "type": "entity", "ref": "ProcessMergePlan" }
      ],
      "sources": [
        {
          "type": "document",
          "document": ".github/skills/edps-orgmodel-update/SKILL.md",
          "location": "Intent, paragraph 1",
          "quote": "apply a plan only once it is accepted (in traditional collaboration mode by the process owner; in solo mode by the developer, stated explicitly)"
        }
      ],
      "status": "active"
    }
  ]
}
```

| Field | Rule |
|---|---|
| `model_path` | The model folder, relative to the orgModel root (`01/06`; `01` for a process root) |
| `rule_id` | `BR-###`, unique across the whole orgModel (D-1). Kept on revision and when a rule moves to another model; never reused |
| `title` | A short name for the rule's heading in rules.md |
| `statement` | One or two sentences of plain business language. No requirement IDs, project IDs or links: those go in `sources` (RL-5) |
| `kind` | `business-rule`, `entity-constraint` or `external-constraint` |
| `strength` | `must` or `should` |
| `applies_to` | What the rule governs, each target resolved in this model (Section 5). May be empty while targets are unclear, with a warning (RL-6) |
| `sources` | At least one source (Section 4) |
| `status` | `active` or `retired`. A retired rule stays in the file with a changelog entry, so its ID is never reused; `replaced_by` names its successor, if any |
| `rationale` | Optional: one sentence on why the rule exists, when the statement does not make it obvious |

## 4. Source references (trace-only)

A source reference says where a rule came from, so someone can check it. It is never needed to understand the rule.

| `type` | Fields | Use |
|---|---|---|
| `requirement` | `project` (PRJ-NN), `requirement` (R-###), `document` (path), optional `quote` | A project requirement |
| `document` | `document` (path from the repository root), `location`, optional `project`, optional `quote` | Any other file: a source material, a skill definition, a regulation's text kept in the repository |
| `decision` | `project`, `decision` (D-#, DD-###, OQ-#), `document`, optional `quote` | An owner's decision recorded in a project |
| `unknown` | `note` | No source could be found; the note says what was searched and where the rule was first written |

- `quote` is at most 300 characters, copied exactly. It lets a reader see the source's wording without opening it.
- When a source's wording differs from the statement (Section 9 shows two cases), the statement is what the model means, and the changelog says why it differs.

## 5. Where a rule lives and what it applies to

A rule lives in the **lowest model whose own content it governs**: its home, as for entities (R-005). Its targets resolve in that model:

| Target `type` | `ref` | Resolves when |
|---|---|---|
| `process` | none | Always: the rule governs the model as a whole |
| `participant` | Participant id | A participant of the model's `collaboration.md` |
| `entity` | Class name, or `<folder>:<Class>` | As the alignment contract's Section 1.1 resolves entity references |
| `transition` | `Class: From --> To` | A transition in the home lifecycle of that class |
| `use-case` | `UC-###` | A use case in the model's `use-case-model.json` |
| `operation` | `OP-###` | An operation in the model's `api-model.json` |

- A rule governs its home model **and everything below it**. A child model may cite its ancestors' rules; it never copies them.
- A parent may state its own rule about one of its participants, even when a child refines it. For example 01's "Changes to the org model are made only through the Process, Change and Model Integration stage" (participant `ChangeIntegration`) and 01/06's "Only `edps-orgmodel-update` writes to the orgModel" are two rules at two levels, not a duplicate.
- The same statement in two models is reported (RL-7), so a copy is replaced by a citation.

## 6. The domain model's pointer

The `## Business Rules` heading stays, so `place_classes.py` and the lifecycle format still find their section boundaries, and its list is replaced by a pointer:

```markdown
## Business Rules

This model's rules are in [rules.md](rules.md): BR-022 to BR-026.
```

## 7. Citing a rule

| Where | How | Checked by |
|---|---|---|
| Use-case script | `*(Rule: BR-024)*` at the end of a line in Preconditions, Main Flow, Alternative / Exception Paths or Postconditions; several as `*(Rule: BR-024, BR-026)*` | Alignment round (RL-8) |
| API model error | Optional `"rule_ref": "BR-026"` on an error | Alignment round (RL-8) |
| Lifecycle transition | A `**Transition rules**:` line under the diagram, like the "Changes without a state change" line: `Proposed --> Rejected: BR-026` (several separated by ` · `) | `check_lifecycles.py` (new LC-9) |

A citation resolves when the rule exists, is `active`, and lives in the citing model or one of its ancestors. A cited `retired` rule names its `replaced_by` in the finding.

## 8. Checks

The checks live in the new skill's script (`check_rules.py`), run on one model folder or the whole orgModel (D-3). The alignment round runs them for its boundaries and adds the citation check. `edps-orgmodel-update` runs them after each write, as it does the lifecycle check.

| Code | Level | Reports |
|---|---|---|
| RL-1 | error | `rules.json` unreadable, or a rule missing a field, with an unknown `kind`, `strength` or `status`, or a badly formed ID |
| RL-2 | error | A rule ID used twice in the orgModel |
| RL-3 | error | A target that does not resolve in the rule's model |
| RL-4 | error | A rule with no source; `unknown` with a note counts as a source |
| RL-5 | error | A statement that contains a requirement ID, a project ID or a link |
| RL-6 | warning | A rule that applies to nothing yet |
| RL-7 | warning | The same statement, ignoring case and spaces, in two models |
| RL-8 | error | A citation of a rule that does not exist, is retired, or is not in the citing model or an ancestor |
| RL-9 | warning | A domain model whose `## Business Rules` section lists rules instead of a pointer, or whose pointer names IDs its `rules.json` does not have |
| RL-10 | warning | A link from an orgModel document into a project's `artifacts/` outside a trace place (D-5) |
| LC-9 | error | A lifecycle's transition rule cites a missing, retired or out-of-scope rule |

`[UNRESOLVED` markers in a rule or citation are reported as needing clarification, as in the other models.

## 9. Worked example: 01/06's rules

The five rules in [01/06's domain model](../../../../orgModel/01/06/domain-model.md), in the new format. IDs are placeholders here; T10 assigns the final numbers.

| ID | Statement | Kind | Applies to | Source |
|---|---|---|---|---|
| BR-022 | Only the Org Model Update step writes to the orgModel; the other steps produce plans. | business-rule, must | participant `OrgModelUpdate`; entity `OrgModel` | `edps-orgmodel-update/SKILL.md`: "This is the only skill that writes organizational model documents from project analysis." |
| BR-023 | No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly. | business-rule, must | participant `OrgModelUpdate`; entities `OrgModelUpdatePlan`, `IntegrationPlan`, `ProcessMergePlan` | `edps-orgmodel-update/SKILL.md`, quoted in Section 3 |
| BR-024 | Impact analysis first runs without changing anything; repairs are made only after the user confirms them. | business-rule, must | participant `ImpactAnalysis`; entity `ImpactReport` | `edps-change-impact-analysis/SKILL.md`, Step 5: "What-If Mode (default) … Apply Mode … only after user confirmation." |
| BR-025 | A CRITICAL risk is reported as HIGH with the critical flag set. | entity-constraint, must | entity `ImpactReport` | `edps-change-impact-analysis/SKILL.md`, risk table: "capped at High with `critical_flag: true` to preserve visibility" |
| BR-026 | A change record keeps its ID, and a rejected change stays recorded. | entity-constraint, must | entity `ChangeRecord`; transition `ChangeRecord: Proposed --> Rejected` | Two sources: `edps-change-management/SKILL.md`, "Change ID Management" (the ID); `unknown` for the rejected change: "No source found in edps-change-management or PRJ-10; first written in 01/06 by PRJ-10 T05" |

What tracing found while working these through:
- **BR-023's old statement was wrong in a detail.** It said "before the Project Owner accepts it"; the skill says the process owner, or the developer in solo mode. The new statement follows the source, and the changelog says so.
- **BR-024 was stated more strongly than its source.** "Runs in what-if mode before any repair" became what the skill says: what-if is the default, and fixes wait for the user's confirmation.
- **Half of BR-026 has no source.** It is kept, with the search recorded, for the owner to confirm in T09.
- **These rules came from skill definitions, not project requirements.** PRJ-10 wrote this folder from the skills' `SKILL.md` files, so `document` sources are the common case for this orgModel.

`01/06/rules.md`, as the script would write it:

```markdown
# 06 - Process, Change and Model Integration Boundary — Rules

Rules that govern this model and everything below it. Sources are for tracing only.

## BR-023 No plan applied before acceptance *(business rule, must)*
No plan is applied to the orgModel before it is accepted: by the process owner, or in solo mode by the developer, stated explicitly.

**Applies to**: Org Model Update (participant) · OrgModelUpdatePlan, IntegrationPlan, ProcessMergePlan (entities)
**Source**: `.github/skills/edps-orgmodel-update/SKILL.md`, Intent: "apply a plan only once it is accepted (in traditional collaboration mode by the process owner; in solo mode by the developer, stated explicitly)"

…

## Changelog
| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section; BR-023 and BR-024 restated to match their sources |
```

All five rules pass RL-1 to RL-7 by hand: targets are participants and classes of 01/06, every rule has a source, and no statement contains a project ID.

## 10. Trace-only references and the context rule (R-013, R-014, R-020)

**What is trace-only.** These places hold references for tracing, and the model must make sense without following them:
- a rule's `sources`;
- a `**Source Requirements**:`, `**Source Analysis**:` or `**See also**:` line, and a `## Requirements Source` section in `main.md`;
- a short label such as `(PRJ-10 DD-005)` after a statement that already says what it means.

Existing lines are not rewritten (R-020). Measured today: 146 references sit in those places, and 4 links into a project's `artifacts/` sit elsewhere (02/main.md, 01/main.md twice, 01/test-case-list.md); RL-10 reports those four.

**The context rule.** Agents read this before working with the models:

> Work from the orgModel: its documents, including each model's `rules.md`, are meant to be enough. Source references (rule sources, Source Requirements lines, Requirements Source sections, links into `OrgDocument/projects/`) are for tracing only. Open a project's source materials or analysis only when the task is to trace something, or the user allows it.

## 11. The skill, and what changes in other skills

- **New skill `edps-rules-extract`** (S47, Domain, after `edps-domain-extractconcepts`). Reads a project's sanitized requirements, requirements, goals, W5H analysis and domain concepts; proposes rules with homes, targets and sources as `artifacts/Analysis/rules-proposal.json` and `.md`; keeps IDs stable on revision. Scripts: `rules_model.py` (`--check`, `--render`) and `check_rules.py` (RL-1 to RL-10 on a folder or the tree).
- **`edps-orgmodel-update`** applies an accepted proposal: writes `rules.json`, renders `rules.md`, replaces the section with the pointer, and runs `check_rules.py`. Allowed in hierarchy-managed folders as a targeted edit, like class placement.
- **`edps-usecase-generatemodel`, `edps-api-generatemodel`**: cite rules instead of restating them. **`edps-entity-lifecycle`**: the `**Transition rules**:` line and LC-9. **`edps-model-validatealignment`**: contract section, rules files in the round's versions, RL checks and RL-8.
- **Analysis skills** (`edps-requirements-sanitize`, `-ingest`, `edps-goals-extract`, `edps-process-w5h`, `edps-domain-extractconcepts`): one line each handing rules on to `edps-rules-extract`. Their outputs do not change.

## 12. Decisions for the owner

| | Decision | Recommended | Alternative |
|---|---|---|---|
| D-1 | Rule ID scope | **One sequence across the orgModel** (`BR-###`), so a citation needs no model path and a rule can move without a new ID | IDs per model, cited as `01/06:BR-003` |
| D-2 | The domain model's section | **Keep the heading with a pointer** (Section 6), so existing tools and readers find it | Remove the section; tools updated in T04 |
| D-3 | Where the checks run | **In the new skill's `check_rules.py`**, run on any folder or the tree, and called by the alignment round and `edps-orgmodel-update`; process roots have no alignment round, and 3 of the 14 sections are in process roots | Only inside the alignment round |
| D-4 | Where the context rule is stated | **The orchestrator's and the navigation skills' SKILL.md files, and a new `OrgDocument/orgModel/README.md`**, so it travels with the skills and with this organization's models | Also a repository `CLAUDE.md` / `.github/copilot-instructions.md`, which agents load automatically but which is this repository's configuration, not a skill |
| D-5 | How strict the trace-only check is | **Text checks only**: RL-5 (no project IDs or links in a rule) as an error and RL-10 (links into `artifacts/` outside trace places) as a warning; whether a sentence still makes sense without its reference is judged in the owner review (T13) | Also flag every `PRJ-` mention outside trace places: about 190 today, mostly decision labels that are already self-explaining |
