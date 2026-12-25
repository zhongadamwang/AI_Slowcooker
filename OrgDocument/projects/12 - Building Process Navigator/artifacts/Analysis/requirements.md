# Requirements Analysis Report

**Project**: PRJ-12
**Sources**: [process-navigator-description.md](../Source%20Materials/process-navigator-description.md); [open-question-answers.md](../Source%20Materials/open-question-answers.md); [item-verb-answers.md](../Source%20Materials/item-verb-answers.md)
**Generated**: 2026-12-16T00:00:00Z
**Updated**: 2026-12-24 (open questions answered; item verbs answered)
**Total Requirements**: 22

R-001 to R-010 come from the owner's description (section 1). R-011 to R-014 come from the option the owner chose at initialization (section 2), so they are scored a little lower: the owner picked them rather than wrote them. R-015 to R-021 come from the owner's answers to the open questions (2026-12-24), and R-011 was widened by the last of them. R-022 comes from the owner's answers on item verbs (2026-12-24), which also revised R-018.

## Requirements

| ID | Section | Text | Tags | Confidence |
|----|---------|------|------|------------|
| R-001 | Collaboration view | The navigator shall show the collaborations among the participants of a process: people, software and business entities. | functional | high |
| R-002 | Collaboration view | The navigator shall present the collaborations in a vivid way, rather than as a plain diagram. | nonfunctional | medium |
| R-003 | Visual style | The navigator's user interface shall have a game-like style. | nonfunctional | medium |
| R-004 | Participants | Each participant shall be presented as a figure. | functional | high |
| R-005 | Participants | The figure used for a participant shall be chosen according to the participant's stereotype. | functional | high |
| R-006 | Inputs and deliverables | The inputs passed between participants shall be presented as a figure or icon instead of text. | functional | high |
| R-007 | Inputs and deliverables | The deliverables returned between participants shall be presented as a figure or icon instead of text. | functional | high |
| R-008 | Audience experience | The presentation shall give the audience a real-life feel of the process as it runs. | nonfunctional | medium |
| R-009 | Showing the process running | For certain scenarios, the navigator may use animation to show how the process runs. | functional | medium |
| R-010 | Showing the process running | Ways other than animation of showing how the process runs may be proposed. | functional | medium |
| R-011 | Process source | The navigator shall show every process listed in OrgDocument/orgModel/hierarchy-index.json, so a new process appears without changes to the navigator, and the organization's domain model (OrgDocument/orgModel/domain-model.md) as the shared items every process uses. *(revised 2026-12-24)* | functional, constraint | high |
| R-012 | Navigation | The navigator shall let the user explore the processes level by level, moving from a process to its sub-processes. | functional | medium |
| R-013 | Navigation | For each process, the navigator shall give access to its flow, collaborations, sub-processes and domain model, with links between them. | functional | medium |
| R-014 | Relation to the org model map | The navigator shall complement the org model map built in PRJ-08 rather than replace it. | constraint | medium |
| R-015 | Participants | Each participant's figure shall follow its stereotype: a person actor as a person, an actor that is the parent process calling down as a team or office, a boundary as a front desk or device, a control as a worker, and an entity as an object or document. | functional | high |
| R-016 | Delivery | The navigator shall be one self-contained HTML page that opens in a browser with no server, written for stakeholders, newcomers and reviewers who do not read sequence diagrams. | nonfunctional, constraint | high |
| R-017 | Relation to the org model map | The org model map shall remain the structural overview of every model and the navigator shall play one process level as a scene; each shall link to the other for the same model. | functional, constraint | high |
| R-018 | Inputs and deliverables | The items shown moving shall be derived from the collaboration diagrams as they are: a message to an entity whose caption starts with an input verb (Read, Run, Check, Explore and the like) is an input from that entity, one that starts with a deliverable verb (Write, Update, Create, Record, Store, Save, Add and the like) is a deliverable into it, and a reply carries what was written since its request; each item is drawn with its entity's icon, and the models are not changed for the navigator. *(revised 2026-12-24, [item-verb-answers.md](../Source%20Materials/item-verb-answers.md))* | functional, constraint | high |
| R-019 | Showing the process running | A scene shall be one model's collaboration diagram, played message by message; stepping into a decomposed control shall play its sub-model's scene, and stepping back shall return to the parent scene. | functional | high |
| R-020 | Showing the process running | Besides animation, the navigator shall offer step-through playback: next and back controls, one message per step, with the moving item and a caption. | functional | high |
| R-021 | Visual style | Figures and item icons shall be a small set of flat, game-style SVG drawings designed for each organization from its own context and model, kept with its org model and built into the page; the skill shall check a set against a contract and use a neutral default set until the organization has its own. *(revised 2026-12-24, [CHG-003](../Changes/CHG-003-figure-sets-per-organization.md))* | nonfunctional, constraint | high |
| R-022 | Inputs and deliverables | The input and deliverable verbs shall be a general default list in the skill, which an organization can extend or replace in a settings file beside its figure set (OrgDocument/orgModel/navigator-settings.json); a message to an entity with a verb in neither list shall be shown without an item and reported. | functional, constraint | high |

## Open Questions

All answered by the owner on 2026-12-24 ([answers](../Source%20Materials/open-question-answers.md)).

| ID | Refs | Question | Answer (2026-12-24) | Resolved by |
|----|------|----------|--------|-------------|
| OQ-1 | R-004, R-005 | The orgModel stereotypes are actor, boundary, control and entity; the description speaks of people, software and business entities. How do the two map? An actor can be a person or a parent skill group, a boundary can be the AI Assistant or an external API, and a control is a skill. | Stereotype plus role: a figure per stereotype; actors split into a person and the parent process calling down. | R-015 |
| OQ-2 | R-009 | Which scenarios should be animated, and what does one scenario consist of (one collaboration diagram, one flow, one test case)? | One collaboration diagram is one scene, played message by message; a decomposed control opens its sub-model's scene. | R-019 |
| OQ-3 | R-010 | Which alternatives to animation should be proposed, and who decides between them? | Step-through playback (next/back) alongside animation; storyboard, item tracing and timeline lanes not chosen. | R-020 |
| OQ-4 | R-003, R-004 | Where do the figures and icons come from (drawn for the project, an icon set, generated), and how detailed should they be? | Flat, game-style SVG figures and icons drawn for the project and built into the page. | R-021 |
| OQ-5 | R-011 | Where does the navigator run (a single HTML page like the org model map, or something else), and who is the audience? | One self-contained HTML page, no server, for stakeholders, newcomers and reviewers. | R-016 |
| OQ-6 | R-014 | What exactly divides the navigator from the org model map, and should they link to each other? | The map is the structural overview, the navigator plays one level as a scene; they link both ways. | R-017 |
| OQ-7 | R-006, R-007 | The collaboration diagrams label messages with text; how is an input or deliverable recognised in them so it can be drawn as an icon? | Messages to entity participants are the items: Read = input, Write = deliverable; replies carry what earlier steps wrote; models unchanged. | R-018 |

## Glossary Suspects
- orgModel
- Participant
- Stereotype (actor, boundary, control, entity)
- Collaboration
- Deliverable
- Sub-process
- Domain model
- Org model map (PRJ-08)
- Game-style UI
