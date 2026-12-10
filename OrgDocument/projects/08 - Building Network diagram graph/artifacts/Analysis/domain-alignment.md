# Domain Alignment Report

**Project**: PRJ-08  
**Generated**: 2026-12-10T00:00:00Z  
**Source Concepts**: domain-concepts.json (12 entities, 8 concepts)  
**Reference Models**: orgModel/01 - Skill Development Process/domain-model.md; orgModel/02 - UI Prototype Skill Development Process/domain-model.md  
**Reference Vocabularies**: orgModel/01 - Skill Development Process/vocabulary.md; orgModel/02 - UI Prototype Skill Development Process/vocabulary.md  
**Alignment Confidence**: 0.8/1.0

## Executive Summary

**Total Alignments**: 64  
**Direct Matches**: 2 | **Partial Matches**: 6 | **New Entities**: 4 | **Entity Conflicts**: 0  
**Conflicts Detected**: 4 (4 resolved) | **Recommendations**: 6

The map's hierarchy concepts line up well with the org's ProcessNode hierarchy. **Boundary** and **Entity** were ambiguous and are now resolved (2026-12-10): a Boundary is a collaboration-diagram box boundary (CONF-001) and an Entity is a business entity, a participant with the entity stereotype (CONF-002). Model levels are derived from hierarchy-metadata.json node levels (CONF-003) and the model tree comes from hierarchy-metadata.json, with missing information to be added to the file (CONF-004); see design-decisions.md for the gap analysis.

## Entity Alignments

### ✅ Direct Matches

#### Boundary → Box Boundary *(ENT-004)*
**Confidence**: 0.9  
**Source Model**: orgModel/01 - Skill Development Process/vocabulary.md  
**Rationale**: Decided 2026-12-10 (CONF-001): the map's Boundary is a collaboration-diagram box boundary, the Mermaid box ... end block that groups participants under a named system boundary.  
**Action**: map_to_existing  
**Notes**: Boundary-stereotype participants and [NN]-[Name]Boundary folders are not map boundaries; boundary folders appear as submodels.

#### Entity → Participant Stereotype: entity (business entity) *(ENT-005)*
**Confidence**: 0.9  
**Source Model**: orgModel/01 - Skill Development Process/vocabulary.md  
**Rationale**: Decided 2026-12-10 (CONF-002): the map's Entity is a business entity, a collaboration participant with the entity stereotype. Actor, boundary and control participants are not map entities.  
**Action**: map_to_existing

### ⚠️ Partial Matches

#### OrgModelDocument → HierarchyMetadata + orgModel process folder *(ENT-001)*
**Confidence**: 0.8  
**Source Model**: orgModel/01 - Skill Development Process/domain-model.md  
**Rationale**: The org stores a model hierarchy as process folders (main.md, process.md, collaboration.md, domain-model.md) plus hierarchy-metadata.json for decomposed hierarchies. Together these are the 'Org model document'.  
**Action**: map_to_existing  
**Notes**: Decided 2026-12-10 (DD-004): the model tree comes from hierarchy-metadata.json; missing information is added to the file. See design-decisions.md gap analysis G-01 to G-07.

#### Model → ProcessNode *(ENT-002)*
**Confidence**: 0.8  
**Source Model**: orgModel/01 - Skill Development Process/domain-model.md  
**Rationale**: ProcessNode has node_id, name, level, parent_id and children_ids: the same structure as Model with its submodels.  
**Action**: map_to_existing  
**Notes**: Adopt ProcessNode's identifiers (node_id, level, parent_id, children_ids) in the map's data format; keep 'Model' as the user-facing label.

#### ModelLevel → ProcessNode.level / Level Content Guide *(ENT-003)*
**Confidence**: 0.7  
**Source Model**: orgModel/01 - Skill Development Process/vocabulary.md  
**Rationale**: The org treats level as an attribute of ProcessNode (0 = root) and describes levels in the Level Content Guide; it has no separate level entity.  
**Action**: map_to_existing  
**Notes**: Decided 2026-12-10 (DD-005): derive ModelLevel by grouping hierarchy-metadata.json nodes on level.

