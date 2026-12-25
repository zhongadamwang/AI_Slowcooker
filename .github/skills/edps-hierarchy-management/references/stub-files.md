# Stub File Specification

When `edps-hierarchy-management` creates a new sub-process folder, it writes **stub files only** — minimal-content placeholders that are syntactically valid Markdown and Mermaid but contain no generated process knowledge. Stub files pass `edps-hierarchy-validation` rule HN-2 (Required Files Present) immediately after creation.

Full content generation is exclusively the responsibility of `edps-documentation-automation`. Once `edps-documentation-automation` has run, it replaces these stubs with content-complete documents.

**Naming**: the folder is named by its number only (`[NN]`, see [folder-naming.md](folder-naming.md)). `[NN]` below is that number, `[Model Name]` is `[Participant Label] Boundary`, `[ParticipantId]` is the participant's alias, and `[path]` is the folder's number path from the process root (for example `01/02`).

**Machine-detectable stub marker**: Every stub file contains the exact substring `[TO BE GENERATED - invoke edps-documentation-automation]`. The Content Guard in `edps-documentation-automation` uses this substring to distinguish stubs from generated files.

### `main.md` Stub

```markdown
# [NN] - [Model Name]

**Level**: [N+1]  
**Parent Process**: [[ParentProcessName]](../main.md)  
**Status**: Draft

**Browse**: [Map]([../ per navigation.md §7e]Model%20navigation/[path]/org-model-map.html) · [Navigator]([../ per navigation.md §7e]Model%20navigation/[path]/process-navigator.html)

## System Boundary

- **Boundary ID**: `BND-[path with "/" replaced by "-"]-[ParticipantId]` (e.g. `BND-01-02-OrderManagement`)
- **Boundary Type**: `unknown` — **[ACTION REQUIRED]** confirm whether this boundary is `software` or `non-software`, then replace this line. See the [cross-model alignment contract](../edps-model-validatealignment/references/cross-model-alignment-contract.md) Section 2.1.
- **Hierarchy Path**: `[path]` (number path from the process root, e.g. `01/02`)
- **Parent Boundary ID**: `[parent's Boundary ID, or "none" at hierarchy root]`
- **Corresponds To Participant**: `[ParticipantId]` (control-type, decomposed per HV-1 in parent's collaboration.md)

## Navigation

**Breadcrumb**: [TO BE GENERATED - invoke edps-documentation-automation]

**Parent Process**: [[ParentProcessName]](../main.md)

**Sub-Processes**: [TO BE GENERATED - invoke edps-documentation-automation]

## Overview

[TO BE GENERATED - invoke edps-documentation-automation]

## Collaboration Diagram

See [collaboration.md](collaboration.md)

## Process Flow

See [process.md](process.md)

## Domain Model

See [domain-model.md](domain-model.md)

## Sub-Processes

[TO BE GENERATED - invoke edps-documentation-automation]
```

### `process.md` Stub

```markdown
<!-- Identifier: P-[NN] -->

# [NN] - [Model Name] — Process Flow

**Hierarchy Level**: [N+1]

[TO BE GENERATED - invoke edps-documentation-automation]
```

### `collaboration.md` Stub

```markdown
# [NN] - [Model Name] — Level [N+1]

**Parent Process**: [[ParentProcessName]](../collaboration.md)  
**Hierarchy Level**: [N+1]  
**Decomposed From**: `[ParticipantId]` ([parent's number path and name, e.g. "01 - Order Process"])  
**Diagram Status**: [TO BE GENERATED - invoke edps-documentation-automation]

```mermaid
sequenceDiagram
    %% TO BE GENERATED — invoke edps-documentation-automation to populate this diagram
```

**Source Requirements**: [TBD]
```

### `domain-model.md` Stub

```markdown
<!-- Identifier: D-[NN] -->

# [NN] - [Model Name] — Domain Model

**Hierarchy Level**: [N+1]  
**Diagram Status**: [TO BE GENERATED - invoke edps-documentation-automation]

```mermaid
classDiagram
    %% TO BE GENERATED — invoke edps-documentation-automation to populate this diagram
```
```
