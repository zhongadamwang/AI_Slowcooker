# EDPS skills feedback: entity placement

Dec 24, 2026

Your latest update resolved our earlier feedback. References now keep their project when copies are merged, and the new HT-1 check found references we had missed. Two points remain.

1. **HT-1 does not read bracketed references correctly.** The `diagram-generatecollaboration` templates write references in brackets, such as `[R-001], [R-003]`. With a project in front, `PRJ-01 [R-001]` is still reported as naming no project. A bracketed range such as `[R-001]–[R-007]` is read as two separate references, so the numbers between are missed.
   - **Cause:** the `REF` pattern in `build_metadata.py` does not allow a bracket between the project and the id, or between the two ends of a range.
   - **Suggested fix:** accept brackets in both places, and add tests for both. Show the project-named form in the templates, so new models pass HT-1.
2. **The `hierarchy-validation` description is too long.** It has 1,115 characters, and the suite’s structure check allows 1,024. This is the only failure in the full test suite (104 of 105 pass).
   - **Suggested fix:** shorten the description in `SKILL.md`, and run the structure check before each release.
