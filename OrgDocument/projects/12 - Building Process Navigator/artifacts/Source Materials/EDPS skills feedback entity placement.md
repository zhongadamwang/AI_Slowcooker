# EDPS skills feedback: entity placement

Dec 23, 2026

We use the EDPS skills to maintain a process hierarchy five levels deep. The entity carry-down rule (HE-3) makes parent domain models collect every class of their sub-domains, which breaks the self-contained principle we expect from EDPS. We changed the rule and its checker locally and suggest the same change upstream. The attached `edps-entity-placement.patch` holds the edits.

## The problem

`documentation-automation` Step 6 copies each class a decomposed control owns into the sub-model and leaves it in the parent. `hierarchy-validation` HE-3 then fails any class that is not in both places. The effects grow with depth:

- **The root lists everything.** In our largest process the root domain model held 67 classes. Under the self-contained rule it needs 22.
- **Definitions multiply and drift.** 80 distinct classes took up 207 table rows. One class was defined at five levels, and another had 12, 3 and 2 attributes in its different copies.
- **Real gaps go unnoticed.** Seven relationships between sub-domains were missing from the root, and every HC and HE rule still passed.
- **Participants need aliases.** The same entity cannot have the same name in parent and child (HV-5), so child copies get invented names such as `OrderRecord` for `Order`.

## The rule we propose

1. **One home.** Each class is defined in exactly one model: the lowest boundary that contains everything that uses it.
2. **Self-contained.** A parent shows a sub-domain’s class only when that class relates to a class outside the sub-domain. It is shown by name only, in an `Exposed from Sub-Domains` table with a link to its home and the reason.
3. **Crossing relationships are stated where they cross.** A relationship between classes with different homes is drawn in the lowest model that contains both.

Decomposing a control therefore moves its classes down instead of copying them.

## What we changed

| Skill | Change |
| --- | --- |
| `hierarchy-management` | New `references/entity-placement.md`, the authority for the rule, linked from `SKILL.md` |
| `hierarchy-validation` | HE-3 Entity Carry-Down replaced by HE-3 Single Home; HE-4 Justified Exposure and HE-5 Cross-Boundary Relationship added; new `--homes` option lists the home of each class; tests updated and added |
| `edps-compliance` | HE-4 and HE-5 added to Group D; `COMPLIANT` needs HE-3, HE-4 and HE-5; version 1.3.0, report schema 1.2 |
| `edps-workflow-orchestrator` | `run_gate.py` and the gate schema accept HE-4 and HE-5 |
| `documentation-automation`, `orgmodel-update` | A note that the carry-down text is superseded; the steps themselves are not rewritten |

**This is a breaking change.** Any hierarchy built with carry-down passes today and will fail HE-3 and HE-4 until its classes are moved. HE-3 keeps its ID but changes its meaning, so you may prefer new rule IDs.

## What is still open

We have not changed these. They need an upstream decision:

- **`documentation-automation` Step 6** still describes copying, in its template, carry-down section and checklist.
- **`orgmodel-update`** works at the process root and does not go into sub-model folders, so new classes enter at the top rather than in their home.
- **`domain-alignentities` and `model-integration`** do not say which boundary a new class belongs to.
- **`hierarchy-management`** has no step that moves classes when a control is decomposed. Its metadata schema still has `carry_down_exclusions` and does not read the new table.
- **`org-model-map`** looks up an entity’s class only in its own model and the models above it.
- **`model-validatealignment`** resolves UI model references only in the same boundary. A screen that spans sub-domains needs a way to name a class with its home.

## Limits of the new checker

- When a class is defined more than once, its home is a suggestion based on owners and collaboration messages. A missing message gives a wrong suggestion, so the model’s owner decides.
- Class names are compared within one process only.
- We tested it on two processes and with the updated unit tests. No complete hierarchy has been converted to the new rule yet.

## Other issues we found

- **Tests depend on your own orgModel.** `org-model-map`’s `UpdateStepTest` expects a process folder `01` and fails in a repository without one. The real-orgModel test in `hierarchy-validation` is tied to a fixed baseline and is skipped elsewhere.
- **`INDEX.md` contains an absolute path** from a development computer, in the link to `skill-creator` near the end of the file.
- **Compiled Python files** (`__pycache__`) were among the skill files in our repository. If they came from the distribution, please exclude them.

## Applying the patch

The patch expects the skills at `.github/skills/<skill>/` and was made against the copy we last synced, so later upstream edits may conflict. From the repository root:

```bash
git apply --check edps-entity-placement.patch
git apply edps-entity-placement.patch
```
