# Hierarchy Metadata Schema

## Table of Contents
1. [Schema Overview](#schema-overview)
2. [Top-Level Fields](#top-level-fields)
3. [Node Object](#node-object)
4. [Box Boundaries](#box-boundaries)
5. [Hierarchy Statistics](#hierarchy-statistics)
6. [Example Document](#example-document)
7. [Update Rules](#update-rules)
8. [Version History and Compatibility](#version-history-and-compatibility)

---

## Schema Overview

`hierarchy-metadata.json` tracks the full process decomposition tree rooted at a given process folder. One file lives at the root level; sub-folders may have their own scoped copies.

The current version is **1.3**. It adds box boundaries, entity-to-class links and a documented root convention for readers that draw the model tree, such as the Org Model Map. Every 1.3 addition is optional, so a 1.2 file is still a valid 1.3 file (see [Version History and Compatibility](#version-history-and-compatibility)). `scripts/metadata_schema.py` checks a root file against these rules.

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
  "schema_version": "1.3",
  "root_process": {
    "id": "string — unique process identifier (slug, e.g. 'customer-order-journey')",
    "name": "string — human-readable process name",
    "folder": "string — relative path to root folder",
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
> - `decomposition_candidate_min_interactions` — minimum interactions for a control-type participant to be flagged as a decomposition candidate (default: 5)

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
  "folder": "string — relative path to this node's folder (null for non-decomposed nodes)",
  "parent_id": "string | null — id of parent node (null for root)",
  "children": ["array of child node ids"],
  "source_diagram": "string — relative path to the collaboration.md where this participant is defined",
  "decomposition_link": "string | null — relative path to child collaboration.md (set when status=decomposed)",
  "box_boundary": "string | null — (1.3, optional) label of the box ... end block that holds this participant in source_diagram; null when it is outside every box",
  "domain_class": "string | null — (1.3, optional, entity nodes only) name of the domain-model.md class this business entity maps to",
  "complexity_metrics": {
    "interaction_count": "number — total message sends/receives in this node's source_diagram",
    "participant_count": "number — total participants in this node's source_diagram",
    "nesting_depth": "number — number of nested box levels in this node's source_diagram",
    "complexity_warning": "none | advisory | critical",
    "decomposition_candidates": ["array of participant ids that exceed decomposition_candidate_min_interactions threshold"]
  }
}
```

**Status values:**
- `available` — control-type, not yet decomposed; eligible for decomposition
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

---

## Box Boundaries

`box_boundaries` (1.3, optional) lists the box boundaries of each collaboration diagram in the tree, including boxes that have no participants recorded as nodes. Each key is a `source_diagram` path, as used on nodes. Each value is an ordered array of the boxes in the order they appear in the diagram:

```json
{
  "box_boundaries": {
    "01-EcommercePlatformBoundary/collaboration.md": [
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

**Box boundaries are not boundary participants.** A *box boundary* is a `box ... end` grouping in a collaboration diagram. A *boundary participant* is a node with `type: "boundary"`, an interface stereotype. `[NN]-[Name]Boundary/` folders hold decomposed control participants. These are three different things.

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
    "nodes_by_level": {
      "0": "number",
      "1": "number",
      "2": "number"
    },
    "breadth_at_deepest_level": "number",
    "scale_management": {
      "critical_warnings": ["array of node ids with complexity_warning='critical'"],
      "advisory_warnings": ["array of node ids with complexity_warning='advisory'"],
      "decomposition_candidates": ["array of node ids flagged across all levels"],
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

A complete 1.3 document. The root diagram has one box, "Online Store", and `Customer` sits outside it. `OrderRepository` is a business entity whose properties come from the `Order` class. `performance_baseline.schema_version` stays at 1.2 because it records the schema in force when the benchmark ran.

```json
{
  "schema_version": "1.3",
  "root_process": {
    "id": "customer-order-journey",
    "name": "Customer Order Journey",
    "folder": "01-CustomerOrderJourney",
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
      "folder": "01-EcommercePlatformBoundary",
      "parent_id": null,
      "children": [
        "WebFrontend",
        "CartService",
        "OrderService"
      ],
      "source_diagram": "collaboration.md",
      "decomposition_link": "01-EcommercePlatformBoundary/collaboration.md",
      "box_boundary": "Online Store",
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
      "source_diagram": "01-EcommercePlatformBoundary/collaboration.md",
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
      "source_diagram": "01-EcommercePlatformBoundary/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Handling",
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
      "folder": "01-EcommercePlatformBoundary/01-OrderManagementBoundary",
      "parent_id": "ECommercePlatform",
      "children": [
        "OrderAPI",
        "OrderEngine",
        "OrderRepository"
      ],
      "source_diagram": "01-EcommercePlatformBoundary/collaboration.md",
      "decomposition_link": "01-EcommercePlatformBoundary/01-OrderManagementBoundary/collaboration.md",
      "box_boundary": "Order Handling",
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
      "source_diagram": "01-EcommercePlatformBoundary/01-OrderManagementBoundary/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Management",
      "complexity_metrics": null
    },
    "OrderEngine": {
      "id": "OrderEngine",
      "label": "Order Processing Engine",
      "type": "control",
      "level": 2,
      "status": "available",
      "folder": null,
      "parent_id": "OrderService",
      "children": [],
      "source_diagram": "01-EcommercePlatformBoundary/01-OrderManagementBoundary/collaboration.md",
      "decomposition_link": null,
      "box_boundary": "Order Management",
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
      "source_diagram": "01-EcommercePlatformBoundary/01-OrderManagementBoundary/collaboration.md",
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
    "01-EcommercePlatformBoundary/collaboration.md": [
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
    "01-EcommercePlatformBoundary/01-OrderManagementBoundary/collaboration.md": [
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
  "hierarchy_statistics": {
    "total_nodes": 8,
    "max_depth": 2,
    "leaf_count": 6,
    "decomposed_count": 2,
    "available_count": 2,
    "boundary_count": 2,
    "box_boundary_count": 5,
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
6. **`last_updated`**: set to current ISO8601 timestamp
7. **`schema_version`**: set to `"1.3"` when any 1.3 field is written

When a rollback is performed:
1. Remove all child node entries that were added by the decomposition
2. Reset parent node: `status` → `"available"`, `folder` → `null`, `decomposition_link` → `null`, `children` → `[]`
3. Remove the child diagram's entry from `box_boundaries` (1.3)
4. Recompute `hierarchy_statistics` (including `scale_management` and, in 1.3, `box_boundary_count`)
5. Update `last_updated`

---

## Version History and Compatibility

| Version | Change |
|---|---|
| 1.2 | `complexity_thresholds`, `complexity_metrics`, `scale_management`, `performance_baseline` |
| 1.3 | Node `box_boundary` and `domain_class`; top-level `box_boundaries`; `hierarchy_statistics.box_boundary_count`; documented root convention ([Models and the root](#models-and-the-root-13)). Added for PRJ-08 (Org Model Map) |

**Compatibility rules:**
- Every 1.3 addition is optional. A file that is valid at 1.2 is valid at 1.3 without changes, whatever its `schema_version` says.
- Readers must accept both `"1.2"` and `"1.3"`, and must treat a missing 1.3 field as "not recorded", not as empty. For example, a missing `box_boundary` does not mean "outside every box".
- Writers that set any 1.3 field set `schema_version` to `"1.3"`. A writer that does not know 1.3 must keep 1.3 fields it does not understand when it rewrites a file, never drop them.
- `scripts/metadata_schema.py` (`validate(doc)`) applies these rules to a root file; `scripts/test_metadata_schema.py` checks the example above and a 1.2 document.
- Scoped copies in sub-folders (with `process_name`, `parent_process` and `decomposed_from`, and no `nodes`) are outside these rules and the validator.
