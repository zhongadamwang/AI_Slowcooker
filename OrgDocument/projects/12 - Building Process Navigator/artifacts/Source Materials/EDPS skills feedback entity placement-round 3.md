# EDPS skills feedback: entity placement

Dec 24, 2026

Your two latest updates resolved our earlier feedback, and our process models now pass all the hierarchy and entity placement checks. Four points remain. The first three concern `place_classes.py`, which can still lose text or references when it merges copies of a class. The fourth is a test that fails outside your own repository.

1. **Text is lost when column headings differ.** Cells are merged by exact heading. If one entities table says “Definition” and another says “What it is”, the text is not carried over. A class that had no row in its home can end up with a blank description and source, and no `MANUAL` line reports it. Suggested fix: treat equivalent headings as the same column, and report any text that has no matching column.
2. **References are lost when the home table has no source column.** The references in the other copies are dropped without a warning. Suggested fix: add the column, or report the references as `MANUAL`.
3. **Reference ranges are broken up.** A range such as “R-010 to R-016” can become “R-010, R-016”, which loses the numbers between. Project prefixes such as “PRJ-01” are also collected as if they were requirement references. Suggested fix: keep ranges whole, and keep a project prefix with the reference it qualifies.
4. **One map test still expects a process folder `01`.** `RealSceneTest.test_only_business_entities_are_drawn` in `org-model-map` fails in a repository without that folder. Suggested fix: use the first process in the index, or skip the test when `01` is missing.
