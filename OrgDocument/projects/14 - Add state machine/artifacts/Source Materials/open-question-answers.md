# Answers to the Open Questions

**Project**: PRJ-14 Add state machine
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. The questions are in [requirements.md](../Analysis/requirements.md#open-questions); the requirements derived from these answers are R-007 to R-021.

The owner chose the recommended option for each question. Each answer gives the option's label and the text it carried.

| Question | Answer |
|---|---|
| OQ-1 Where an entity's lifecycle is written, and in what form | **In its domain-model.md.** A Mermaid state diagram per entity under a new "## Lifecycles" section of the domain-model.md where the class is defined. It sits beside the class and renders on GitHub. |
| OQ-2 How a lifecycle relates to the messages in the collaboration diagrams | **Linked and checked.** Each transition may name the message that causes it. A check warns when a message changes an entity (Write, Update, Record…) with no matching transition, or a transition no message causes. |
| OQ-3 Which entities get a lifecycle | **Those that change.** Entities with a status or state field, or that some message updates. The skill proposes the list and you confirm it. Reference data and enumerations are left out. |
| OQ-4 How lifecycles are produced and kept up to date | **New skill + existing ones.** A new skill proposes lifecycles from the model (status fields and the messages that change them) and checks them. The skills that write domain models (documentation-automation, orgmodel-update) keep them in step. |
