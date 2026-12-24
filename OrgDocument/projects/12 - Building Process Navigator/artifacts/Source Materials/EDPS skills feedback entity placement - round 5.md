# EDPS skills feedback: entity placement

Dec 24, 2026

Your latest update resolved our earlier feedback, and the full test suite now passes in our repository. One point remains, in `place_classes.py`.

**References that name no project can become ambiguous when copies are merged.** Projects can number their requirements independently, so `R-005` may mean different things in two projects. If one copy of a class cites `PRJ-02 R-005` and another cites `R-005`, the merged cell reads “PRJ-02 R-005, R-005”. A reader cannot tell which project the second one belongs to, and no `MANUAL` line reports it.

- **Cause:** a reference is copied as written. The project named in the model it came from, for example on its “Source Requirements” line, is not carried with it.
- **Suggested fix:** add the project when the source model states it. Otherwise, report the reference as `MANUAL` when a merge mixes references with and without a project.
- **Suggested rule:** when a process draws on more than one project, every reference names its project. A validation check could enforce this.
