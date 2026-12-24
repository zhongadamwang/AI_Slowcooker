---
name: edps-screen-generateflow
description: Generate verified Mermaid interaction flows for UI prototypes, covering cross-page navigation and screen-local popup/dialog states. Use when documenting click-through journeys or reconciling flows with actual mockup links and tested event handlers. Fourth skill in the UI Prototyping pipeline.
license: MIT
metadata:
  version: 1.1.0
  last-updated: "2026-11-01"
---

# Screen Generate Flow

Generate Mermaid interaction-flow diagrams showing navigation between a project's screens, verified against the actual clickable mockups.

## Intent

Produce the **Interaction Flow** (`InteractionFlow`, R-603) for a project's screen set: a Mermaid diagram showing navigation/interaction between screens (e.g., "Login → Dashboard → Order Detail"), reusing `edps-diagram-generatecollaboration`'s existing sequence-diagram conventions rather than inventing a new diagramming notation. Without this skill, a generated screen set is a disconnected pile of individually-clickable mockups with no narrative tying them together — this skill is what lets a stakeholder (or the developer, in solo mode) see and discuss the *journey* through the screens, not just each screen in isolation.

Critically, this skill's diagram is **not generated in a vacuum** — FR-07.1 requires its edges to correspond to the actual navigation already implemented in `edps-screen-generatemockup`'s output (T06). The mockup is the ground truth; the flow diagram documents what the mockup actually does, not what was originally planned or intended. If the two diverge, the mockup wins and the diagram must be corrected (or, if the divergence reveals a mockup bug, the mockup is fixed and the diagram then documents the corrected behavior) — either way, this skill does not get to publish a diagram it hasn't verified against the real artifact.

## Inputs

- **Primary**: `artifacts/UI Prototype/screen-inventory.json` (from `edps-screen-generateinventory`) — the full screen set and their names/purposes
- **Secondary**: `artifacts/UI Prototype/SCR-[###]/mockup.html` for every screen (from `edps-screen-generatemockup`) — specifically, each mockup's actual `<a href="../SCR-[###]/mockup.html">` navigation links, which are this skill's ground truth for what edges to draw
- **Format**: The screen list plus the real navigation links embedded in each mockup file
- **Secondary**: Each layout's Interaction Specification and Prototype Verification, for control IDs, dialog states, and actual browser evidence

> **Pre-condition**: Both `edps-screen-generateinventory` and `edps-screen-generatemockup` must have already run for the screens being diagrammed. This skill does not invent navigation — it documents navigation that already exists in the mockups.

## Outputs