#### Property → Class attribute in domain-model.md class diagrams *(ENT-006)*
**Confidence**: 0.85  
**Source Model**: orgModel/01 - Skill Development Process/domain-model.md  
**Rationale**: Decided 2026-12-10: a business entity's properties are the attributes of the domain-model class with the same name (collaboration participants carry no attributes).  
**Action**: map_to_existing  
**Notes**: Requires participant names to match class names.

#### Relationship → Class diagram relationships / Key Relationships *(ENT-007)*
**Confidence**: 0.8  
**Source Model**: orgModel/01 - Skill Development Process/domain-model.md  
**Rationale**: Relationships between business entities appear as class-diagram associations and Key Relationships in domain-model.md; messages in collaboration.md usually run from control participants to entities rather than between entities.  
**Action**: map_to_existing  
**Notes**: Decided 2026-12-10: relationship lines come from the domain-model class-diagram relationships between the matching classes, not collaboration messages.

#### HierarchyView → Hierarchy Index *(ENT-009)*
**Confidence**: 0.65  
**Source Model**: orgModel/01 - Skill Development Process/vocabulary.md  
**Rationale**: hierarchy-management already produces hierarchy-index.md: a breadth-first table and flowchart of all process nodes. HierarchyView is an interactive version of the same tree.  
**Action**: map_to_existing  
**Notes**: Reuse Hierarchy Index's breadth-first ordering for the tree.

### ❗ Conflicts

None.

### 🆕 New Entities

