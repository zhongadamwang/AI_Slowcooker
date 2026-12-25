<!-- Identifier: V-07 -->

# 07 - Compliance and Validation Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Compliance and Validation** | The parent skill group (participant `ComplianceValidation` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Hierarchy Validation Check** | Checking the model hierarchy with `edps-hierarchy-validation` | Hierarchy Validation | Control |
| **Compliance Check** | Scoring EDPS compliance with `edps-compliance` | EDPS Compliance | Control |
| **Suite Testing** | Running the skill suite's checks with `edps-integration-testing` |  | Control |
| **Org Model** | The organization's process models |  | Class OrgModel; model 01 |
| **AI Agent Skill** | One skill of the suite |  | Class AIAgentSkill; model 01 |
| **Check Report** | The result of a gate, test or model check |  | Class CheckReport; model 01 |
| **Hierarchy Validation Report** | The HV, HX and HN results for a tree |  | Class HierarchyValidationReport |
| **Compliance Report** | A tree's EDPS compliance score, failures and remediation |  | Class ComplianceReport |
| **Integration Test Report** | The suite's passed and failed checks |  | Class IntegrationTestReport |
| **Validation Group** | HV type consistency, HX cross-reference, HN naming and structure |  | Class ValidationGroup |
| **Compliance Group** | Group A boundary, B hierarchy, C evolutionary practice |  | Class ComplianceGroup |
