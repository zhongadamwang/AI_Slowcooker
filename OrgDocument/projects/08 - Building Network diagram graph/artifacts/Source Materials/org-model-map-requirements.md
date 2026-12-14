# Org Model Map: An Interactive Visual Guide to Model Hierarchies and Relationships
## Core Synopsis

The proposed Org experience is an interactive map that turns the model document’s hierarchy and collaboration diagrams into a navigable visual system. A hierarchy tree would sit alongside a view of model levels, boundaries, and submodels; selecting a model would expand it while related models recede, making their relationships easier to see without overwhelming the user with technical detail. Users could then drill into entities and properties, and follow cross-boundary links to highlight the boundaries containing the connected entities. The strategic value is not simply a more engaging diagram: it is a visual way to explore how the models fit together, with a game-like feel and a practical path to updating the web page when the source document changes. The concept is clear, but the transcript does not define the source-document format or update process.

## Org Model Map: Structure and Interaction

### The Map’s Core Structure
- **Hierarchy view:** A model tree presents the models in levels.
- **Relationship view:** A companion view shows each level’s boundaries, submodels, entities, and relationships.
- **Connected system:** The two views provide complementary ways to navigate the same model landscape.

### Progressive Exploration
- Selecting a model enlarges its bubble while related models shrink into a shared level.
- Boundaries and relationship lines remain visible to preserve context.
- Selecting an entity reveals its properties.
- A link between entities across boundaries can be selected to highlight the boundaries containing both entities.
- Users can continue by selecting another model to explore.

### Design Constraint: Engaging, Not Technically Heavy
The interaction should feel active and game-like, while remaining easy to operate. The map should make model structure and relationships clearer, not expose unnecessary technical complexity.

### Maintenance Requirement
The web page should be straightforward to update when the Org model document changes. The transcript identifies this as a requirement but does not specify how the document will feed updates into the page.
