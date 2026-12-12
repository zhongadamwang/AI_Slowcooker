# T09 Walkthrough — Following the Conversion Guide on an Old-Named Tree

**Date**: 2026-12-11
**Tree**: the whole repository as it was before PRJ-09 (commit `c1e0cf1`). Both model trees there have old names: `orgModel` with 3 processes, and PRJ-08's `test-orgModel` with a process and one sub-model. It was exported to a scratch folder.

The [conversion guide](../Documentation/conversion-guide.md) was followed step by step, using its commands exactly as written. No other help was used.

| Guide step | Result |
|---|---|
| Before you start 1: get the new skills | `.github/skills` replaced with this branch's skills |
| Before you start 2: commit | New git repository committed; working tree clean |
| Step 1: preview | Exit 0. No file changed apart from the report. The summary listed 3 renames, 18 JSON paths and 20 links, with no Blocked section |
| Step 2: apply | Exit 0. All four checks listed: links still resolve, names found, every sub-model linked, a second run changes nothing |
| Step 3.1: other trees | PRJ-08 `test-orgModel` previewed (exit 0) and applied (exit 0) |
| Step 3.2: path check | HN-5 PASS on both trees |
| Step 3.3: rebuild pages | Org Model Map page written. Its warnings about missing domain-model classes are the same as before conversion |
| Step 3.4: text by hand | The `grep` found the expected places: the `instructions.md` examples, two orgModel `02` notes and `screen-generateinventory/SKILL.md:154`. It also matched `projects.md`, project folder names and test fixtures. The guide now says these can be left alone |
| Step 3.5: commit | Git sees 38 renames, 17 modified, 11 added and 1 deleted file. The deleted file is a regenerated index that git paired differently |

**Changes made because of the walkthrough:**
- The guide now names the third blocking problem, `cannot place the Decomposition comment`.
- The guide now says which matches of the step 3.4 search can be left alone.
- The search found `screen-generateinventory/SKILL.md:154`, which was missed in T07. It is now fixed in the repository.
