# Domain Concepts Analysis

**Project**: PRJ-08  
**Generated**: 2026-12-10T00:00:00Z  
**Source**: requirements.json, goals.json  
**Total Entities**: 12 | **Total Concepts**: 8

## Domain Areas

### Org Model Content
What the Org model document describes: the model hierarchy and what is inside each model

**Key Entities**: OrgModelDocument, Model, ModelLevel, Boundary, Entity, Property, Relationship  
**Core Concepts**: Model Hierarchy, Collaboration Diagram, Cross-Boundary Link  
**Primary Processes**: Read models from the document, Resolve cross-boundary links

### Map Presentation & Exploration
How the map shows the content and how users move through it

**Key Entities**: OrgModelMap, HierarchyView, RelationshipView, ModelBubble, ExplorationState  
**Core Concepts**: Progressive Exploration, Focus and Context, Game-like Interaction, Low Technical Complexity  
**Primary Processes**: Select a model, Reveal entity properties, Highlight boundaries for a link, Continue to another model

### Map Maintenance
Keeping the web page in step with the Org model document

**Key Entities**:   
**Core Concepts**: Map Update  
**Primary Processes**: Refresh map after document change

## Entities

### OrgModelDocument *(ENT-001)*
**Domain Area**: Org Model Content  
**Description**: The orgModel content the map is generated from: for each process, its hierarchy-metadata.json (the model tree, DD-004) plus the collaboration.md and domain-model.md files of each model folder.  
**Confidence**: 0.75

**Attributes**:
- `document_id` (identifier): Identifies the orgModel process [public]
- `hierarchy_metadata_path` (string): Path to the process's hierarchy-metadata.json, the source of the model tree [public]
- `last_modified` (datetime): last_updated value of hierarchy-metadata.json [public]

**Operations**:
- `getModels()` → Model[]: List the models the document describes [public]
- `hasChangedSince(timestamp)` → boolean: Tell whether the document changed after a given time [public]

**Source References**: [R-001], [R-020]

### Model *(ENT-002)*
**Domain Area**: Org Model Content  
**Description**: A model in the Org model hierarchy: a process root or a decomposed control participant, read from hierarchy-metadata.json (DD-004). A model can contain submodels and boundaries.  
**Confidence**: 0.85

**Attributes**:
- `model_id` (identifier): Unique model identifier [public]
- `name` (string): Display name [public]
- `level` (ModelLevel): The hierarchy level the model sits on [public]
- `parent_model` (Model): The model this one is a submodel of; empty at the top level [public]
- `submodels` (Model[]): Models nested inside this one [public]

**Operations**:
- `getSubmodels()` → Model[]: List nested models [public]
- `getBoundaries()` → Boundary[]: List the boundaries inside this model [public]
- `getRelatedModels()` → Model[]: List models related to this one (meaning of 'related' is open, OQ-3) [public]

**Source References**: [R-001], [R-002], [R-004], [R-009], [R-010], [R-016]

### ModelLevel *(ENT-003)*
**Domain Area**: Org Model Content  
**Description**: One level of the model hierarchy; groups the models at the same depth. Derived from each node's level value in hierarchy-metadata.json, not stored separately (DD-005).  
**Confidence**: 0.8

**Attributes**:
- `level_number` (integer): Depth in the hierarchy, 0 at the top [public]
- `models` (Model[]): Models on this level [public]

**Operations**:
- `getModels()` → Model[]: List models on this level [public]

**Source References**: [R-002], [R-003], [R-004], [R-005], [R-006]

### Boundary *(ENT-004)*
**Domain Area**: Org Model Content  
**Description**: A box boundary from a model's collaboration diagram (a Mermaid `box ... end` block) that groups participants under a named system boundary. On the map it contains the business entities placed inside that box. Decided 2026-12-10 (domain-alignment CONF-001).  
**Confidence**: 0.9

**Attributes**:
- `boundary_id` (identifier): Unique boundary identifier [public]
- `name` (string): Box label from the collaboration diagram [public]
- `model` (Model): Model whose collaboration diagram declares the box [public]
- `entities` (Entity[]): Business entities (entity-type participants) inside the box [public]

**Operations**:
- `containsEntity(entity)` → boolean: Tell whether an entity is inside this boundary [public]

