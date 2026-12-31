# Use-Case Model — Service Status API (BND-STATUS-API)

**Boundary**: Service Status API (`BND-STATUS-API`, software, level 0)

## Actors

| ID | Actor | Kind | Interaction |
|---|---|---|---|
| A-001 | Customer CRM | external-system | automated |

The only actor is another system: no person uses this boundary, so it needs an API model and no screens.

## Use Cases

| ID | Use case | Actor | Script |
|---|---|---|---|
| UC-001 | Report Service Request | Customer CRM (A-001) | [UC-001](use-case-scripts/UC-001.md) |
| UC-002 | Follow Request Status | Customer CRM (A-001) | [UC-002](use-case-scripts/UC-002.md) |

## Changelog
- v1.0 (2026-12-26): Initial generation
