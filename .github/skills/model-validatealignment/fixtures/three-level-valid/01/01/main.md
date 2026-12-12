# 01 - Child Software Boundary

**Level**: 1
**Breadcrumb**: [Root Boundary](../main.md) › Child Software Boundary

## System Boundary

- **Boundary ID**: `BND-CHILD-SW`
- **Boundary Type**: `software`
- **Rationale**: This is the dispatch-and-scheduling software system that the root boundary's field staff use once a ServiceRequest is accepted. It has its own UI.
- **Hierarchy Path**: `01/01/`
- **Parent Boundary ID**: `BND-ROOT`
- **Corresponds To Participant**: `DispatchSystem` (control-type, decomposed per HV-1 in the root boundary's `01/collaboration.md`)

## Sub-Processes

| Boundary | Type | Path |
|---|---|---|
| Grandchild Boundary | software | [01/main.md](01/main.md) |
