# Entity Placement: the Self-Contained Rule

Where a business class is defined in a process hierarchy, and when another model may show it. This file is the authority for the rule; `hierarchy-validation` checks it as HE-3, HE-4 and HE-5.

## The Rule

1. **One home.** Every business class is defined in exactly one model of its process: the lowest boundary that contains everything that uses it. Only the home has the class's row in its entities table, its owner and its attributes.
2. **Self-contained.** A sub-domain keeps its classes to itself. A parent shows a sub-domain's class only when that class has a relationship to a class outside the sub-domain. A class with no such relationship does not appear in any model above its home.
3. **Crossing relationships are stated where they cross.** A relationship between classes with different homes is drawn in the lowest model that contains both homes.

Class names are unique within one process. Different processes are separate: the same name in two processes is not checked.

## Organization Master Data

Some classes set up the fundamental concepts that the whole process works with, such as a project record or the requirements. These are **organization master data**:

- They are defined in the process root's `domain-model.md`, in its entities table, with `Organization` in the `Owner` column. The organization owns them, not a participant, so they need no owning control or entity.
- Any model at any level references them directly: draw the class by name only (`class RequirementsSet:::entity`), and use it as an entity participant when the model's collaboration reads or writes it.
- A relationship between master data and another class is stated in the other class's home, the model that uses it, not in the root. Only a relationship between two master data classes is stated in the root.
- A relationship to master data never justifies showing a sub-domain's class in a model above its home (rule 2).
- `Organization` as an owner anywhere but the process root is not recorded, and HE-2 reports it.

## Finding the Home

Start at the highest model that uses the class and step down while only one sub-domain uses it:

| In this model, the class is | Then |
|---|---|
| Used by one control only, and that control is decomposed | Step into its sub-model and ask again |
| Used by two or more controls, by a leaf control, or by the entry boundary | This model is the home |
| Owned by a control with a `planned` disposition | This model is the home until the sub-model exists, then ask again |

The home's owner is a leaf control or an entity participant of that model, never a decomposed control; organization master data is owned by the organization. If a class belongs in a model whose controls are decomposed, because several of them use it, give it an entity participant there.

## Showing a Class from a Sub-Domain

A model that shows a class whose home is below it lists the class in this table, after its entities table:

```markdown
## Exposed from Sub-Domains

| Class | Home | Exposed because |
|-------|------|-----------------|
| Order | [01 - Order Handling Boundary](01/domain-model.md) | Invoice and Shipment relate to it |
```

- **Home** links to the `domain-model.md` that defines the class, not to a model in between.
- **Exposed because** names the related class or classes outside the sub-domain.
- In the class diagram, draw it without attributes or methods: `class Order:::entity`.
- Do not add it to the entities table and do not give it an owner.

Models between the home and the crossing point may show the class on the same terms, but need not.

A class whose home is above or beside a model may be drawn there for context, also without attributes. It needs no table row.

## When a Control Is Decomposed

Move, do not copy. For each class the control alone used, move its row, attributes, internal relationships and entity participant into the sub-model. Then keep in the parent only the classes that rule 2 allows, as references.

## Replaced Rule

Until 2026-12-23 a decomposed control's classes were *carried down*: copied into the sub-model while staying in the parent, with a `Carry-Down Exclusions` table for those left out. That is no longer valid. Do not add new `Carry-Down Exclusions` tables; existing ones have no effect on HE-3 to HE-5.

## Checking

```bash
python3 .github/skills/hierarchy-validation/scripts/check_decomposition_coverage.py --relaxed [process-folder]
python3 .github/skills/hierarchy-validation/scripts/check_decomposition_coverage.py --homes [process-folder]
```

`--homes` lists every class under its home. A `^` marks organization master data. A `*` marks a home that is only suggested, because the class is defined more than once or sits above its home. Suggestions come from owners and from the messages in the collaboration diagrams, so a missing or wrong message gives a wrong suggestion: the model's owner decides.
