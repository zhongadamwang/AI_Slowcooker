<!-- Identifier: V-05-03 -->

# 03 - UI Prototyping Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **UI Prototyping** | The parent skill group (participant `UIPrototyping` in 01/05), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **Project Owner** | Reviews the prototype and gives feedback | Stakeholder, reviewer | Actor; see model 01 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Inventory Generation** | Listing the screens with `edps-screen-generateinventory` |  | Control |
| **Layout Generation** | Writing layout specs with `edps-screen-generatelayout` |  | Control |
| **Mockup Generation** | Building clickable pages with `edps-screen-generatemockup` |  | Control |
| **Flow Generation** | Drawing interaction flows with `edps-screen-generateflow` |  | Control |
| **Document Assembly** | Writing the design document with `edps-screen-assembledocument` |  | Control |
| **Feedback Discussion** | Capturing walkthrough feedback with `edps-screen-discussfeedback` |  | Control |
| **Layout Spec** | Short for Layout Specification (below) |  | Class LayoutSpec |
| **UI Model Entry** | One UI-facing concept in a UI model |  | Class UIModelEntry; model 02 |
| **Screen** | A single distinct view/page in the prototyped UI; the fundamental unit of generation | View, Page | Always traces to a UIModelEntry, never a domain entity directly |
| **Screen Inventory** | The standalone artifact listing all identified screens for a project | Screen List, Prototype Index | Stored in `artifacts/UI Prototype/`, not embedded in the consolidated design document |
| **Layout Specification** | A Markdown document with embedded HTML/CSS code for a single screen, literal enough to guide implementation | Layout Spec | Distinct from a descriptive wireframe — must contain real, usable markup/styling |
| **Interactive Mockup** | A standalone, clickable HTML/JS file a stakeholder can open directly in a browser | Clickable Mockup, Prototype File | Must run via `file://` with zero build step, package manager, or server |
| **Interaction Flow** | A Mermaid-diagrammed model of navigation between screens | Flow Diagram, Navigation Flow | Follows `edps-diagram-generatecollaboration`'s existing Mermaid conventions |
| **Flow/Mockup Consistency Check** | Automated verification that a flow diagram's edges match the mockup's actual clickable transitions | Consistency Gate, Flow Validation | Implemented as a gate check, not a manual review step |
| **Design Document** | The consolidated, human-readable Markdown+HTML/CSS document summarizing screens, flows, components, and rationale | Consolidated Design Doc | Primary deliverable handed to a future developer; does not own screen storage (see Screen Inventory) |
| **Design Rationale** | Captured explanation for why a design decision was made, stored alongside the resulting artifact | Design Justification | Not just the artifact — the reasoning behind it |
| **In-Document Changelog** | A changelog section embedded within a design document, layout spec, or UI Model, recording its own version history | Embedded Changelog | Chosen over relying solely on git history to reconstruct design evolution |
| **Mockup-Driven Discussion** | Using the literal clickable mockup as the basis for stakeholder conversation, including following observed navigation | Prototype Walkthrough | Observed clicks/paths can surface where the flow diagram needs correction |
| **Feedback Item** | A single piece of structured stakeholder feedback captured during a mockup discussion | Structured Feedback | Routed into `edps-change-management`'s existing structured change-document workflow, not a separate ad-hoc mechanism |
| **Solo-Mode Role-Play** | The developer assuming a stakeholder role perspective during discussion when no real stakeholder is available | Role-Played Review | Assumptions documented inline; applies the existing `edps-process-w5h` solo-mode pattern (Iteration 4) |
| **Design Specification** | An externally authored UI design spec, in the same Markdown+HTML/CSS format, imported as a conformance seed | Imported Spec | Parsed into the same internal representation used for generated output |
| **Strict Conformance** | When a design spec is imported, the rule that generation must reuse exactly what's observed, with no invention of divergent styling/terminology | Import Fidelity | Contrast with the default "evolving" component inventory rigor used when no import exists |
| **Component Inventory** | The tracked set of reusable UI components; rigor depends on whether a Design Specification has been imported | Component Library (informal) | `evolving` by default; `strict-conformance` once an import exists |
| **Partial Import / Gap Detection** | Identifying which required screens/flows are not covered by an imported spec | Coverage Gap Analysis | Flags gaps for generation or stakeholder clarification |
| **UI Model** | A durable, evolving artifact mapping domain entities and their aggregations into UI-facing concepts | UIModel | Not a subtype of the generic `DomainModel` concept — a distinct, derived model that consumes a domain model as input (see `domain-alignment.md` REC-001) |

The terms from **Screen** onwards come from [model 02's vocabulary](../../../02/vocabulary.md), which stays their home (PRJ-10 DD-001).
