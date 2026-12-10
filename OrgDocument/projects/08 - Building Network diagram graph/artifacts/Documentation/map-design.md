# Org Model Map — Interaction and Visual Design

**Project**: PRJ-08
**Task**: T08
**Status**: Ready for the M3 walkthrough
**Last Updated**: 2026-12-10
**Mockup**: [mockup/org-model-map-mockup.html](mockup/org-model-map-mockup.html). Open it in a browser; it needs no server. The sample data is also at [../Sample Data/sample-map-data.json](../Sample%20Data/sample-map-data.json).

## Owner Decisions (2026-12-10)

| Topic | Decision |
|---|---|
| Relationships with an entity at only one end | **Ghost class chips**: a small dashed chip named after the class, just outside the entity's boundary, joined by a dashed line |
| Game-like touches | **Springy zoom transitions** only. Hover glow, an exploration meter and a breadcrumb trail were offered and not adopted |
| Look | **Bright and rounded**: soft pastel boundaries, round bubbles, bold labels, light background |
| Mockup data | **Rich sample data**: an invented organisation with three processes, three levels and every kind of line |

These sit on top of the T01 decisions: related models (DD-006), shared selection (DD-007), a single HTML file (DD-008) and owner sign-off as the quality check (DD-009).

## Layout

```
┌──────────────────────────────────────────────────────────────────────────┐
│  Org Model Map                                    [Level 0] [1] [2]      │
├───────────────────┬──────────────────────────────────────────────────────┤
│ MODEL TREE        │  RELATIONSHIP VIEW                                   │
│ ▾ L0 Order Fulf.  │        (parent)          ( linked )                  │
│   ▸ L1 Order H.   │            ○                 ○                       │
│   ▸ L1 Warehouse  │   ╭───────────── focused model ─────────────╮       │
│ ▾ L0 Customer S.  │   │ ┌ Storefront ┐  ┌ Fulfilment ┐          │  (+2)  │
│   ▸ L1 Escalat.   │   │ │ (Order)───────│─(Shipment) │          │ others │
│   L0 Finance      │   │ │  ◯ Order H.│  │  ◯ Wareh.  │ ┄[Customer]       │
│                   │   │ └────────────┘  └────────────┘          │       │
│                   │   ╰──────────────────────────────────────────╯       │
│                   │                              ┌ Order Store ───────┐  │
│                   │                              │ order_id   String  │  │
│                   │                              │ status     Status  │  │
│                   │                              └────────────────────┘  │
└───────────────────┴──────────────────────────────────────────────────────┘
```

- **Model tree (left, R-001, R-002, R-007)**: processes at the top, with submodels indented beneath their parent. Each row has a level badge (`L0`, `L1`, …) and the number of business entities. Clicking a row focuses that model.
- **Relationship view (right, R-003 to R-006)**: model bubbles. Inside a bubble are its box boundaries (pastel rounded rectangles), the business entities in each boundary (pills), its submodels (small bubbles, inside the boundary that holds them) and the relationship lines between entities.
- **Level tabs (top right)**: show an overview of every model at that level side by side. This is how a user browses a level without choosing a model first.
- **Detail card (bottom right of the view)**: appears when an entity or a line is selected.

## Interactions

