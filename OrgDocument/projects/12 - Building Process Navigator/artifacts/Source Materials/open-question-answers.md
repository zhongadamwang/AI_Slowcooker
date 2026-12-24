# Process Navigator — Owner's Answers to the Open Questions

**Project**: PRJ-12 Building Process Navigator
**From**: Project owner, in conversation
**Date**: 2026-12-24
**Status**: Original source; kept unchanged. Requirements derived from it are in [requirements.md](../Analysis/requirements.md) (R-011 revised, R-015 to R-021).

The owner chose one option for each question; the option's text is quoted as it was offered.

| Question | Owner's choice |
|---|---|
| OQ-1: How should the four stereotypes map to figures? | **Stereotype plus role.** One figure per stereotype, with actors split in two: a person (Developer) gets a person figure; the parent process calling down (Domain Analysis) gets a team or office figure. Boundary = a front desk or device (AI Assistant), control = a worker (a skill), entity = an object or document. |
| OQ-2: What is one scenario that the navigator plays? | **One collaboration diagram.** Each model's collaboration.md is one scene, played message by message. Stepping into a decomposed control plays its sub-model's scene, and stepping back returns to the parent. |
| OQ-3: Besides animation, which ways of showing the process should the navigator offer? | **Step through.** Next/back controls: one message per step, with the moving item and a caption. The audience sets the pace; works for presenting. (Storyboard, Trace an item and Timeline lanes were offered and not chosen.) |
| OQ-4: Where do the figures and icons come from? | **SVG drawn for the project.** A small set of flat, game-style SVG figures and item icons, built into the page. One consistent style, works offline, no licensing questions, and easy to extend. |
| OQ-5: Where does the navigator run, and who is it for? | **One HTML page, for stakeholders.** A self-contained page like the org model map: open it in a browser, no server. Aimed at people who don't read sequence diagrams: stakeholders, newcomers, reviewers. |
| OQ-6: What separates the navigator from the org model map? | **Map = overview, navigator = story.** The map stays the structural overview of every model. The navigator plays one process level as a scene. They link both ways. |
| OQ-7: How is an input or deliverable recognised in the diagrams? | **Entity messages are the items.** "Read X" to an entity = an input coming from X; "Write X" = a deliverable going into X. Replies (-->>) carry what the steps before them wrote. Each item is drawn with its entity's icon. The models don't change. |
| R-011 names processes 01, 02 and 03. Should the navigator cover more? | **Every process, plus org data.** Every process in hierarchy-index.json, so a new process appears without changes, plus the organization's domain model as the shared items every process uses. |
