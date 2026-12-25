# Model Folder Naming Conversion

`scripts/convert_naming.py` converts a model tree made with earlier skill versions to index-only folder names, and renames its use-case scripts to `UC-[###].md`. It implements section 8 of the PRJ-09 naming convention and DD-011.

## What it recognises

| Folder | Old name | New name |
|---|---|---|
| Process folder (in the orgModel folder, or the tree itself) | `[NN] - [Process Name]` | `[NN]` |
| Sub-model folder (in a process or sub-model folder) | `[NN]-[Name]Boundary` | `[NN]` |
| Use-case script (in a model's `use-case-scripts/`) | `UC-[###]-[slug].md` | `UC-[###].md` |

Folders already named `[NN]` are walked too, so a half-converted tree finishes converting. Other folders (`test-cases`, kebab-case example trees) are not walked as models; in `use-case-scripts` only old-named scripts are renamed.

## What it changes

| Change | Where | Rule |
|---|---|---|
| Rename | Every old-named model folder | To its two-digit number, deepest first. Two siblings with the same number stop the run |
| Script rename | Every old-named script in a model's `use-case-scripts/` | To `UC-[###].md`. Two scripts with the same number in one folder, or a `UC-[###].md` that already exists, stop the run |
| Markdown links | `.md` files in the tree and in every `--fix-links-in` folder | A relative link whose target passes through a renamed folder gets the new relative path. `%20` encoding and `<...>` links keep their form; anchors are kept. A link that already works from the file's new folder (for example `../main.md`) is not touched |
| Mermaid `click` paths | `.md` files | As links |
| Link text | `.md` files **inside the tree** | Text that is an old folder name (`[01-RecipeWorkflowBoundary]`) becomes `[NN] - [Name]`. Outside the tree only targets change, so records of finished work keep their wording |
| Script names in text | `.md` files **inside the tree** | Any mention of a renamed script's old file name (link text, table cells, code spans) becomes `UC-[###].md`. Outside the tree only link targets change |
| JSON paths | `.json` files (for example `hierarchy-metadata.json`, `hierarchy-index.json`, `project-metadata.json`) | Path strings, keys included (`script_ref` in `use-case-model.json` among them), relative to the file's folder or, for `OrgDocument/...` values such as `linked_orgmodel`, to the repository root. Only the string literal is replaced; formatting is kept |
| Headings | Each model `main.md` | `[NN] - ` goes in front of the first heading (`# RecipeWorkflow Boundary` becomes `# 01 - RecipeWorkflow Boundary`). A heading that already starts with a number is kept. A `main.md` without a heading gets `# [NN] - [Name]` after any leading HTML comments |
| Decomposition comments | Each parent `collaboration.md` | Every form (`%% decomposed: X → 01-XBoundary/collaboration.md`) becomes `%% Decomposition: X → NN/collaboration.md`. A missing comment is added after the participant's declaration; the participant comes from `folder-creation.log` or the metadata node whose `folder` is the sub-model. If neither names it, the run stops |
| Hierarchy Path | `**Hierarchy Path**` line in sub-model `main.md` | The number path from the process folder (`01/02`) |
| `folder-creation.log` | `CREATED` and `REMOVED` entries | The new folder number |
| Metadata and indexes | Each process, and the orgModel folder | Rebuilt with `edps-hierarchy-management/scripts/build_metadata.py` after the renames: `hierarchy-metadata.json`, the process `hierarchy-index.md`, and the orgModel `hierarchy-index.json` and `hierarchy-index.md`. For a single process folder, the orgModel index is rebuilt when the parent has one and no other process there still uses old names |

Existing `Boundary ID` values are kept, because other models refer to them.

## Model names

A model's name is taken, in order, from its `main.md` heading (without a leading `NN - `), the metadata (`root_process.name`, or the decomposed node's label plus ` Boundary`), and the old folder name (`01 - Order Process` gives `Order Process`; `01-OrderHandlingBoundary` gives `Order Handling Boundary`). After conversion the name is in the heading, so nothing that the folder name carried is lost.

## Checks after apply

1. Every relative link in the scanned Markdown files that resolved before the conversion still resolves. Links that were already broken are not counted. Generated index files are checked separately: every link in them must resolve.
2. Every model whose `main.md` had a heading has the same name afterwards.
3. The builder links every sub-model folder to its participant and finds `collaboration.md` in each.
4. Running the conversion again would change nothing.

Any failure is listed in the report and gives exit status 1.

## Not converted

- Generated `.html` pages: rebuild them (for example the Org Model Map) after converting.
- Project folder names (`[NN] - [Project Name]`) stay as they are.
- Illustrative paths that do not point at a real folder (for example examples in `OrgDocument/instructions.md`) are not links into the tree; update such text by hand.
- Mentions of old folder names in prose, outside links and the forms above, are left as written.
