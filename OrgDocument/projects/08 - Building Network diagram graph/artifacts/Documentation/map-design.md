# Org Model Map — Interaction and Visual Design

**Project**: PRJ-08
**Task**: T08
**Status**: Revised after M3 walkthrough round 1; ready for round 2
**Last Updated**: 2026-12-11
**Mockup**: [mockup/org-model-map-mockup.html](mockup/org-model-map-mockup.html). Open it in a browser; it needs no server. The sample data is also at [../Sample Data/sample-map-data.json](../Sample%20Data/sample-map-data.json).

## Owner Decisions (2026-12-10)

| Topic | Decision |
|---|---|
| Relationships with an entity at only one end | **Ghost class chips**: a small dashed chip named after the class, just outside the entity's boundary, joined by a dashed line |
| Game-like touches | **Springy zoom transitions** only. Hover glow, an exploration meter and a breadcrumb trail were offered and not adopted |
| Look | **Bright and rounded**: soft pastel boundaries, round bubbles, bold labels, light background |
| Mockup data | **Rich sample data**: an invented organisation with three processes, three levels and every kind of line |

These sit on top of the T01 decisions: shared selection (DD-007), a single HTML file (DD-008) and owner sign-off as the quality check (DD-009).

## Changes After Walkthrough Round 1 (2026-12-11)

From the owner's feedback ([map-design-feedback.md](map-design-feedback.md)), recorded as [SCOPE-CHG-001](../Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md):

| Decision | Design |
|---|---|
| DD-010 (I-1) | One **Organisation** model at Level 0 holds every process. Processes are Level 1 and submodels go deeper. The page opens on the Organisation bubble |
| DD-011 (I-2, R-019) | A focused model is surrounded only by named rings: its parent (always), its siblings (always), and the related branches. No "+N" bubble, no other models. One line per entity and target; its card lists every relationship it stands for |

## Layout

```
Org Model Map                                         [Level 0] [1] [2] [3]

MODEL TREE              RELATIONSHIP VIEW (Pricing focused)

▾ L0 Organisation                       (Order Handling)      <- parent
  ▾ L1 Order Fulfilment                        o
    ▾ L2 Order Handling        .---------- Pricing ----------.
        L3 Pricing             |  +-- Price Rules -------+   |
      L2 Warehouse  (Order  o--------(Price Rules)       |   |     (Warehouse)
  ▸ L1 Customer     Fulfilment)|  |       (Discount)---------------o
  L1 Finance        ancestor   |  +----------------------+   |     branch
                               '-----------------------------'
                                            +-- Discount <-> Warehouse --+
                                            | Discount - gives free      |
                                            | shipping on -> Parcel      |
                                            +----------------------------+
```

- **Model tree (left, R-001, R-002, R-007)**: Organisation at the top, the processes beneath it, and submodels indented beneath their parent. Each row has a level badge (`L0`, `L1`, …) and the number of business entities. Clicking a row focuses that model.
- **Relationship view (right, R-003 to R-006)**: model bubbles. Inside a bubble are its box boundaries (pastel rounded rectangles), the business entities in each boundary (pills), its submodels (small bubbles, inside the boundary that holds them) and the relationship lines between entities.
- **Level tabs (top right)**: show an overview of every model at that level side by side. Level 0 has only the Organisation model, so its tab focuses it. This is how a user browses a level without choosing a model first.
- **Detail card (bottom right of the view)**: appears when an entity or a line is selected.

## Interactions

