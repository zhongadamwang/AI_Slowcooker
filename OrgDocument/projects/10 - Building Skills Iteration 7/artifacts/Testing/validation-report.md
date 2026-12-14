# Validation Report — PRJ-10 Whole-Tree Checks (T09)

**Date**: 2026-12-13  
**Scope**: `OrgDocument/orgModel` (models 01, 02 and 03)  
**Result**: All checks pass; one VR-1 exception accepted by the owner (SKILL-CHG-002, option A)

## Summary

| Check | Requirement | Result | Detail |
|---|---|---|---|
| Hierarchy validation | R-035 | ✅ 0 errors, 0 warnings | [hierarchy-validation-report.md](hierarchy-validation-report.md); HV-2 fixed in 11 children (DD-008) |
| EDPS compliance | R-036 | ✅ 1 accepted exception | [compliance-report.md](compliance-report.md); VR-1 on the GitHub box, option A, [SKILL-CHG-002](../Changes/2026-12-13-SKILL-CHG-002-vr1-external-system-box.md) |
| Metadata and index | R-037 | ✅ | `build_metadata.py --index OrgDocument/orgModel`: no INVALID or OLD-NAMING model; 01, 02, 03 UNCHANGED after the last build; schema 1.3 valid for all three |
| Org model map | R-038, R-039 | ✅ | `build_map_page.py --refresh`: 15 models on 4 levels, 14 boundaries, 50 entities (50 with a class), 82 relationships, **0 warnings** |
| Cross-model relationships | R-040 | ✅ | 31 relationships join entities in different models (32 cross a boundary); 19 single-ended |
| Links | R-034 | ✅ | 0 broken links in `OrgDocument/orgModel` and PRJ-10 (scope per DD-007) |
| Skill lint | R-003 | ✅ | `run_gate.py --lint`: 43/43 |
| Integration suite | R-004 | ✅ | `run_suite.py`: 102/102 |
| Skill obstacles | R-042 | Recorded | SKILL-CHG-001 (implemented in T03/T04); SKILL-CHG-002 (approved, option A; skill change deferred) |

## Fixes Made in T09

- **HV-2**, 11 children of model 01: parent skill group added as the actor outside the box ([DD-008](../Analysis/design-decisions.md)).
- **EP-1**, model 02: its pointer collaboration.md now cites its requirements.
- **EP-3**, models 01 and 03: `**Status**: Active` added to main.md.

## Map Contents

| Model | Entities |
|---|---|
| 01 EDPS Skill Development Process (and its 11 children) | 45 |
| 03 Org Model Maintenance and Viewing | 5 |
| 02 UI Prototype Skill Development Process | 0 — a pointer; its UI model classes stay in its domain model (DD-001) |

The map page is saved at [`OrgDocument/orgModel/org-model-map.html`](../../../../orgModel/org-model-map.html) (built 2026-12-14 with `--refresh`); rebuild it after any model change.

## Known Gaps Recorded for Later

- **Use-case models** for model 01's 11 software boundaries (`model-validatealignment`), outside PRJ-10's checks ([DD-009](../Analysis/design-decisions.md)).
- **VR-1 and external-system boxes**: clarify the rule in a later skill iteration (SKILL-CHG-002, option A).
- **146 older broken links** elsewhere in `OrgDocument`, in other projects' records ([DD-007](../Analysis/design-decisions.md)).

## Owner Walkthrough (T10)

**Status**: Signed off 2026-12-14  
**Map**: rebuilt 2026-12-13 with `build_map_page.py --refresh` from the committed models

Suggested route through the map:

1. **Top level.** Model 01, EDPS Skill Development Process: do the eight stages describe how work is done here? Models 02 and 03 beside it.
2. **One stage in depth.** Focus Design and Visualization (01/05) and open its three children.
3. **Cross-model links.** Click a line between models (for example Domain Concepts or Org Model) and check its card.
4. **Model 03.** The update-then-map cycle: is this how the org model is kept current?

**Sign-off**: Owner, 2026-12-14: "I sign off on the map, close T10"  
**Changes asked for**: None. The follow-ups already recorded stay as they are: use-case models for model 01's 11 software boundaries (DD-009), VR-1 and external-system boxes (SKILL-CHG-002), and the 146 older broken links (DD-007).