| # | User action | What happens | Requirement |
|---|---|---|---|
| I-1 | Open the page | Level 0 overview: one bubble per process, each drawn small with its boundaries and entity dots | R-001, R-003 |
| I-2 | Click a model bubble, a submodel, a tree row, or a related-model bubble | That model springs to the centre and grows. Its **related models** (parent and linked models, DD-006) shrink onto a ring around it, and all other models collapse into one "+N" bubble per level. Its children stay inside it as submodels. The tree highlights and expands the same model (shared selection, DD-007) | R-008, R-009, R-010, R-016 |
| I-3 | While a model is focused | Its boundaries and every relationship line among its entities stay drawn. Lines to entities in a linked model run to that model's small bubble | R-011, R-012 |
| I-4 | Click an entity | The entity is outlined and the detail card lists its properties (name, with the type in grey) and its relationships in words ("Order Store — fulfilled by → Shipment"). For an entity with no class the card says "No properties recorded yet" | R-013, R-014 |
| I-5 | Click a line between entities in **different** boundaries | The line thickens and **both** containing boundaries get a bold coloured outline; nothing else is highlighted. For a line to a linked model, that model's bubble is outlined and the card names its boundary | R-015 |
| I-6 | Click a line between entities in the **same** boundary | The line thickens; no boundary is highlighted, and the card says both entities share that boundary | R-015 |
| I-7 | Ghost chip | A dashed chip for a related class that has no entity on the map. Clicking it shows a card saying which entity it relates to and that the class has no entity yet. A ghost line never highlights a boundary | DD-003, T06 |
| I-8 | Click a "+N others" bubble or a level tab | Go to that level's overview | R-016 |
| I-9 | Click empty space, or press Esc | Clear the entity or line selection. A second Esc returns to the overview of the focused model's level | R-018 |

Every state can be reached from any other in one or two clicks, and no action leads to a dead end (R-016, R-018).

## Visual Style

- **Background** `#F5F7FF`. **Model bubbles** are white, with a soft shadow and a `#8E9BFF` outline; the focused bubble has a thicker outline.
- **Boundaries** use a cycling pastel palette (pink `#FFD9E4`, mint `#CCF3E4`, sky `#D9E6FF`, butter `#FFF1C4`, lilac `#E9DDFF`, peach `#FFE3C7`), each with a darker stroke in the same hue. A boundary highlighted for a cross-boundary line gets a 4 px stroke in `#FF6B8B`.
- **Entities** are rounded pills in white with a hue-matched border and bold 12 px labels. At small bubble sizes they become dots without labels.
- **Submodels** are small bubbles with a level badge. **Ghost chips** have a dashed grey border and grey italic text.
- **Lines** are solid grey `#7A85B8` arcs. A selected line is 4 px in `#FF6B8B`. Ghost lines are dashed.
- **Type**: rounded system font (`ui-rounded`, then `system-ui`), bold for names.
- **Motion**: positions and sizes move with a damped spring (about 0.7 s, slight overshoot). All else is instant. The spring is the only game-like effect (owner decision).

## Deliberately Hidden Technical Detail (R-019)

The map shows names, boundaries, properties and relationships. It does **not** show:

| Hidden | Why |
|---|---|
| Actor, boundary-stereotype and control participants as shapes (DD-002) | Only business entities and models are meaningful on the map; each boundary's card says how many other participants it holds |
| Stereotype names (`actor`, `control`, …), participant aliases, node keys and IDs | Modelling vocabulary, not business meaning |
| Messages and their order from the sequence diagrams | The map is about structure, not step-by-step flow |
| Relationship kinds as UML notation (diamonds, triangles) and cardinalities | Too technical for the intended audience; the relationship's label in words carries the meaning |
| Class operations and attribute visibility markers (`+`, `-`) | Implementation detail. Private attributes are listed like any other |
| File paths, Mermaid colours, schema versions and build warnings | Maintainer information; it belongs in the builder's output and the maintainer guide (T16) |

Types of properties are shown, small and grey, because they help tell properties apart, for example `status` (an Order Status) versus `notes` (text).

## Accessibility and Ease

- Every clickable shape has a visible label or tooltip, and the cursor changes over clickable items.
- The colour of a highlighted boundary is backed up by stroke width, so the highlight works without colour.
- The text in the detail card is selectable, and the card closes with Esc.

## Walkthrough Plan (M3)

The project owner tries each interaction on the mockup (I-1 to I-9 above, plus I-10: the tree and the view share one selection). Each is recorded in [map-design-feedback.md](map-design-feedback.md) with a decision: keep, change, or drop. Then R-017, R-018 and R-019 are each judged pass or fail on the mockup (DD-009).
