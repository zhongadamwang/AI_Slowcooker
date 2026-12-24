<!-- Identifier: V-06 -->

# 06 - Process, Change and Model Integration Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Process, Change and Model Integration** | The parent skill group (participant `ChangeIntegration` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Project Owner** | Accepts or rejects changes |  | Actor; see model 01 |
| **Change Recording** | Recording a change with `edps-change-management` | Change Management | Control |
| **Impact Analysis** | Tracing a change through the hierarchy with `edps-change-impact-analysis` | Change Impact Analysis | Control |
| **Process Merge Planning** | Planning where new processes fit with `edps-process-merge` |  | Control |
| **Top Requirements Update** | Finding top-level requirements and planning updates with `edps-process-findtopandupdate` |  | Control |
| **Integration Planning** | Planning concept integration with `edps-model-integration` |  | Control |
| **Org Model Update** | Applying accepted changes with `edps-orgmodel-update` |  | Control |
| **Domain Concepts** | A project's concepts, alignment and proposals |  | Class DomainConcepts; model 01 |
| **Org Model** | The organization's process models |  | Class OrgModel; model 01 |
| **Change Record** | A numbered document recording one change and its decision |  | Class ChangeRecord |
| **Impact Report** | The traced impact and risk of a change |  | Class ImpactReport |
| **Process Merge Plan** | Where a project's new processes fit the existing models |  | Class ProcessMergePlan |
| **Org Model Update Plan** | The model changes proposed for top-level requirements |  | Class OrgModelUpdatePlan |
| **Integration Plan** | Where each new or aligned concept goes in the models |  | Class IntegrationPlan |
| **Risk Level** | NONE, LOW, MEDIUM, HIGH or CRITICAL severity of a change's impact |  | Class RiskLevel |
| **Change Classification** | The change type of a record, such as REQ-CHG, SCOPE-CHG or SKILL-CHG |  |  |
| **What-If Mode** | Impact analysis that reports without changing anything |  |  |
