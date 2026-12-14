<!-- Identifier: T-05-02 -->

# 02 - Use-Case and UI Models Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). 

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-ucui-001](test-cases/tc-ucui-001.md) | A boundary marked unknown is refused until its type is declared | 1. Check the boundary type | Functional | Planned |
| [tc-ucui-002](test-cases/tc-ucui-002.md) | The use-case model traces every use case to a requirement and its actors to the boundary | 2. Generate the use-case model | Functional | Planned |
| [tc-ucui-003](test-cases/tc-ucui-003.md) | A UI model is made only for a software boundary | 3. Generate the UI model | Functional | Planned |
| [tc-ucui-004](test-cases/tc-ucui-004.md) | Every UI model entry aggregates domain entities of its own boundary | 3. Generate the UI model | Functional | Planned |
| [tc-ucui-005](test-cases/tc-ucui-005.md) | The alignment check passes when the domain, use-case and UI models agree, and names each mismatch when they do not | 4. Validate alignment | Functional | Planned |
