# EDPS skills feedback: entity placement

Dec 24, 2026

Your latest update resolved our earlier feedback, and the full test suite now passes in our repository. One point remains, in `place_classes.py`.

**References with a two-part prefix are cut short.** When copies of a class are merged, an id such as `SCOPE-ABC-001` is picked up as `ABC-001`. The home then cites an id that does not exist, and no `MANUAL` line reports it.

- **Cause:** the `REF_ID` pattern allows only one prefix part before the number, so the match starts after the first hyphen.
- **Suggested fix:** allow several prefix parts, still leave out a project id on its own, and add a test for a two-part prefix.