**Files Generated** (project-level, not per-screen, per T02's file layout convention):
- `artifacts/UI Prototype/interaction-flows.md` — a single Markdown document containing one or more Mermaid flow diagrams for the project, consolidated rather than split per-screen (since a flow, by nature, spans multiple screens — splitting it per-screen would fragment a single coherent diagram across files for no benefit)

### Markdown Structure (`interaction-flows.md`)

```markdown
# Interaction Flows

**Project**: [project_id]
**Generated**: [timestamp]
**Source**: screen-inventory.json, SCR-[###]/mockup.html (all screens)

## Primary Navigation Flow *(IF-001)*
**Screens Involved**: SCR-001 (Order Summary), SCR-002 (Customer Order History)
**Verified Against**: SCR-001/mockup.html, SCR-002/mockup.html *(see Verification Log below)*

\`\`\`mermaid
flowchart LR
    SCR001["Order Summary (SCR-001)"] -->|"View Customer Order History"| SCR002["Customer Order History (SCR-002)"]
    SCR002 -->|"Back to Order"| SCR001
\`\`\`

## [Additional Flows...]

## Verification Log

| Flow | Edge | Mockup Source | Status |
|---|---|---|---|
| IF-001 | SCR-001 → SCR-002 | SCR-001/mockup.html, line [N]: `<a href="../SCR-002/mockup.html">` | ✅ Verified |
| IF-001 | SCR-002 → SCR-001 | SCR-002/mockup.html, line [N]: `<a href="../SCR-001/mockup.html">` | ✅ Verified |

---
**Traceability**: Diagram edges verified against actual mockup navigation per FR-07.1 (manual in MVP; see edps-screen-generateflow's own Quality Checks)
**Generated**: [timestamp]
```

## Core Function

**Input**: Screen inventory + all screens' mockup.html navigation links
**Output**: A single consolidated flow-diagram document for the project
**Output Destination**: `artifacts/UI Prototype/interaction-flows.md`

## Usage

**GitHub Copilot Integration (Recommended):**
```markdown
Use this skill directly in Copilot by providing screen-inventory.json and
the full set of generated mockup.html files.
Copilot will produce a verified Mermaid flow diagram.

Example prompt:
"Use edps-screen-generateflow to diagram navigation across these screens,
verifying every edge against the actual <a href> links in their mockup.html
files — do not include an edge unless you can point to its source link."
```

## Workflow

Read [Prototype Quality Contract](../edps-screen-generatelayout/references/prototype-quality.md)
for interaction metadata and browser-verification rules.

### Step 1 — Extract actual navigation edges from the mockups

For every screen's `mockup.html`, resolve actual page-navigation links against
the source file (normally `<a href="../SCR-[###]/mockup.html">`). Record each
cross-screen link as a directed edge: source screen → target screen, with its
visible text as the label. Verify current-page links too, but do not turn
current-page navigation items into artificial journey edges.

Compare `data-transition-target` with the resolved `href` and inventory ID.
Verify each destination file and click-through behavior. Also extract local
`data-ui-action`/`data-ui-target` controls and native interactions; inspect their
actual handlers and observed browser results. Metadata alone is not evidence
that an action works.

**Do not** derive edges from inventory descriptions or intended requirements
alone. Navigation edges need real links; local-state edges need actual exercised
handlers or native controls. This is the mechanism that satisfies FR-07.1.

### Step 2 — Group edges into coherent named flows

Where the screen set has multiple distinct user journeys (e.g., an "order review" flow vs. a "customer management" flow), group edges into separate named Mermaid diagrams (`IF-001`, `IF-002`, ...) rather than one giant diagram mixing unrelated journeys — consistent with `edps-diagram-generatecollaboration`'s practice of multiple focused diagrams over one monolithic one. A small screen set may only need one flow; don't force an artificial split.

### Step 3 — Render using `edps-diagram-generatecollaboration`'s Mermaid conventions

Use `flowchart LR` (left-to-right) for screen-to-screen navigation flows — distinct from `edps-diagram-generatecollaboration`'s `sequenceDiagram` style, which models message exchanges between system participants (actors/boundaries/controls/entities), not screen-to-screen UI navigation. Screen navigation is more naturally a flowchart (nodes = screens, edges = navigation actions) than a sequence diagram (which implies time-ordered messages between distinct system components). Reuse `edps-diagram-generatecollaboration`'s general Mermaid styling conventions (clear node labels including the screen's ID, descriptive edge labels) while choosing the diagram *type* appropriate to this skill's actual content.

Add focused local-interaction diagrams when dialogs or other meaningful state
changes exist. Label nodes as owning-screen states, e.g. `SCR-001: Contact dialog
open`, not new screens. Include open, cancel/Escape, validation-error, and
successful-save paths as implemented. Keep local-state edges separate from
cross-page navigation and retain independently sequenced IF IDs.

### Step 4 — Build the Verification Log (FR-07.1's non-skippable step)

Per TR-07.1, this step is **mandatory and non-skippable**. For every edge record
its kind, source mockup/control ID and source location, actual link or handler
(including native browser behavior), and observed browser evidence. Navigation
must match a working link; local-state transitions must match exercised behavior.
Do not draw aspirational or unverified edges. Record blocked checks explicitly
and keep verification pending rather than publishing them as verified.

### Step 5 — Reconcile mockup/flow divergence, if found

If Step 4 reveals a mockup has a navigation link the diagram hadn't captured, or the diagram had assumed an edge that the mockup doesn't actually implement, resolve the divergence before finalizing: either add the missing edge (if the mockup's link is correct and intentional) or flag the mockup for correction (if the link exists but shouldn't, or is missing but should exist per the screen's purpose) — do not silently publish a diagram known to diverge from the real mockups.

## Quality Checks

1. **Every edge traces to real behavior**: navigation edges cite working links; local-state edges cite actual handlers/native controls and browser observations, with matching Verification Log entries.
2. **No orphaned journeys**: every screen with cross-screen navigation or meaningful local-state transitions appears in a flow. Document intentional standalone screens; a current-page navigation item alone does not require a self-loop diagram.
3. **Consolidated, not fragmented**: output is one project-level `interaction-flows.md`, never split per-screen (contrast with `layout-spec.md`/`mockup.html`, which are correctly per-screen since those entities genuinely are per-screen; a flow is not).
4. **Manual verification actually performed**: per TR-07.1, this is a required, logged step in MVP (the Verification Log *is* the evidence this happened) — not an automated gate check yet (that's R-603a, Phase 2 Enhancement, deferred per `scope-analysis.md`).
5. **Mermaid syntax verified**: render every fenced Mermaid block with the target renderer before publishing; fix any parse or render errors.
6. **Semicolons escaped in diagram text**: encode literal semicolons in labels as `#59;` per the shared [Mermaid generation rules](../edps-diagram-generatecollaboration/SKILL.md#3-mermaid-generation-rules).

## Integration

**Upstream**: `edps-screen-generateinventory` (screen set), `edps-screen-generatemockup` (ground-truth navigation links)

**Downstream**: `edps-screen-assembledocument` (T08, summarizes/references `interaction-flows.md` in the consolidated design document), `edps-screen-discussfeedback` (T09, R-611a's mockup-driven walkthrough can use this flow diagram as a map of the discussion, and observed stakeholder clicks during discussion may themselves surface a needed correction to this diagram — see R-611a)

**Typical pipeline**:
```
screen-inventory.json + all SCR-[###]/mockup.html (navigation links)
        → edps-screen-generateflow → interaction-flows.md (verified against real mockup links)
                                        ↓
                              edps-screen-assembledocument (T08)
                              edps-screen-discussfeedback (T09)
```

**Relationship to R-603a (Phase 2, not this task)**: this skill's Step 4/5 verification process is explicitly manual in MVP. The Phase 2 Enhancement feature (R-603a) will eventually automate this same check as a gate (`flow_mockup_consistency` check type, already reserved in `domain-concepts.md`'s `GateCheck` entity) — when that's built, it should automate exactly what Steps 4–5 already do manually, not redesign the verification logic from scratch.

## Example Prompt

```
Use the edps-screen-generateflow skill to diagram navigation for this project.

Screen Inventory (from screen-inventory.json): [paste or reference]
Mockups (from SCR-*/mockup.html): [paste or reference all generated mockup files]

Produce interaction-flows.md with Mermaid flowchart diagrams, grouped into
coherent named flows. Include a Verification Log confirming every edge traces
to a real <a href> link in the mockups — do not include any edge you cannot
verify against an actual link or tested local interaction. Include dialog
open/cancel/validation/save paths as local states of their owning screen.
```