| # | User action | What happens | Requirement |
|---|---|---|---|
| I-1 | Open the page | The Organisation model (Level 0) is focused: one large bubble with every process inside it as a submodel (DD-010) | R-001, R-002, R-003 |
| I-2 | Click a model bubble, a submodel, a tree row, or a ring | That model springs to the centre and grows; its children stay inside it as submodels. Around it, as small rings labelled with their names (DD-011): its **parent** (always, at the top), its **siblings** (always), and for each relationship from one of its entities into another branch, the **branch just below the two models' closest common ancestor**, or the ancestor itself when the other entity is in it. No other model is shown. The tree highlights and expands the same model (shared selection, DD-007) | R-008, R-009, R-010, R-016, R-019 |
| I-3 | While a model is focused | Its boundaries and its entities' relationship lines stay drawn. A line to an entity in another model runs to that model's ring, or to the submodel drawn inside when the entity is in a descendant. There is **one line per entity and target**: its thickness grows with the number of relationships, and its card lists each one in words | R-011, R-012 |
| I-4 | Click an entity | The entity is outlined and the detail card lists its properties (name, with the type in grey) and its relationships in words ("Order Store — fulfilled by → Shipment"). For an entity with no class the card says "No properties recorded yet" | R-013, R-014 |
| I-5 | Click a line between entities in **different** boundaries | The line thickens and **both** containing boundaries get a bold coloured outline; nothing else is highlighted. For a line to a ring, the ring is outlined and the card names the other boundary and its model | R-015 |
| I-6 | Click a line between entities in the **same** boundary | The line thickens; no boundary is highlighted, and the card says both entities share that boundary | R-015 |
| I-7 | Ghost chip | A dashed chip for a related class that has no entity on the map. Clicking it shows a card saying which entity it relates to and that the class has no entity yet. A ghost line never highlights a boundary | DD-003, T06 |
| I-8 | Click a level tab | Go to that level's overview (Level 0 focuses Organisation) | R-016 |
| I-9 | Click empty space, or press Esc | Clear the entity or line selection. A second Esc returns to the overview of the focused model's level | R-018 |
| I-10 | Click a tree row | The tree and the relationship view share one selection (DD-007) | R-008 |

Every state can be reached from any other in one or two clicks, and no action leads to a dead end (R-016, R-018).

## Visual Style

- **Background** `#F5F7FF`. **Model bubbles** are white, with a soft shadow and a `#8E9BFF` outline; the focused bubble has a thicker outline.
- **Boundaries** use a cycling pastel palette (pink `#FFD9E4`, mint `#CCF3E4`, sky `#D9E6FF`, butter `#FFF1C4`, lilac `#E9DDFF`, peach `#FFE3C7`), each with a darker stroke in the same hue. A boundary highlighted for a cross-boundary line gets a 4 px stroke in `#FF6B8B`.
- **Entities** are rounded pills in white with a hue-matched border and bold 12 px labels. At small bubble sizes they become dots without labels.
- **Submodels** are small bubbles with a level badge. **Rings** around the focused model are small white bubbles showing a miniature of the model, with its name underneath. **Ghost chips** have a dashed grey border and grey italic text.
- **Lines** are solid grey `#7A85B8` arcs. A selected line is 4 px in `#FF6B8B`. Ghost lines are dashed.
- **Type**: rounded system font (`ui-rounded`, then `system-ui`), bold for names.
- **Motion**: positions and sizes move with a damped spring (about 0.7 s, slight overshoot). All else is instant. The spring is the only game-like effect (owner decision).

## Deliberately Hidden Technical Detail (R-019)

The map shows names, boundaries, properties and relationships. It does **not** show:

| Hidden | Why |
|---|---|
| Models that are not related to the focused one (DD-011, walkthrough round 1) | They added clutter and no meaning; the tree and level tabs reach every model |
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

**Round 2**: the owner re-checks I-1, I-2 and R-019 on the revised mockup (see the round 2 table in the feedback log).

**Round 1** (held 2026-12-11): the project owner tried each interaction on the mockup (I-1 to I-9 above, plus I-10: the tree and the view share one selection). Each was recorded in [map-design-feedback.md](map-design-feedback.md) with a decision: keep, change, or drop. Then R-017, R-018 and R-019 were each judged pass or fail on the mockup (DD-009).
