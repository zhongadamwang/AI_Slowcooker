<!-- Identifier: C-08 -->

# 08 - Orchestration and Meta Boundary — Level 1

**Parent Process**: [01 - EDPS Skill Development Process](../collaboration.md)
**Hierarchy Level**: 1
**Decomposed From**: `OrchestrationMeta` (01 - EDPS Skill Development Process)
**Diagram Status**: Generated 2026-12-13 (PRJ-10 T05)
**Source Requirements**: PRJ-10 R-014 to R-019, R-025 to R-028; [target structure](../../../projects/10%20-%20Building%20Skills%20Iteration%207/artifacts/Analysis/target-structure.md) section 4

## Participants

- **Developer** (actor): Runs the iteration project and asks for this work through Orchestration and Meta.
- **Orchestration and Meta** (actor): The parent skill group in [01](../collaboration.md). It passes the Developer's requests to the AI Assistant and the results back (edps-hierarchy-validation HV-2; PRJ-10 DD-008).
- **AI Assistant** (boundary): The role that runs the skills for the Developer (DD-003).
- **Skill Navigation** (control): `edps-skill-navigator`: recommends skills and the next step.
- **Workflow Orchestration** (control): `edps-workflow-orchestrator`: runs a workflow across sessions.
- **Skill Creation** (control): `skill-creator`: creates or changes a skill.
- **Skill Registry** (entity): The skill catalogue, `.github/skills/README.md`.
- **Project Record** (entity): The project being worked on.
- **Project State** (entity): `project-state.json`, a workflow's saved progress.
- **AI Agent Skill** (entity): A skill's folder: SKILL.md, scripts and gate.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: Developer=actor, OrchestrationMeta=actor | AIAssistant=boundary | SkillNavigation=control, WorkflowOrchestration=control, SkillCreation=control | SkillRegistry=entity, ProjectRecord=entity, ProjectState=entity, AIAgentSkill=entity
    participant Developer@{ "type": "actor", "label": "Developer" }
    participant OrchestrationMeta@{ "type": "actor", "label": "Orchestration and Meta" }

    box Orchestration and Meta
        participant AIAssistant@{ "type": "boundary", "label": "AI Assistant" }
        participant SkillNavigation@{ "type": "control", "label": "Skill Navigation" }
        %% Disposition: SkillNavigation → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant WorkflowOrchestration@{ "type": "control", "label": "Workflow Orchestration" }
        %% Disposition: WorkflowOrchestration → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant SkillCreation@{ "type": "control", "label": "Skill Creation" }
        %% Disposition: SkillCreation → leaf-by-decision — one skill; not decomposed further (PRJ-10 DD-005)
        participant SkillRegistry@{ "type": "entity", "label": "Skill Registry" }
        participant ProjectRecord@{ "type": "entity", "label": "Project Record" }
        participant ProjectState@{ "type": "entity", "label": "Project State" }
        participant AIAgentSkill@{ "type": "entity", "label": "AI Agent Skill" }
    end

    Developer->>OrchestrationMeta: Ask what to do next
    OrchestrationMeta->>AIAssistant: Ask what to do next
    AIAssistant->>SkillNavigation: Recommend skills
    SkillNavigation->>SkillRegistry: Read the catalogue
    SkillNavigation->>ProjectRecord: Read the project's outputs
    AIAssistant-->>OrchestrationMeta: Recommended sequence and next step
    OrchestrationMeta-->>Developer: Recommended sequence and next step
    Developer->>OrchestrationMeta: Run the workflow
    OrchestrationMeta->>AIAssistant: Run the workflow
    AIAssistant->>WorkflowOrchestration: Run the archetype's skills
    loop Each skill in the workflow
        WorkflowOrchestration->>AIAgentSkill: Run the skill and its gate
        WorkflowOrchestration->>ProjectState: Save progress
    end
    opt A new or changed skill is needed
        Developer->>OrchestrationMeta: Create the skill
        OrchestrationMeta->>AIAssistant: Create the skill
        AIAssistant->>SkillCreation: Write the skill
        SkillCreation->>AIAgentSkill: Write SKILL.md, scripts and gate
        SkillCreation->>SkillRegistry: Add it to the catalogue
    end
    AIAssistant-->>OrchestrationMeta: Workflow done, or stopped at a gate
    OrchestrationMeta-->>Developer: Workflow done, or stopped at a gate
```

## Key Interactions

- The Developer's requests reach this level through **Orchestration and Meta**, the parent skill group, which hands them to the AI Assistant (HV-2).
- **Skill Navigation** only recommends; **Workflow Orchestration** runs and stops at the first failed gate.
- **Project State** lets a workflow resume in a later session.
- A new skill is added to the **Skill Registry** so the navigator can recommend it.