**Source References**: [R-003], [R-011], [R-014], [R-015]

### Entity *(ENT-005)*
**Domain Area**: Org Model Content  
**Description**: A business entity: a collaboration-diagram participant with the `entity` participant stereotype (one of actor, boundary, control, entity), placed inside a box boundary. Actor, boundary and control participants are not entities. Decided 2026-12-10 (domain-alignment CONF-002).  
**Confidence**: 0.9

**Attributes**:
- `entity_id` (identifier): Unique entity identifier [public]
- `name` (string): Participant name from the collaboration diagram [public]
- `stereotype` (enumeration): Participant stereotype; always 'entity' for a map entity [entity] [public]
- `boundary` (Boundary): Box boundary that contains the entity [public]
- `properties` (Property[]): Details revealed when the entity is selected [public]

**Operations**:
- `getProperties()` → Property[]: List the entity's properties [public]

**Source References**: [R-005], [R-013], [R-014], [R-015]

### Property *(ENT-006)*
**Domain Area**: Org Model Content  
**Description**: A named detail of a business entity, revealed when the entity is selected. Taken from the attributes of the domain-model class with the same name as the entity. Decided 2026-12-10.  
**Confidence**: 0.85

**Attributes**:
- `name` (string): Property name [public]
- `value_type` (string): Type or value of the property [public]
- `description` (string): Plain-language explanation [public]

**Source References**: [R-013]

### Relationship *(ENT-007)*
**Domain Area**: Org Model Content  
**Description**: A link between two business entities, drawn as a relationship line. When the two entities are in different box boundaries it is a cross-boundary link. Links are taken from the domain model: the class-diagram relationships between the classes matching the two entities (not collaboration messages). Decided 2026-12-10.  
**Confidence**: 0.85

**Attributes**:
- `relationship_id` (identifier): Unique relationship identifier [public]
- `source_entity` (Entity): Entity the link starts from [public]
- `target_entity` (Entity): Entity the link goes to [public]
- `label` (string): Description of the link [public]

**Operations**:
- `isCrossBoundary()` → boolean: True when the two entities are in different boundaries [public]
- `getContainingBoundaries()` → Boundary[]: Return the boundaries that contain the two linked entities [public]

**Source References**: [R-006], [R-012], [R-014], [R-015]

### OrgModelMap *(ENT-008)*
**Domain Area**: Map Presentation & Exploration  
**Description**: The interactive web page that presents the Org model as a navigable visual map with two connected views.  
**Confidence**: 0.85

**Attributes**:
- `source_document` (OrgModelDocument): Document the map's content comes from [public]
- `generated_at` (datetime): When the map content was last refreshed from the document [public]

**Operations**:
- `load(document)` → void: Build the map content from the Org model document [public]
- `refresh()` → void: Bring the map up to date after the document changes [public]

**Source References**: [R-001], [R-007], [R-020], [R-021]

### HierarchyView *(ENT-009)*
**Domain Area**: Map Presentation & Exploration  
**Description**: The model tree that presents the models in levels, shown alongside the relationship view.  
**Confidence**: 0.85

**Attributes**:
- `expanded_levels` (ModelLevel[]): Levels currently expanded in the tree [public]

**Operations**:
- `selectModel(model)` → void: Select a model from the tree [public]
- `toggleLevel(level)` → void: Expand or collapse a level [public]

**Source References**: [R-002], [R-007], [R-008]

### RelationshipView *(ENT-010)*
**Domain Area**: Map Presentation & Exploration  
**Description**: The companion view that shows a level's boundaries, submodels, entities and relationships as bubbles and lines.  
**Confidence**: 0.85

**Attributes**:
- `current_level` (ModelLevel): Level currently displayed [public]

**Operations**:
- `focusModel(model)` → void: Enlarge the selected model and shrink related models while keeping boundaries and lines visible [public]
- `showEntityProperties(entity)` → void: Reveal a selected entity's properties [public]
- `highlightBoundaries(relationship)` → void: Highlight the boundaries containing both ends of a selected cross-boundary link [public]

**Source References**: [R-003], [R-004], [R-005], [R-006], [R-009], [R-010], [R-011], [R-012], [R-013], [R-015]

