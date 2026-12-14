<!-- Identifier: V-01 -->

# 01 - EDPS Skill Development Process — Vocabulary

Terms used at this level. Each child model's vocabulary defines its own terms.

| Term | Definition | Synonyms | Notes |
|---|---|---|---|
| **EDPS** | Evolutionary Development Process System: the organization's method and its skill suite | | |
| **AI Agent Skill** | A packaged capability an AI assistant runs: a `SKILL.md` with instructions, plus scripts, references and a completion gate | Skill | Class AIAgentSkill |
| **Iteration Project** | One round of improvement to the skill suite, recorded as a project in `OrgDocument/projects` | Iteration | |
| **Stage** | One of the eight groups of skills an iteration moves through; each is a child model | Skill category | Class SkillCategory lists the catalogue's categories |
| **AI Assistant** | The role that runs the skills for the Developer in conversation | | Boundary participant (DD-003) |
| **Developer** | The person who runs an iteration project | | Actor |
| **Project Owner** | The person who asks for improvements, approves plans and signs off | | Actor; may be the Developer in solo mode |
| **Project Record** | A project's folders, plan, tracking and metadata | Project folder | Class ProjectRecord |
| **Requirements Set** | A project's requirements and goals | | Class RequirementsSet |
| **Domain Concepts** | A project's extracted concepts and their alignment with the org model | | Class DomainConcepts |
| **Task Breakdown** | A project's tasks, estimates, schedule and milestones | Plan | Class TaskBreakdown |
| **Org Model** | The organization's process models in `OrgDocument/orgModel` | orgModel | Class OrgModel |
| **Check Report** | The result of a gate, test or model check | Gate result, test report | Class CheckReport |
| **Skill Category** | One of the categories in the skill catalogue (`.github/skills/README.md`) | | Class SkillCategory; the stages group these categories |
| **Project Initialization and Tracking** | Stage that sets up the project record and tracks progress, status and GitHub issues | | Control; child [01](01/main.md) |
| **Requirements Processing** | Stage that turns source material into requirements and goals | | Control; child [02](02/main.md) |
| **Domain Analysis** | Stage that extracts domain concepts and aligns them with the org model | | Control; child [03](03/main.md) |
| **Planning** | Stage that derives, estimates and schedules the tasks | | Control; child [04](04/main.md) |
| **Design and Visualization** | Stage that models processes, use cases and UI, and builds UI prototypes | | Control; child [05](05/main.md) |
| **Process, Change and Model Integration** | Stage that records changes and applies them to the organization's models | | Control; child [06](06/main.md) |
| **Compliance and Validation** | Stage that checks models, compliance and the skill suite | | Control; child [07](07/main.md) |
| **Orchestration and Meta** | Stage that sequences skills, tracks workflow state and creates new skills | | Control; child [08](08/main.md) |
| **Gate** | A skill's completion check, run with `run_gate.py` | Completion gate | |
| **Evolutionary Development** | Developing in small iterations, each building on the checked result of the last | Iterative development | |
| **Feedback Loop** | Feedback and change requests from one iteration becoming the input to the next | | Process step 8 |
| **Solo Mode** | A collaboration mode in which one person acts as both Developer and Project Owner | | `collaboration_mode: solo` |

## Abbreviations

| Abbreviation | Full Term |
|---|---|
| **EDPS** | Evolutionary Development Process System |
| **DD** | Design decision |
| **R-** | Requirement ID prefix |
| **SC-** | Success criterion ID prefix |
| **T** | Task ID prefix |
