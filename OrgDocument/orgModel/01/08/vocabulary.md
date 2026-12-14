<!-- Identifier: V-08 -->

# 08 - Orchestration and Meta Boundary — Vocabulary

Terms used in this folder. Terms shared across the stages (Developer, AI Assistant, Org Model and the other top-level artifacts) are also defined in [model 01's vocabulary](../vocabulary.md).

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **Developer** | Runs the iteration project |  | Actor; see model 01 |
| **Orchestration and Meta** | The parent skill group (participant `OrchestrationMeta` in 01), which passes the Developer's requests to this level |  | Actor; HV-2, DD-008 |
| **AI Assistant** | The role that runs the skills for the Developer |  | Boundary; DD-003 |
| **Skill Navigation** | Recommending skills with `edps-skill-navigator` | Skill Navigator | Control |
| **Workflow Orchestration** | Running multi-skill workflows with `edps-workflow-orchestrator` | Natural Language Orchestration | Control |
| **Skill Creation** | Creating or changing a skill with `skill-creator` | Skill Creator | Control |
| **Skill Registry** | The catalogue of skills in `.github/skills/README.md` | Skill catalogue | Class SkillRegistry |
| **Project Record** | A project's folders, plan, tracking and metadata |  | Class ProjectRecord; model 01 |
| **Project State** | A workflow's saved progress, so it can resume | Project context | Class ProjectState |
| **AI Agent Skill** | One skill of the suite |  | Class AIAgentSkill; model 01 |
| **Workflow Archetype** | Standard, rapid or compliance: which skills a workflow runs | Workflow template | Class WorkflowArchetype |
| **Context Awareness** | Using what a project already has to recommend the next step |  |  |
