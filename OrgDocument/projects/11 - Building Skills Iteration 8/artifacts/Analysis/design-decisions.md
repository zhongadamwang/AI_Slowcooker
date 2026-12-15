# Design Decisions — PRJ-11

| ID | Date | Decision | Why | Requirements | Task |
|---|---|---|---|---|---|
| DD-001 | 2026-12-14 | Schema 1.4 pairs each disposition with the existing node status: `decomposed` ↔ `decomposed`, `planned` ↔ `available`, `leaf-by-decision` and `out-of-scope` ↔ `leaf`. A control with status `available` and no `disposition` means "no disposition recorded". | Keeps the status enum unchanged, so 1.3 readers such as the org model map keep working; R-004 asks for `available` to stay and to mean "no disposition recorded" when read without a disposition. | R-002, R-004, R-037, R-038 | T01 |
| DD-002 | 2026-12-14 | Class ownership is stored in a new top-level `domain_classes` map keyed by `domain-model.md` path (each entry a class name and its owning participant), and carry-down exclusions as `carry_down_exclusions` on the decomposed control node. | Business classes are not participants, so they cannot be nodes; keying by model path mirrors `box_boundaries`. Putting exclusions on the parent control keeps them next to the decomposition they qualify (HE-3). | R-012, R-013, R-015, R-025 | T01 |
| DD-003 | 2026-12-14 | `domain_class` stays a single string; a list is rejected by the validator. | Decision 4 in SKILL-REQ-001: diagrams list individual entities. | R-011, R-047, R-048 | T01 |
