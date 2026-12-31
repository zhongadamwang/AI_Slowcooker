# Worked Example: API-Only Boundary

One complete boundary, used only by another system, with every model the alignment round reads.

| File | What it shows |
|---|---|
| [`01/main.md`](01/main.md) | `BND-STATUS-API`, declared `software` |
| [`01/domain-model.md`](01/domain-model.md) | ServiceRequest (E-030), Customer (E-031), Technician (E-032) |
| [`01/collaboration.md`](01/collaboration.md) | Customer CRM sends two messages into the entry participant "Status API" |
| [`01/use-case-model.json`](01/use-case-model.json) / [`.md`](01/use-case-model.md) | One actor, Customer CRM (`external-system`, `automated`); UC-001 and UC-002 with their scripts |
| [`01/ui-model.json`](01/ui-model.json) / [`.md`](01/ui-model.md) | No entries, with a `generation_note`: no person uses the boundary |
| [`01/api-model.json`](01/api-model.json) / [`.md`](01/api-model.md) | OP-001 *Report a service request* and OP-002 *Get the request status*, each answering one message |
| [`01/rules.json`](01/rules.json) / [`.md`](01/rules.md) | BR-001 and BR-002, the boundary's two rules, which UC-001's script and OP-001's errors cite |

## How each operation was derived

| Message in collaboration.md | Operation | Use case (script step) | Reads | Changes | Errors (exception paths) |
|---|---|---|---|---|---|
| Report a service request | OP-001 | UC-001, steps 1–4 | Customer | ServiceRequest | UNKNOWN_CUSTOMER, DESCRIPTION_REQUIRED |
| Get the request status | OP-002 | UC-002, steps 1–4 | ServiceRequest, Technician | — | UNKNOWN_REQUEST |

The replies (`-->>`) and the messages inside the box are not operations. `api-model.md` was written by `scripts/api_model.py --render`.

## Rules and their citations

| Rule | Statement | Cited by |
|---|---|---|
| BR-001 | A service request is recorded only for a customer the service already knows. | UC-001's precondition and its *Unknown customer* path; OP-001's error UNKNOWN_CUSTOMER |
| BR-002 | A service request is not recorded without a description of the problem. | UC-001's *Empty description* path; OP-001's error DESCRIPTION_REQUIRED |

The rules' sources name an illustrative project, PRJ-80, and its requirement R-801; they are trace references and are not needed to read the rules. `rules.md` was written by `edps-rules-extract`'s `rules_model.py --render`, and the domain model's Business Rules section points to it.

## Check it

```bash
python3 .github/skills/edps-api-generatemodel/scripts/api_model.py --check .github/skills/edps-api-generatemodel/examples/api-only-boundary/01/api-model.json
python3 .github/skills/edps-model-validatealignment/scripts/validate_alignment.py --round-id EXAMPLE \
    --scope .github/skills/edps-api-generatemodel/examples/api-only-boundary/01
python3 .github/skills/edps-rules-extract/scripts/check_rules.py .github/skills/edps-api-generatemodel/examples/api-only-boundary
```

They report the model valid, the round `PASS` and the rules with no findings.