### ModelBubble *(ENT-011)*
**Domain Area**: Map Presentation & Exploration  
**Description**: The visual shape representing a model in the relationship view; it grows when the model is selected and shrinks when a related model is selected.  
**Confidence**: 0.8

**Attributes**:
- `model` (Model): Model the bubble represents [public]
- `size_state` (enumeration): Current size [normal, enlarged, shrunk] [public]

**Operations**:
- `enlarge()` → void: Grow the bubble for the selected model [public]
- `shrink()` → void: Shrink the bubble into the shared level [public]

**Source References**: [R-009], [R-010]

### ExplorationState *(ENT-012)*
**Domain Area**: Map Presentation & Exploration  
**Description**: What the user currently has selected and highlighted; shared by both views so exploration can continue without starting over.  
**Confidence**: 0.6

**Attributes**:
- `selected_model` (Model): Model in focus [public]
- `selected_entity` (Entity): Entity whose properties are shown [public]
- `selected_link` (Relationship): Cross-boundary link selected [public]
- `highlighted_boundaries` (Boundary[]): Boundaries currently highlighted [public]

**Operations**:
- `select(item)` → void: Change the current selection and update highlights [public]
- `clear()` → void: Clear the selection [public]

**Source References**: [R-008], [R-013], [R-015], [R-016]

## Business Concepts

### Model Hierarchy *(CON-001)*
**Domain Area**: Org Model Content  
**Definition**: The arrangement of models into levels, with submodels nested inside parent models.  
**Synonyms**: model tree, levels  
**Source References**: [R-002], [R-004]

### Collaboration Diagram *(CON-002)*
**Domain Area**: Org Model Content  
**Definition**: The diagram in the Org model document that shows boundaries, participants and their interactions; one of the two sources the map visualizes.  
**Synonyms**: —  
**Source References**: [R-001]

### Cross-Boundary Link *(CON-003)*
**Domain Area**: Org Model Content  
**Definition**: A relationship between two business entities that sit in different box boundaries; selecting it highlights both boxes.  
**Synonyms**: cross-boundary relationship  
**Source References**: [R-014], [R-015]

### Progressive Exploration *(CON-004)*
**Domain Area**: Map Presentation & Exploration  
**Definition**: Moving step by step from model to entity to property and across links, then on to another model.  
**Synonyms**: drill-down  
**Source References**: [R-009], [R-013], [R-015], [R-016]

### Focus and Context *(CON-005)*
**Domain Area**: Map Presentation & Exploration  
**Definition**: Enlarging what is selected while related items shrink but boundaries and relationship lines stay visible.  
**Synonyms**: focus+context  
**Source References**: [R-009], [R-010], [R-011], [R-012]

### Game-like Interaction *(CON-006)*
**Domain Area**: Map Presentation & Exploration  
**Definition**: An active, engaging feel to the interaction that remains easy to operate.  
**Synonyms**: engaging, playful  
**Source References**: [R-017], [R-018]

### Low Technical Complexity *(CON-007)*
**Domain Area**: Map Presentation & Exploration  
**Definition**: Showing model structure and relationships clearly without unnecessary technical detail.  
**Synonyms**: not technically heavy  
**Source References**: [R-019]

### Map Update *(CON-008)*
**Domain Area**: Map Maintenance  
**Definition**: Bringing the web page up to date when the Org model document changes; the mechanism is not yet defined.  
**Synonyms**: content synchronization, refresh  
**Source References**: [R-020]

## Terminology Glossary