#### OrgModelMap *(ENT-008)*
**Confidence**: 0.85  
**Rationale**: No organizational entity represents an interactive visualization of the orgModel. The closest pattern is Interactive Mockup (a standalone HTML file opened via file:// with no build step).  
**Action**: create_new  
**Notes**: Consider reusing the Interactive Mockup delivery pattern for R-021 (see REC-005).

#### RelationshipView *(ENT-010)*
**Confidence**: 0.75  
**Rationale**: No org entity combines collaboration boundaries and domain entities into one interactive view.  
**Action**: create_new

#### ModelBubble *(ENT-011)*
**Confidence**: 0.9  
**Rationale**: Presentation-only concept with no org counterpart.  
**Action**: create_new  
**Notes**: Project-specific; not proposed for the orgModel.

#### ExplorationState *(ENT-012)*
**Confidence**: 0.9  
**Rationale**: Presentation-only concept with no org counterpart.  
**Action**: create_new  
**Notes**: Project-specific; not proposed for the orgModel.

## Operation Alignments

| Extracted Operation | Org Operation | Similarity | Action | Notes |
|---|---|---|---|---|
| Model.getSubmodels() | ProcessNode.getDescendants() | similar | use_existing | getDescendants returns all descendants; getSubmodels needs direct children only (children_ids). |
| Model.getRelatedModels() | ProcessNode.getAncestors() | different | define_new | Only matches if 'related' means ancestors (OQ-3). |
| OrgModelDocument.getModels() | — | different | define_new |  |
| OrgModelDocument.hasChangedSince() | — | different | define_new |  |
| Model.getBoundaries() | — | different | define_new |  |
| ModelLevel.getModels() | — | different | define_new |  |
| Boundary.containsEntity() | — | different | define_new |  |
| Entity.getProperties() | — | different | define_new |  |
| Relationship.isCrossBoundary() | — | different | define_new |  |
| Relationship.getContainingBoundaries() | — | different | define_new |  |
| OrgModelMap.load() | — | different | define_new |  |
| OrgModelMap.refresh() | — | different | define_new |  |
| HierarchyView.selectModel() | — | different | define_new |  |
| HierarchyView.toggleLevel() | — | different | define_new |  |
| RelationshipView.focusModel() | — | different | define_new |  |
| RelationshipView.showEntityProperties() | — | different | define_new |  |
| RelationshipView.highlightBoundaries() | — | different | define_new |  |
| ModelBubble.enlarge() | — | different | define_new |  |
| ModelBubble.shrink() | — | different | define_new |  |
| ExplorationState.select() | — | different | define_new |  |
| ExplorationState.clear() | — | different | define_new |  |

## Terminology Alignments

| Extracted Term | Organization Term | Result | Confidence | Action | Notes |
|---|---|---|---|---|---|
| Org model | orgModel (folder) | vocabulary_match | 0.7 | adopt_standard | Use the existing folder name as the definition of scope. |
| Org model document | Process folder documents + hierarchy-metadata.json | synonym_detected | 0.6 | clarify_distinction | It is a set of files, not one document (CONF-004). |
| Org Model Map | — | new_term | 0.9 | define_new | Product name. |
| Model | Process Node | synonym_detected | 0.8 | adopt_standard | Keep 'model' as on-screen wording; use Process Node in data and docs. |
| Submodel | Process Decomposition / sub-process | synonym_detected | 0.8 | adopt_standard |  |
| Model level | Level (Level Content Guide) | vocabulary_match | 0.8 | adopt_standard |  |
| Boundary | Box Boundary | vocabulary_match | 0.9 | adopt_standard | Resolved: CONF-001 |
| Entity | Participant Stereotype (entity) | vocabulary_match | 0.9 | adopt_standard | Resolved: CONF-002; means business entity |
| Property | — | new_term | 0.7 | define_new | Decided: attribute of the matching domain-model class. |
| Relationship line | — | new_term | 0.8 | define_new |  |
| Cross-boundary link | — | new_term | 0.8 | define_new | Related to VR-1/VR-2 boundary rules, which govern messages entering a box boundary. |
| Hierarchy view | Hierarchy Index | synonym_detected | 0.65 | clarify_distinction | Hierarchy view is the interactive form of the Hierarchy Index. |
| Relationship view | — | new_term | 0.8 | define_new |  |
| Bubble | — | new_term | 0.9 | define_new | Project-specific UI term. |
| Model landscape | — | new_term | 0.7 | define_new | Informal; could be dropped in favour of 'orgModel'. |

## Relationship Patterns

### Existing Patterns Applied
- **REL-001** OrgModelDocument → Model: matches HierarchyMetadata *contains* ProcessNode
- **REL-002** Model → Model: matches ProcessNode *is parent of* ProcessNode
- **REL-003** ModelLevel → Model: matches HierarchyMetadata *nodes grouped by level in hierarchy_statistics.nodes_by_level* ProcessNode
- **REL-006** Entity → Property: matches Domain class *has (class diagram attributes)* Attribute

### New Patterns Identified
- **REL-004** Model → Boundary (composition)
- **REL-005** Boundary → Entity (composition) — Entity = business entity (entity-stereotype participant).
- **REL-007** Relationship → Entity (association) — Entity = business entity (entity-stereotype participant).
- **REL-008** Relationship → Entity (association) — Entity = business entity (entity-stereotype participant).
- **REL-009** Model → Model (association)
- **REL-010** OrgModelMap → OrgModelDocument (dependency)
- **REL-011** OrgModelMap → HierarchyView (composition)
- **REL-012** OrgModelMap → RelationshipView (composition)
- **REL-013** RelationshipView → ModelBubble (composition)
- **REL-014** ModelBubble → Model (association)
- **REL-015** HierarchyView → ExplorationState (association)
- **REL-016** RelationshipView → ExplorationState (association)

## Conflicts & Resolutions

### CONF-001: Naming conflict (high) — RESOLVED
'Boundary' means three different things in the orgModel: a box grouping in collaboration.md, a participant with the boundary stereotype, and a decomposed [NN]-[Name]Boundary sub-process folder. The map's 'boundary' (a container of entities that can be highlighted) most closely matches the box grouping.

**Affected**: ENT-004, Boundary  
**Resolution**: map_to_box_boundary (decided 2026-12-10)  

**Options**:
- **map_to_box_boundary**: Define the map's Boundary as a collaboration-diagram box boundary — *Consistent with the org's diagrams; boundary sub-folders then appear as submodels, not boundaries*
- **map_to_boundary_folder**: Define the map's Boundary as a [NN]-[Name]Boundary sub-process folder — *Mixes boundaries and submodels; contradicts R-003/R-004 listing them separately*

### CONF-002: Definition conflict (high) — RESOLVED
The map's 'entity' sits inside a boundary and has properties. Collaboration participants sit inside boundaries but have no properties; domain-model classes have properties (attributes) but are not placed in boundaries. 'Entity' is also one of the four participant stereotypes.

**Affected**: ENT-005, ENT-006, ENT-007, Entity, Property  
**Resolution**: entity_stereotype_only: Entity means business entity, a participant with the entity stereotype; properties and relationship lines taken from the matching domain-model class (decided 2026-12-10)  

**Options**:
- **participants_with_class_details**: Show collaboration participants inside boundaries; when a participant matches a domain-model class, show that class's attributes as its properties — *Uses both existing documents; needs a name match between participants and classes*
- **domain_classes_only**: Treat entities as domain-model classes and group them by boundary using a new mapping — *Requires recording which boundary each class belongs to, which the orgModel does not do today*
- **entity_stereotype_only**: Show only participants with the entity stereotype (business entities) — *Hides actors, boundaries and controls; keeps the map focused on business entities*

### CONF-003: Structure conflict (medium) — RESOLVED
The map treats a model level as its own thing; the org stores level only as a ProcessNode attribute.

**Affected**: ENT-003, ModelLevel  
**Resolution**: derive_levels from node level in hierarchy-metadata.json (DD-005, decided 2026-12-10)  

**Options**:
- **derive_levels**: Derive levels by grouping ProcessNodes on their level value — *No orgModel change needed*

### CONF-004: Structure conflict (medium) — RESOLVED
The requirements speak of one 'Org model document', but the orgModel is a set of folders and Markdown files, and no folder yet has hierarchy-metadata.json, so the hierarchy must be read from folder names and main.md links.

**Affected**: ENT-001, OrgModelDocument  
**Resolution**: require_hierarchy_metadata: the model tree comes from hierarchy-metadata.json; missing model information is added to the file and the writing skills updated as needed (DD-004, decided 2026-12-10)  

**Options**:
- **read_orgmodel_folders**: Build the map's data by reading the orgModel folders and their Mermaid diagrams — *Works with today's files; parsing Markdown/Mermaid is fragile*
- **require_hierarchy_metadata**: Use hierarchy-metadata.json as the structural source and Markdown only for details — *More reliable; needs hierarchy-management run on each orgModel process first*

## Recommendations

| ID | Type | Priority | Status | Recommendation | Impact |
|---|---|---|---|---|---|
| REC-001 | clarification | high | accepted | Decide what the map's Boundary is (CONF-001). Accepted 2026-12-10: a collaboration-diagram box boundary. | Fixes the meaning of R-003, R-011 and R-015 |
| REC-002 | clarification | high | accepted_with_change | Decide what the map's Entity and Property are (CONF-002). Decided 2026-12-10: Entity is a business entity (participant with the entity stereotype), not any participant; properties and relationship lines taken from the matching domain-model class. | Fixes the meaning of R-005, R-013, R-014 and the data the page needs |
| REC-003 | standardization | medium | open | Use ProcessNode's identifiers (node_id, level, parent_id, children_ids) for Model in the map's data format, keeping 'model' as on-screen wording. | Lets the map read hierarchy-metadata.json directly where it exists |
| REC-004 | clarification | medium | accepted | Decided 2026-12-10: hierarchy-metadata.json is the model-tree source (CONF-004). Options were: read orgModel folders directly, or rely on hierarchy-metadata.json. | Answers OQ-1 for the model tree and shapes the update process (R-020, OQ-2) |
| REC-005 | standardization | low | open | Consider the org's Interactive Mockup pattern (standalone HTML opened via file://, no build step or server) for delivering the web page. | Simple to host and update; consistent with an existing org convention |
| REC-006 | extension | low | open | Propose OrgModelMap, Hierarchy view, Relationship view and Cross-boundary link as new vocabulary terms; keep ModelBubble and ExplorationState project-only. | Adds reusable visualization terms to the orgModel vocabulary |

---
**Generated**: 2026-12-10T00:00:00Z
