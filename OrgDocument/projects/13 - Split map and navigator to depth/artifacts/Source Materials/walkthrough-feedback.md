# Walkthrough Feedback — Owner

**Project**: PRJ-13 Split map and navigator to depth
**From**: Project owner, in conversation, after walking through the per-level pages (T14)
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. Round 1 adds R-034 to R-036 in [requirements.md](../Analysis/requirements.md).

## 1. Feedback (verbatim)

> All things I tried are good. The only thing missing is the relationship lines to external models are missing. We need these relationships show up to assist the understanding of the context. I think the entity latout can be optimized. For example, the 01/01 map file, the entities in "Project Initialization and Tracking " are laid out vertically, the relationship lines are all in the middle and some portions are overlapping. It is hard to click. I am also thinking to change the bubble to rounded rectangle, this will improve the utilization of screen estate. Entity uses rectangle.

## 2. How it was applied (2026-12-25)

- **Relationship lines to other models**: an entity drawn at a level but declared in another diagram used to keep only the relationships whose other end was on the same level (a design choice in T01 to keep master data from filling the map with lines). Every relationship of a drawn entity is now kept; its far end is drawn as that model's ring. On 01/01, seven relationships came back, among them Project Record to AI Agent Skill, Domain Concepts and Requirements Set, and Task Breakdown to Effort Estimate and Project Schedule (Planning).
- **Entity layout**: the entities and icons of a box are placed in a grid chosen so that lines between them are short and do not run through another item or cross each other. On 01/01, the four entities of Project Initialization and Tracking now form a 2×2 grid instead of a column. Each entity is drawn towards the rings its lines go to; each ring sits on the side, and at the height, of the entities its lines start from. Lines end at the edges of entities and rings, not their centres.
- **Shapes**: models are rounded rectangles: the focused model fills the view, rings are small rounded rectangles holding their names, sub-model icons and planned placeholders are small rounded rectangles. Entities are rectangles.

## 3. Round 2 (verbatim)

> I started from root, all looks good. However, if I start from any sub folder, the page is not loaded properly

Asked how the page was opened and what it showed: double-clicked the file; a blank or empty map.

**Applied (2026-12-25)**: the cause is Safari's rule for pages opened from `file://` (only files in the page's own folder and below may load; level pages load `shared/` from above). Of the three options offered (self-contained level pages, level pages forwarding to the root page, documenting the limit), the owner chose "3": document it. See [T14](../../tasks/T14-owner-walkthrough.md).
