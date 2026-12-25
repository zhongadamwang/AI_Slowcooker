# Process Navigator — Owner's Answers on Item Verbs

**Project**: PRJ-12 Building Process Navigator
**From**: Project owner, in conversation
**Date**: 2026-12-24
**Status**: Original source; kept unchanged. Requirements derived from it: R-018 (revised) and R-022 in [requirements.md](../Analysis/requirements.md).

T14 found 16 messages to entities whose caption starts with a verb other than Read, Write, Update or Create. The owner chose one option for each question; the option's text is quoted as it was offered.

| Question | Owner's choice |
|---|---|
| 10 of the 16 messages use verbs that change or add to an entity: Record (2), Store, Save, Log, Add, Replace, Rename, Mark, Refresh, Draft. Should these count as deliverables? | **Yes, deliverables.** Each becomes a deliverable into its entity, drawn with its icon, and replies carry it. |
| 6 messages use verbs that use or look at an entity without changing it: Run (3), Check, Explore. How should they show? | **Inputs.** Like Read: an input coming from the entity. |
| Other organizations will use other verbs. Where should the verb lists live? | **Skill default + org override.** The skill ships a general English default list; an organization can add or replace verbs in a small settings file beside its figure set (`OrgDocument/orgModel/navigator-settings.json`). Unknown verbs are still warned. |
