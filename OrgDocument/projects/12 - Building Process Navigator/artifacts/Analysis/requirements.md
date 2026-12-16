# Requirements Analysis Report

**Project**: PRJ-12
**Source**: [process-navigator-description.md](../Source%20Materials/process-navigator-description.md)
**Generated**: 2026-12-16T00:00:00Z
**Total Requirements**: 14

R-001 to R-010 come from the owner's description (section 1). R-011 to R-014 come from the option the owner chose at initialization (section 2), so they are scored a little lower: the owner picked them rather than wrote them.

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
| R-011 | Process source | The navigator shall show the organization's process models in OrgDocument/orgModel (processes 01, 02 and 03). | functional, constraint | medium |
| R-012 | Navigation | The navigator shall let the user explore the processes level by level, moving from a process to its sub-processes. | functional | medium |
| R-013 | Navigation | For each process, the navigator shall give access to its flow, collaborations, sub-processes and domain model, with links between them. | functional | medium |
| R-014 | Relation to the org model map | The navigator shall complement the org model map built in PRJ-08 rather than replace it. | constraint | medium |

## Open Questions

| ID | Refs | Question |
|----|------|----------|
| OQ-1 | R-004, R-005 | The orgModel stereotypes are actor, boundary, control and entity; the description speaks of people, software and business entities. How do the two map? An actor can be a person or a parent skill group, a boundary can be the AI Assistant or an external API, and a control is a skill. |
| OQ-2 | R-009 | Which scenarios should be animated, and what does one scenario consist of (one collaboration diagram, one flow, one test case)? |
| OQ-3 | R-010 | Which alternatives to animation should be proposed, and who decides between them? |
| OQ-4 | R-003, R-004 | Where do the figures and icons come from (drawn for the project, an icon set, generated), and how detailed should they be? |
| OQ-5 | R-011 | Where does the navigator run (a single HTML page like the org model map, or something else), and who is the audience? |
| OQ-6 | R-014 | What exactly divides the navigator from the org model map, and should they link to each other? |
| OQ-7 | R-006, R-007 | The collaboration diagrams label messages with text; how is an input or deliverable recognised in them so it can be drawn as an icon? |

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
