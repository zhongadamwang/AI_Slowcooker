# Goals Analysis

## Business Goal
Let people browse the organization's processes from any level without the cost of rebuilding everything: each model level has its own map and navigator, kept in a Model navigation folder that mirrors the model hierarchy and links to its parent and children, and a change to one model rebuilds only the pages it affects.

## Success Criteria
- SC-001: Every model folder, and the organization level, has its own map and navigator in OrgDocument/Model navigation, in a folder tree that mirrors the model hierarchy; each shows only its level: the model in full and its sub-models as boxes that link down. *(Ref: R-004, R-005, R-006, R-007, R-016, R-017, R-028, R-029)*
- SC-002: From any page the viewer reaches the parent and child levels' pages, every ancestor through the breadcrumb trail, and the same level's other page (map or navigator); each model folder's main.md and the orgModel's hierarchy index link to their pages. *(Ref: R-008, R-009, R-010, R-011, R-013, R-014, R-015, R-023, R-031, R-032, R-033)*
- SC-003: In the navigator, stepping inside a decomposed control opens the child level's page, and going back (the page's Back or the browser's) returns to the parent page at the step left. *(Ref: R-012, R-021, R-022)*
- SC-004: After a change to one model, the build rewrites only the pages whose inputs changed (that model's, plus its parent's or descendants' when names or sub-models change); measured against a full rebuild on build time at scale, version-control change size and assisted refresh time. *(Ref: R-002, R-003, R-024, R-025, R-026)*
- SC-005: Building the pages writes nothing into the orgModel; the pages open from file:// and load only the shared files in the Model navigation folder and the organization's figure set and settings. *(Ref: R-019, R-020, R-028, R-030)*
- SC-006: An entity whose class is defined at another level appears on the map where it is used, with its properties, and links to its home, without the page being rebuilt when only the home changes. *(Ref: R-027)*
- SC-007: A walkthrough with the owner confirms that moving between levels feels smooth and that any level can be opened to start browsing. *(Ref: R-012, R-013, R-014)*

## Key Performance Indicators
- Pages rewritten after a change to one leaf model: target Only that model's map and navigator (2 files), unless its name or sub-models changed; Measured in T13 on this orgModel and on a generated large one. *(Ref: R-002, R-024)*
- Build time after a change to one model, large organization: target Rises with the pages affected, not with the number of models; baseline is today's full build, recorded in T13; Measured in T13. *(Ref: R-003, R-026)*
- Size of the version-control change after a small model change: target Smaller than today's rewrite of both root pages (148 KB + 238 KB); recorded in T13; Measured in T13. *(Ref: R-026)*
- Assisted refresh time: target The update workflow runs one build command and reports the pages it rewrote; compared with today's refresh in T13; Measured in T13. *(Ref: R-026)*

### Measured (T13, [rebuild-cost.md](../Testing/rebuild-cost.md))
- Pages rewritten after one leaf change: only that level's `level-data.js` (and the build state); its page files are unchanged. Met.
- Build time at scale: 0.07, 0.11, 0.29 s for 14, 400 and 1,210 models, against 0.10, 0.32, 0.99 s for the single pages; 3.4× faster at 1,210 models. It still grows, much more slowly: input files are hashed, and the changed process is rebuilt in memory. Mostly met.
- Version-control change after a small model change: about 3 KB at every size, against 0.5, 6.1 and 19.4 MB. Met.
- Assisted refresh: one command instead of two, about half the output to read. Met.

## Constraints
- The page builders never write into the orgModel; pages go to OrgDocument/Model navigation, which mirrors the model folders. *(Ref: R-028, R-029)*
- Pages open from file://, with no server and nothing loaded from the network. *(Ref: R-019, R-020)*
- The organization-level pages keep the names org-model-map.html and process-navigator.html. *(Ref: R-018)*
- The figure set and verb settings stay in the orgModel as the organization's inputs. *(Ref: R-030)*
- The skills stay organization-generic and do not refer to this project; this organization's pages are built from its own model. *(Ref: R-028)*

## Assumptions
- The map and navigator of the same level keep linking to each other, as the current pages do (R-015 is inferred and awaits confirmation in the walkthrough). *(Ref: R-015)*
- Models are renamed rarely, so rebuilding descendants for the full breadcrumb trail stays cheap. *(Ref: R-023)*
- Model folders keep their number-only names, so a page's place in Model navigation and the link from a model's main.md follow from the folder path alone. *(Ref: R-029, R-032)*
- Records of closed projects keep their links to the old root pages as history. *(Ref: R-018)*

## Open Questions
- None: OQ-1 to OQ-8 are answered, and the remaining design choices are made with the owner in T01.

---
**Traceability:** Extracted from requirements: R-001 to R-033
**Generated:** 2026-12-25T00:00:00Z