| Term | Definition | Domain Area | Context |
|------|------------|-------------|---------|
| Org model | The organization's set of process and domain models | Org Model Content | Subject matter of the map |
| Org model document | The source document containing the models' hierarchy and collaboration diagrams | Org Model Content | Input the map is built from |
| Org Model Map | The interactive web page that visualizes the Org model | Map Presentation & Exploration | The product being built |
| Model | One node in the model hierarchy | Org Model Content | Selectable as a bubble or in the tree |
| Submodel | A model nested inside another model | Org Model Content | Shown in the relationship view |
| Model level | One depth of the model hierarchy | Org Model Content | Rows of the tree; the shared level related models shrink into |
| Boundary | A box boundary (Mermaid box ... end block) in a collaboration diagram | Org Model Content | Stays visible; highlighted for cross-boundary links |
| Entity | A business entity: a participant with the entity stereotype | Org Model Content | Shown inside its box boundary; selecting it reveals its properties |
| Property | A detail of a business entity: an attribute of the matching domain-model class | Org Model Content | Revealed on entity selection |
| Relationship line | The drawn line for a relationship between entities | Map Presentation & Exploration | Stays visible during focus |
| Cross-boundary link | A relationship between business entities in different box boundaries | Org Model Content | Selecting it highlights both boundaries |
| Hierarchy view | The model tree showing models in levels | Map Presentation & Exploration | One of the two views |
| Relationship view | The view showing boundaries, submodels, entities and relationships | Map Presentation & Exploration | One of the two views |
| Bubble | The shape representing a model in the relationship view | Map Presentation & Exploration | Enlarges on selection, shrinks when another model is selected |
| Model landscape | The whole set of models and their relationships | Map Presentation & Exploration | What both views navigate |

## Entity Relationships

### OrgModelDocument ↔ Model *(REL-001)*
**Type**: Composition (one-to-many)  
**Description**: The document describes the models  
**Source**: [R-001]

### Model ↔ Model *(REL-002)*
**Type**: Composition (one-to-many)  
**Description**: A model contains submodels  
**Source**: [R-004]

### ModelLevel ↔ Model *(REL-003)*
**Type**: Aggregation (one-to-many)  
**Description**: A level groups the models at the same depth  
**Source**: [R-002]

### Model ↔ Boundary *(REL-004)*
**Type**: Composition (one-to-many)  
**Description**: A model's collaboration diagram declares box boundaries  
**Source**: [R-003]

### Boundary ↔ Entity *(REL-005)*
**Type**: Composition (one-to-many)  
**Description**: A box boundary contains business entities (entity-type participants)  
**Source**: [R-005], [R-015]

### Entity ↔ Property *(REL-006)*
**Type**: Composition (one-to-many)  
**Description**: An entity has properties  
**Source**: [R-013]

### Relationship ↔ Entity *(REL-007)*
**Type**: Association (many-to-one)  
**Description**: A relationship starts at a source entity  
**Source**: [R-006], [R-014]

### Relationship ↔ Entity *(REL-008)*
**Type**: Association (many-to-one)  
**Description**: A relationship ends at a target entity  
**Source**: [R-006], [R-014]

### Model ↔ Model *(REL-009)*
**Type**: Association (many-to-many)  
**Description**: A model is related to other models (meaning of 'related' open, OQ-3)  
**Source**: [R-010]

### OrgModelMap ↔ OrgModelDocument *(REL-010)*
**Type**: Dependency (many-to-one)  
**Description**: The map is built from and refreshed from the document  
**Source**: [R-001], [R-020]

### OrgModelMap ↔ HierarchyView *(REL-011)*
**Type**: Composition (one-to-one)  
**Description**: The map has a hierarchy view  
**Source**: [R-002], [R-007]

### OrgModelMap ↔ RelationshipView *(REL-012)*
**Type**: Composition (one-to-one)  
**Description**: The map has a relationship view  
**Source**: [R-003], [R-007]

### RelationshipView ↔ ModelBubble *(REL-013)*
**Type**: Composition (one-to-many)  
**Description**: The relationship view displays model bubbles  
**Source**: [R-009]

### ModelBubble ↔ Model *(REL-014)*
**Type**: Association (one-to-one)  
**Description**: A bubble represents one model  
**Source**: [R-009]

### HierarchyView ↔ ExplorationState *(REL-015)*
**Type**: Association (many-to-one)  
**Description**: Both views read and update the shared selection  
**Source**: [R-008], [R-016]

### RelationshipView ↔ ExplorationState *(REL-016)*
**Type**: Association (many-to-one)  
**Description**: Both views read and update the shared selection  
**Source**: [R-008], [R-016]

---
**Traceability**: Extracted from requirements [R-001, R-002, R-003, R-004, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-012, R-013, R-014, R-015, R-016, R-017, R-018, R-019, R-020, R-021]  
**Confidence Score**: 0.79/1.0  
**Generated**: 2026-12-10T00:00:00Z
