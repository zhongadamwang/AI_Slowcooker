<!-- Identifier: TCL-03 -->
<!-- Last Updated: 2026-11-26 -->

# Test Case List: Cementing Service Operations

## Test Coverage Overview

These are process-level test references derived from S19. They are planned only; no execution evidence or accepted full-lifecycle baseline is recorded.

| TC ID | Category | Title | Priority | Source Requirement |
|---|---|---|---|---|
| tc-03-001 | Functional | Invitation to bid includes well design and engineering requirements | Medium | R-069 |
| tc-03-002 | Functional | Cementing design, procedure, resource estimate, and proposal are prepared from well information | High | R-070, R-071 |
| tc-03-003 | Functional | Awarded proposal proceeds to approved Program import | High | R-072 |
| tc-03-004 | Functional | Customer scheduling request captures expected date, drilling progress, and updated conditions | Medium | R-073 |
| tc-03-005 | Functional | Call Sheet derives from the approved Program and carries related job information | High | R-074 |
| tc-03-006 | Business rule | Dispatch can adjust quantity but cannot change contract pricing; Sales can change rates | High | R-075 |
| tc-03-007 | Functional | Approved Program revision is applied to the associated Call Sheet | High | R-076, R-077 |
| tc-03-008 | Functional | Program retains ordered operational stages and material requirements | High | R-078 |
| tc-03-009 | Functional | Equipment, personnel, and field supervisor are assigned before job execution | High | R-079 |
| tc-03-010 | Functional | Supervisor creates the job package from the Call Sheet before crew dispatch | High | R-080 |
| tc-03-011 | Exception | Failed piping pressure test requires repair and retest; passing result permits equipment approval | High | R-081 |
| tc-03-012 | Role clarification | Distinguish field-operator HMI procedure confirmation from supervisor package confirmation | High | R-082, R-001, R-002 |
| tc-03-013 | Functional | Field operation follows the ordered procedure and planned targets | High | R-083 |
| tc-03-014 | Operational | Monitor required job observations without treating the approximate one-second cadence as accepted | Medium | R-084 |
| tc-03-015 | Role clarification | Resolve supervisor participation review for a newly detected unit against the existing assignment rule | High | R-085, R-009 |
| tc-03-016 | Functional | Compare actual quantities with planned quantities and document justified changes | High | R-086, R-087 |
| tc-03-017 | Functional | Finalize billing, prepare the post-job report, and send the completed job to the server | High | R-088 |

## Not Yet Testable

- HMI operator confirmation and supervisor package confirmation are not reconciled.
- Additional-unit participation conflicts with the existing deemed-assigned rule.
- Pressure-test thresholds and S19's pressure-safety formula are not approved or modeled.
- Performance cadence, message path, and system interfaces are unmeasured.
- Detailed billing authority and final-quantity correction behavior are not specified.
