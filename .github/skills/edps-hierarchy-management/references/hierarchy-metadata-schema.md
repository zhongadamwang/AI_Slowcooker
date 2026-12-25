# Hierarchy Metadata Schema

## Table of Contents
1. [Schema Overview](#schema-overview)
2. [Top-Level Fields](#top-level-fields)
3. [Node Object](#node-object)
4. [Box Boundaries](#box-boundaries)
5. [Domain Classes and Ownership](#domain-classes-and-ownership) (including exposed classes, 1.5)
6. [Hierarchy Statistics](#hierarchy-statistics)
7. [Example Document](#example-document)
8. [Update Rules](#update-rules)
9. [Version History and Compatibility](#version-history-and-compatibility)

---

## Schema Overview

`hierarchy-metadata.json` tracks the full process decomposition tree rooted at a given process folder. One file lives at the root level; sub-folders may have their own scoped copies.

The current version is **1.5**. It records the classes each model exposes from its sub-domains, following the [entity placement](entity-placement.md) rule, and drops 1.4's carry-down exclusions. Version 1.4 added a decomposition **disposition** for every control, ownership of business classes, and carry-down exclusions (PRJ-11, SKILL-REQ-001). Version 1.3 added box boundaries, entity-to-class links and a documented root convention for readers that draw the model tree, such as the Org Model Map. Every 1.3, 1.4 and 1.5 addition is optional, so a 1.2 or 1.3 file is still a valid 1.5 file (see [Version History and Compatibility](#version-history-and-compatibility)). `scripts/metadata_schema.py` checks a root file against these rules.

### Models and the root (1.3)

The root process is **not** a node. `root_process` is the top model of the tree, and a node with `parent_id: null` is a participant of the root process's own `collaboration.md`, so it is a child of the root.

A reader that needs a tree of *models*, rather than participants, takes:
- `root_process` as the top model, and
- every node with `status: "decomposed"` as a submodel, whose `decomposition_link` is its own collaboration diagram.

The model that a participant node appears in is the decomposed node whose `children` contain it, or `root_process` when `parent_id` is null.

---

## Top-Level Fields

```json
{
  "schema_version": "1.4",
  "root_process": {
    "id": "string — unique process identifier (slug, e.g. 'customer-order-journey')",
    "name": "string — human-readable process name",
    "folder": "string — the process folder's name: its two-digit number, e.g. \"01\"",
    "level": 0
  },
  "generated_at": "ISO8601 timestamp",
  "last_updated": "ISO8601 timestamp",
  "complexity_thresholds": {
    "level_0_max_interactions": 7,
    "level_n_max_interactions": 12,
    "decomposition_candidate_min_interactions": 5,
    "note": "Override any value to customise warning thresholds for this hierarchy."
  },
  "nodes": { },
  "box_boundaries": { },
  "domain_classes": { },
  "hierarchy_statistics": { },
  "performance_baseline": {
    "last_benchmarked": "ISO8601 date — date of most recent T16 benchmark run",
    "schema_version": "string — schema version at time of benchmark",
    "median_decomp_time_s": "number — median single-decomposition elapsed time in seconds",
    "worst_case_decomp_time_s": "number — worst observed single-decomposition time in seconds",
    "level_5_cascade_total_s": "number — total elapsed time for 5-level cascade in seconds",
    "link_integrity_20_nodes_s": "number — link-integrity check time for a 20-node tree in seconds",
    "vs_code_render_pass_rate": "string — fraction of VS Code rendering tests that passed (e.g. '7/7')",
    "regression_threshold_pct": "number — percentage increase above baseline that triggers a regression alert (default: 20)",
    "note": "Optional. Populate after running performance benchmarks (T16). Used for regression detection."
  }
}
```

> **`complexity_thresholds`** (optional, defaults applied when absent):  
> - `level_0_max_interactions` — interaction count above which a Level 0 diagram triggers a complexity warning (default: 7)  
> - `level_n_max_interactions` — interaction count above which a Level N (N ≥ 1) diagram triggers a complexity warning (default: 12)  
> - `decomposition_candidate_min_interactions` — minimum interactions for a control-type participant at Level 2 or deeper to be flagged as a decomposition candidate (default: 5); every undecided control at Level 0 and 1 is a candidate

---

## Node Object

Each key in `nodes` is the participant's identifier (PascalCase slug). Each value:

```json
{
  "id": "string — PascalCase slug, e.g. 'OrderService'",
  "label": "string — human-readable display name, e.g. 'Order Management Service'",
  "type": "actor | boundary | control | entity",
  "level": "number — 0-based depth in hierarchy",
  "status": "available | decomposed | leaf",
  "folder": "string — number path of this node's sub-model folder from the process root, e.g. \"01/02\" (null for non-decomposed nodes)",
  "parent_id": "string | null — id of parent node (null for root)",
  "children": ["array of child node ids"],
  "source_diagram": "string — relative path to the collaboration.md where this participant is defined",
  "decomposition_link": "string | null — relative path to child collaboration.md (set when status=decomposed)",
  "box_boundary": "string | null — (1.3, optional) label of the box ... end block that holds this participant in source_diagram; null when it is outside every box",
  "domain_class": "string | null — (1.3, optional, entity nodes only) name of the domain-model.md class this business entity maps to",
  "disposition": "decomposed | planned | leaf-by-decision | out-of-scope — (1.4, optional, control nodes only) the decision recorded for decomposing this control",
  "disposition_rationale": "string — (1.4) why; required when disposition is not decomposed",
  "carry_down_exclusions": [{"class": "string — a business class this control owns", "reason": "string — why it is not in the child domain-model.md"}],
  "complexity_metrics": {
    "interaction_count": "number — total message sends/receives in this node's source_diagram",
    "participant_count": "number — total participants in this node's source_diagram",
    "nesting_depth": "number — number of nested box levels in this node's source_diagram",
    "complexity_warning": "none | advisory | critical",
    "decomposition_candidates": ["array of child control ids with no decision yet (status available): all of them at Level 0 and 1, and from Level 2 down those with at least decomposition_candidate_min_interactions messages"]
  }
}
```

**Status values:**
- `available` — control-type, not yet decomposed; eligible for decomposition. With no `disposition`, it means **no disposition recorded** (1.4)
- `decomposed` — decomposed into a child sub-process
- `leaf` — non-control type (actor, boundary, entity) or a control that will not be further decomposed

**`complexity_metrics.complexity_warning` values:**
- `none` — interaction count is within threshold
- `advisory` — interaction count exceeds 80 % of the threshold (early warning)
- `critical` — interaction count exceeds the threshold (action recommended)

**`box_boundary`** (1.3, optional):
- Type: string or null. The value is the box's label exactly as written after `box` in the Mermaid diagram, without the colour. For example, `box rgb(240,248,255) Order Handling` gives `"Order Handling"`.
- `null` means the participant is declared outside every box. A missing key means "not recorded", which is what a 1.2 file has. Readers must not treat a missing key as "outside every box".
- Every non-null value must be the label of a box listed for the node's `source_diagram` in `box_boundaries`, when that diagram has an entry.
- Example: `"box_boundary": "Order Handling"`

**`domain_class`** (1.3, optional):
- Type: string or null. Meaningful only on nodes with `type: "entity"` (business entities), and must be absent or null on other types.
- This is the name of the class in the model's `domain-model.md` class diagram that holds this entity's properties and relationships. When it is absent or null, readers match on the node `id`.
- Set it only when the class name differs from the participant id.
- Example: `"domain_class": "Order"` on a participant with id `OrderRepository`.
- It names **one** class. A participant that stands for several classes is not allowed: the diagram lists each business entity as its own participant (PRJ-11 decision 4).

**`disposition`** (1.4, optional, control nodes only):
- Every control needs one decision about decomposition. The four values:

| Disposition | Meaning | Goes with `status` | Rationale |
|---|---|---|---|
| `decomposed` | Has a sub-model folder | `decomposed` | Optional |
| `planned` | To be decomposed; no sub-model yet | `available` | Required |
| `leaf-by-decision` | Deliberately not decomposed: the diagram says enough | `leaf` | Required |
| `out-of-scope` | Not modeled further by this organization (for example an external system) | `leaf` | Required |

- Full decomposition is not the target: a control may be `leaf-by-decision` at any level. A control can stand for an organization or a system that is decomposed only as far as is useful, such as an ERP system to its general functions (PRJ-11 decision 1).
- A missing `disposition` means "not recorded". Readers derive it from `status`: `decomposed` reads as decomposed, and `available` as not recorded. edps-hierarchy-validation's HC-1 reports controls with no disposition.
- The disposition is written in the diagram too, as a comment beside the `%% Decomposition:` comments: `%% Disposition: CartService → planned — checkout is next quarter's work`. `scripts/build_metadata.py` reads it, and its `--check` reports the two as stale when they disagree.

**`disposition_rationale`** (1.4): a non-empty string, required when `disposition` is not `decomposed`. Not allowed without a `disposition`.

**`carry_down_exclusions`** (1.4 only; not allowed in a 1.5 file, where the [entity placement](entity-placement.md) rule replaces it; optional, decomposed nodes only): business classes this control owns that are deliberately left out of its child `domain-model.md`, each with a reason. Every other class it owns must appear in the child (edps-hierarchy-validation HE-3). Example: `[{"class": "Payment", "reason": "Handled by the external payment gateway"}]`.

---

## Box Boundaries

`box_boundaries` (1.3, optional) lists the box boundaries of each collaboration diagram in the tree, including boxes that have no participants recorded as nodes. Each key is a `source_diagram` path, as used on nodes. Each value is an ordered array of the boxes in the order they appear in the diagram:

```json
{
  "box_boundaries": {
    "01/collaboration.md": [
      {
        "label": "string — box label, as in box_boundary",
        "color": "string | null — Mermaid colour as written (e.g. 'rgb(240,248,255)'), null when none",
        "participants": ["array of node ids declared inside this box, in diagram order"]
      }
    ]
  }
}
```

Rules:
- Labels are unique within one diagram. The same label in two diagrams names two different boxes.
- A node's `box_boundary` and the box's `participants` must agree.
- Mermaid sequence diagrams do not nest boxes, so a participant is in at most one box.

**Box boundaries are not boundary participants.** A *box boundary* is a `box ... end` grouping in a collaboration diagram. A *boundary participant* is a node with `type: "boundary"`, an interface stereotype. Numbered sub-model folders (`01/`, `01/02/`) hold decomposed control participants. These are three different things.

---

## Domain Classes and Ownership

`domain_classes` (1.4, optional) lists the business classes of each model's `domain-model.md` and the participant that owns each one. Each key is a `domain-model.md` path, in the same form as `source_diagram` (`domain-model.md`, `01/domain-model.md`). Each value is an array in the order the classes appear in the entities table:

```json
{
  "domain_classes": {
    "01/domain-model.md": [
      {
        "name": "string — class name in the domain class diagram",
        "owner": "string | null — id of the control or entity participant of the same model whose scope holds the class; null when not recorded"
      }
    ]
  }
}
```

Rules:
- The `Owner` column of the domain-model.md entities table is the source; the metadata is generated from it (PRJ-11 decision 3).
- `owner` must be a node of type `control` or `entity` whose `source_diagram` is the `collaboration.md` beside that `domain-model.md`.
- Organization master data is not listed: it is defined in the organization's domain model, `OrgDocument/orgModel/domain-model.md`, outside every process ([entity placement](entity-placement.md)). Readers may still meet `master_data: true` (process root only, `owner` null) in files written before that; it is accepted and means the same.
- Class names are unique within one model. The same name in two models is the same class: defined in one of them (its home) and referenced by name in the others.
- Only business classes are listed: actors, boundaries and controls belong to the participant summary, not the domain class diagram.

### Exposed Classes (1.5)

`domain_exposed` (optional) lists, per `domain-model.md`, the classes it shows from its sub-domains, read from its `Exposed from Sub-Domains` table:

```json
{
  "domain_exposed": {
    "domain-model.md": [
      {"name": "Order", "home": "01 — folder of the model that defines the class, from the Home link; null when the cell has no link",
       "reason": "Relates to Catalog — the Exposed because cell"}
    ]
  }
}
```

`edps-hierarchy-validation` HE-4 checks that each one is justified and that its home is right.

---

## Hierarchy Statistics

```json
{
  "hierarchy_statistics": {
    "total_nodes": "number",
    "max_depth": "number — deepest level index",
    "leaf_count": "number — nodes with no children",
    "decomposed_count": "number — nodes with status='decomposed'",
    "available_count": "number — control nodes with status='available'",
    "boundary_count": "number — nodes with type='boundary' (boundary-stereotype participants, NOT box boundaries)",
    "box_boundary_count": "number — (1.3, optional) total box boundaries across all diagrams in box_boundaries",
    "disposition_counts": {
      "decomposed": "number — (1.4, optional) control nodes by disposition; a control with no disposition counts as decomposed when its status is decomposed",
      "planned": "number",
      "leaf-by-decision": "number",
      "out-of-scope": "number",
      "not-recorded": "number"
    },
    "nodes_by_level": {
      "0": "number",
      "1": "number",
      "2": "number"
    },
    "breadth_at_deepest_level": "number",
    "scale_management": {
      "critical_warnings": ["array of node ids with complexity_warning='critical'"],
      "advisory_warnings": ["array of node ids with complexity_warning='advisory'"],
      "decomposition_candidates": ["array of node ids flagged across all levels, including Level 0 controls of the root diagram"],
      "total_interactions_by_level": {
        "0": "number",
        "1": "number"
      }
    }
  }
}
```

---

## Example Document

A complete 1.4 document. The root diagram has one box, "Online Store", and `Customer` sits outside it. `OrderRepository` is a business entity whose properties come from the `Order` class. Every control has a disposition: `CartService` is planned and `OrderEngine` is a leaf by decision. `OrderService` owns `Order` and `Payment`; `Order` is carried down into `01/01`, and `Payment` is excluded with a reason. `performance_baseline.schema_version` stays at 1.2 because it records the schema in force when the benchmark ran.

```json
{
  "schema_version": "1.4",
  "root_process": {
    "id": "customer-order-journey",
    "name": "Customer Order Journey",
    "folder": "01",
    "level": 0
  },
  "generated_at": "2026-03-14T10:00:00Z",
  "last_updated": "2026-12-11T09:00:00Z",
  "complexity_thresholds": {
    "level_0_max_interactions": 7,
    "level_n_max_interactions": 12,
    "decomposition_candidate_min_interactions": 5
  },
  "nodes": {
    "Customer": {
      "id": "Customer",
      "label": "Customer",
      "type": "actor",
      "level": 0,
      "status": "leaf",
      "folder": null,
      "parent_id": null,
      "children": [],
      "source_diagram": "collaboration.md",
      "decomposition_link": null,
      "box_boundary": null,
      "complexity_metrics": null
    },
    "ECommercePlatform": {
      "id": "ECommercePlatform",
      "label": "E-commerce Platform",
      "type": "control",
      "level": 0,
      "status": "decomposed",
      "folder": "01",
      "parent_id": null,
      "children": [
        "WebFrontend",
        "CartService",
        "OrderService"
      ],
      "source_diagram": "collaboration.md",
      "decomposition_link": "01/collaboration.md",
      "box_boundary": "Online Store",
      "disposition": "decomposed",
      "complexity_metrics": {
        "interaction_count": 6,
        "participant_count": 2,
        "nesting_depth": 1,
        "complexity_warning": "advisory",
        "decomposition_candidates": []
      }
    },
    "WebFrontend": {
      "id": "WebFrontend",
      "label": "Web Frontend",
      "type": "boundary",
      "level": 1,
      "status": "leaf",
      "folder": null,
      "parent_id": "ECommercePlatform",
      "children": [],
      "source_diagram": "01/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Storefront",
      "complexity_metrics": null
    },
    "CartService": {
      "id": "CartService",
      "label": "Shopping Cart Service",
      "type": "control",
      "level": 1,
      "status": "available",
      "folder": null,
      "parent_id": "ECommercePlatform",
      "children": [],
      "source_diagram": "01/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Handling",
      "disposition": "planned",
      "disposition_rationale": "Checkout rules change next quarter; decompose then",
      "complexity_metrics": {
        "interaction_count": 8,
        "participant_count": 3,
        "nesting_depth": 1,
        "complexity_warning": "none",
        "decomposition_candidates": []
      }
    },
    "OrderService": {
      "id": "OrderService",
      "label": "Order Management Service",
      "type": "control",
      "level": 1,
      "status": "decomposed",
      "folder": "01/01",
      "parent_id": "ECommercePlatform",
      "children": [
        "OrderAPI",
        "OrderEngine",
        "OrderRepository"
      ],
      "source_diagram": "01/collaboration.md",
      "decomposition_link": "01/01/collaboration.md",
      "box_boundary": "Order Handling",
      "disposition": "decomposed",
      "carry_down_exclusions": [
        {
          "class": "Payment",
          "reason": "Handled by the external payment gateway, not by the order engine"
        }
      ],
      "complexity_metrics": {
        "interaction_count": 14,
        "participant_count": 3,
        "nesting_depth": 1,
        "complexity_warning": "critical",
        "decomposition_candidates": [
          "OrderEngine"
        ]
      }
    },
    "OrderAPI": {
      "id": "OrderAPI",
      "label": "Order API",
      "type": "boundary",
      "level": 2,
      "status": "leaf",
      "folder": null,
      "parent_id": "OrderService",
      "children": [],
      "source_diagram": "01/01/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Management",
      "complexity_metrics": null
    },
    "OrderEngine": {
      "id": "OrderEngine",
      "label": "Order Processing Engine",
      "type": "control",
      "level": 2,
      "status": "leaf",
      "folder": null,
      "parent_id": "OrderService",
      "children": [],
      "source_diagram": "01/01/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Management",
      "disposition": "leaf-by-decision",
      "disposition_rationale": "One rule set; the diagram already shows each step",
      "complexity_metrics": {
        "interaction_count": 9,
        "participant_count": 3,
        "nesting_depth": 1,
        "complexity_warning": "none",
        "decomposition_candidates": []
      }
    },
    "OrderRepository": {
      "id": "OrderRepository",
      "label": "Order Repository",
      "type": "entity",
      "level": 2,
      "status": "leaf",
      "folder": null,
      "parent_id": "OrderService",
      "children": [],
      "source_diagram": "01/01/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Data Store",
      "domain_class": "Order",
      "complexity_metrics": null
    }
  },
  "box_boundaries": {
    "collaboration.md": [
      {
        "label": "Online Store",
        "color": "rgb(240,248,255)",
        "participants": [
          "ECommercePlatform"
        ]
      }
    ],
    "01/collaboration.md": [
      {
        "label": "Storefront",
        "color": null,
        "participants": [
          "WebFrontend"
        ]
      },
      {
        "label": "Order Handling",
        "color": "rgb(255,248,240)",
        "participants": [
          "CartService",
          "OrderService"
        ]
      }
    ],
    "01/01/collaboration.md": [
      {
        "label": "Order Management",
        "color": null,
        "participants": [
          "OrderAPI",
          "OrderEngine"
        ]
      },
      {
        "label": "Data Store",
        "color": null,
        "participants": [
          "OrderRepository"
        ]
      }
    ]
  },
  "domain_classes": {
    "01/domain-model.md": [
      {
        "name": "Cart",
        "owner": "CartService"
      },
      {
        "name": "Order",
        "owner": "OrderService"
      },
      {
        "name": "Payment",
        "owner": "OrderService"
      }
    ],
    "01/01/domain-model.md": [
      {
        "name": "Order",
        "owner": "OrderRepository"
      }
    ]
  },
  "hierarchy_statistics": {
    "total_nodes": 8,
    "max_depth": 2,
    "leaf_count": 6,
    "decomposed_count": 2,
    "available_count": 1,
    "boundary_count": 2,
    "box_boundary_count": 5,
    "disposition_counts": {
      "decomposed": 2,
      "planned": 1,
      "leaf-by-decision": 1,
      "out-of-scope": 0,
      "not-recorded": 0
    },
    "nodes_by_level": {
      "0": 2,
      "1": 3,
      "2": 3
    },
    "breadth_at_deepest_level": 3,
    "scale_management": {
      "critical_warnings": [
        "OrderService"
      ],
      "advisory_warnings": [
        "ECommercePlatform"
      ],
      "decomposition_candidates": [
        "OrderEngine"
      ],
      "total_interactions_by_level": {
        "0": 6,
        "1": 22,
        "2": 9
      }
    }
  },
  "performance_baseline": {
    "last_benchmarked": "2026-03-15",
    "schema_version": "1.2",
    "median_decomp_time_s": 11,
    "worst_case_decomp_time_s": 14,
    "level_5_cascade_total_s": 58,
    "link_integrity_20_nodes_s": 18,
    "vs_code_render_pass_rate": "7/7",
    "regression_threshold_pct": 20
  }
}
```

---

## Update Rules

When a decomposition is performed, update `hierarchy-metadata.json` as follows:

1. **Parent node**: set `status` → `"decomposed"`, set `folder`, set `decomposition_link`, append child IDs to `children`
2. **New child nodes**: add one node entry per participant in the new sub-process diagram (using stereotype classification to assign `type`)
3. **Statistics**: recompute all `hierarchy_statistics` fields from the updated `nodes` map, including `scale_management` aggregates
4. **`complexity_metrics`**: calculate for all new control-type nodes; set `null` for actor/boundary/entity leaf nodes
5. **Box boundaries (1.3)**: set `box_boundary` on every new child node from the `box ... end` blocks of the new diagram, and add that diagram's entry to `box_boundaries`. Set `domain_class` on a new entity node only when its domain-model class name differs from its id
6. **Dispositions and ownership (1.4)**: set the parent's `disposition` to `"decomposed"` (dropping any rationale it no longer needs), record each sibling control's disposition when the user chooses one, add the child model's classes to `domain_classes` from its Owner column, and record the parent's `Exposed from Sub-Domains` table in `domain_exposed` (1.5)
7. **`last_updated`**: set to current ISO8601 timestamp
8. **`schema_version`**: set to `"1.5"` when any 1.4 or 1.5 field is written, otherwise `"1.3"` when any 1.3 field is written

When a rollback is performed:
1. Remove all child node entries that were added by the decomposition
2. Reset parent node: `status` → `"available"`, `folder` → `null`, `decomposition_link` → `null`, `children` → `[]`, `disposition` → `"planned"` with a rationale, or removed (1.4), and `carry_down_exclusions` removed
3. Remove the child diagram's entry from `box_boundaries` (1.3) and the child model's entry from `domain_classes` (1.4)
4. Recompute `hierarchy_statistics` (including `scale_management` and, in 1.3 and 1.4, `box_boundary_count` and `disposition_counts`)
5. Update `last_updated`

---

## Version History and Compatibility

| Version | Change |
|---|---|
| 1.2 | `complexity_thresholds`, `complexity_metrics`, `scale_management`, `performance_baseline` |
| 1.3 | Node `box_boundary` and `domain_class`; top-level `box_boundaries`; `hierarchy_statistics.box_boundary_count`; documented root convention ([Models and the root](#models-and-the-root-13)). Added for PRJ-08 (Org Model Map) |
| 1.4 | Node `disposition`, `disposition_rationale` and `carry_down_exclusions`; top-level `domain_classes` (class ownership); `hierarchy_statistics.disposition_counts`. `domain_class` stays a single class name. Added for PRJ-11 (SKILL-REQ-001) |
| 1.5 | Top-level `domain_exposed`. Node `carry_down_exclusions` removed: the [entity placement](entity-placement.md) rule replaces carry-down |

**Compatibility rules:**
- Every 1.3, 1.4 and 1.5 addition is optional. A file that is valid at 1.2 or 1.3 is valid at 1.5 without changes, whatever its `schema_version` says. A 1.4 file with `carry_down_exclusions` stays valid as 1.4; refreshing it writes 1.5 without them.
- Readers must accept `"1.2"`, `"1.3"`, `"1.4"` and `"1.5"`, and must treat a missing field as "not recorded", not as empty. For example, a missing `box_boundary` does not mean "outside every box", and a missing `disposition` on an `available` control means no decision is recorded, not `planned`.
- Writers that set any 1.4 or 1.5 field set `schema_version` to `"1.5"`. A writer that does not know a version's fields must keep them when it rewrites a file, never drop them.
- `scripts/metadata_schema.py` (`validate(doc)`) applies these rules to a root file; `scripts/test_metadata_schema.py` checks the example above and 1.2 and 1.3 documents.
- Scoped copies in sub-folders (with `process_name`, `parent_process` and `decomposed_from`, and no `nodes`) are outside these rules and the validator.
