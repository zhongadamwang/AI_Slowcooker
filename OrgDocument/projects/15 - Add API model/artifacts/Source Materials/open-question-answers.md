# Open Question Answers

**Project**: PRJ-15 Add API model
**From**: Project owner, in conversation
**Date**: 2026-12-26
**Status**: Original source; kept unchanged.

| ID | Question | Owner's answer |
|---|---|---|
| OQ-1 | Where should a boundary's API model live, and in what form? | **api-model.md/.json**: its own files beside ui-model.md/.json in the boundary folder, a readable page plus data the checks read |
| OQ-2 | Which interfaces should get an API model? | **Offered, system actors**: only APIs a boundary offers, when its use-case model has external-system or automated actors |
| OQ-3 | How much detail should each operation carry? | **Data and errors**: use case, entities read and changed, request and response data in domain terms, and the errors it can return |
| OQ-4 | How strict should the checks be? | **Alignment errors**: part of edps-model-validatealignment, like the UI model; a mismatch with messages, use cases or entities fails the alignment round |
| OQ-5a | How should API models be produced? | **New skill**: a new edps-api-generatemodel beside edps-ui-generatemodel, run after the use-case model; the UI skill stays as it is |
| OQ-5b | No boundary in this orgModel offers an API. How should the project prove the model? | **Worked example**: an API-only boundary in the skills' three-level worked example and fixtures, generic and not part of this orgModel |
