# Org Model Map — Mockup Walkthrough Feedback (M3)

**Project**: PRJ-08
**Task**: T08
**Mockup**: [mockup/org-model-map-mockup.html](mockup/org-model-map-mockup.html)
**Design notes**: [map-design.md](map-design.md)
**Walkthrough date**: 2026-12-11 (rounds 1 and 2)
**Answers as received**: [map-design-feedback-answered.md](../Source%20Materials/map-design-feedback-answered.md)
**Reviewer**: Project owner

## How to Use This Log

Open the mockup in a browser and try each interaction below. For each one, record what you noticed and a decision:

- **Keep**: build it as shown.
- **Change**: build it with the change described.
- **Drop**: do not build it.

An item marked Change or Drop is carried into T09–T13. If it changes a requirement, it is also recorded through `change-management`.

## Interactions

| # | Interaction | Try this | Feedback | Decision |
|---|---|---|---|---|
| I-1 | Level 0 overview | Open the page | Level 0 should be the root and only one node contains the nodes of submodels. The current Level 0 actual should be Level 1, even the two nodes doesn't have any relationships being defined. It just like how the current level one behaves. | Change |
| I-2 | Focus a model; related models shrink to the ring and the rest collapse into "+N" | Click Order Fulfilment, then its submodel Warehouse | 1. The shrinked model ring shoud show the model name instead of "+N"<br />2. The sibling models should show up and each sibling model has its own rig. If there is a relationship between current model entity and the entity in the sibling model, one line should show with all relationship description available.<br />3. If there is a relationship between current model entity and the entity in a higher level model or its submodel, the highest level model show up as a ring,  one line should show with all relationship description available.<br />4. Other models should not show up<br />5. OrderFulfilment model is the correct way to show. Above feedback can refer this implementation. | Change |
| I-3 | Boundaries and lines stay visible | Look at a focused model | Good | Keep |
| I-4 | Entity properties | Click Order Store | Good | Keep |
| I-5 | Cross-boundary line highlights both boundaries | Click the Order Store → Shipment line; then, in Warehouse, the Parcel → Shipment line | Good | Keep |
| I-6 | Same-boundary line highlights none | In Warehouse, click Stock Item → Storage Bin | Good | Keep |
| I-7 | Ghost class chips | In Order Fulfilment, click the dashed Customer chip | Good | Keep |
| I-8 | "+N others" bubble and level tabs | Click a "+N" bubble, then the Level 2 tab | In I-2 feedback, the bubble label needs to change. The beharvior is good | Keep |
| I-9 | Clear and go back | Press Esc once, then again | Good | Keep |
| I-10 | Shared selection with the tree | Click Escalations in the tree | Good | Keep |

## Overall Feel (DD-009)

| Check | Question | Pass / Fail | Notes |
|---|---|---|---|
| R-017 | Does exploring feel engaging, with the springy zoom as the only game-like touch? | Pass | |
| R-018 | Could a newcomer use it without help? | Pass | |
| R-019 | Is any technical detail showing that should be hidden, or hidden that should show? See [map-design.md](map-design.md#deliberately-hidden-technical-detail-r-019) | Fail | Not related model bubbles should not show |
| Look | Does the bright, rounded style work? | Pass | Submodel |

## Clarifications (2026-12-11)

| Question | Owner's answer |
|---|---|
| I-2.3: which model shows when an entity relates to another branch? | The branch just below the closest common ancestor (for Pricing ↔ Parcel, the Warehouse ring) |
| Does the parent always show? | Yes, always |
| Name of the new Level 0 model | Organisation |
| The note "Submodel" on the Look row | Stray note; no change needed |

## Other Comments

None.

## Outcome

**Round 1 (2026-12-11).** Every item has a decision: eight Keep, two Change (I-1, I-2). R-017, R-018 and Look pass; R-019 fails because unrelated model bubbles were shown.

The two changes are recorded as DD-010 and DD-011 in [design-decisions.md](../Analysis/design-decisions.md) and as [SCOPE-CHG-001](../Changes/2026-12-11-SCOPE-CHG-001-map-levels-and-focus-view.md). The map data format moved to 2.0, and the mockup and [design notes](map-design.md) were revised.

**Round 2 (2026-12-11).** I-1 Keep, I-2 Keep, R-019 Pass on the revised mockup. Every item now has a decision and every overall check passes, so **M3 "Map design approved" is reached**.

Not raised in round 2, so kept as built: a line to an entity in a deeper submodel points to the submodel drawn inside the focused model (DD-011), not to a separate ring.

| # | What changed | Round 2 decision |
|---|---|---|
| I-1 | Opens on one Organisation bubble holding the processes | Keep |
| I-2 | Named rings for parent, siblings and related branches only; one line per entity and target, listing all its relationships | Keep |
| R-019 | No bubbles for unrelated models | Pass |
