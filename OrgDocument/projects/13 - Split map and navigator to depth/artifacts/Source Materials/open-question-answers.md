# Answers to the Open Questions

**Project**: PRJ-13 Split map and navigator to depth
**From**: Project owner, in conversation
**Date**: 2026-12-25
**Status**: Original source; kept unchanged. The questions are in [requirements.md](../Analysis/requirements.md#open-questions); the requirements derived from these answers are R-016 to R-027.

The owner chose one option for each question (several for OQ-7). Each answer below gives the option's label and the text it carried.

| Question | Answer |
|---|---|
| OQ-1 What a level's map shows besides the model's own boundaries and entities | **Own level + child boxes.** This model in full, with each sub-model as a named box that links down to that sub-model's map. No page shows the whole hierarchy at once. |
| OQ-2 What is built at the orgModel root | **Organization level pages.** The root map and navigator show the organization: the top processes (01, 02, 03) as boxes that link down, plus the organization's master data. They replace today's root pages under the same file names, so existing links keep working. |
| OQ-3 Where shared material lives (page scripts, figure set, verb settings, organization master data) | **Shared files, loaded by pages.** Kept once at the orgModel root and loaded by every page through a relative `<script src>`, which still works from `file://`. Pages stay small and a model change rebuilds only its own pages. Each page is no longer a single self-contained file, so the gates change. |
| OQ-4 What stepping inside a decomposed control does in the navigator | **Open the child page.** Opens the sub-process's own navigator page. Back (or the browser's back button) returns to the parent page at the step you left, carried in the address. |
| OQ-5 How much the breadcrumb trail shows | **Full path from the root.** Organization › 01 Skill Development › 05 … with every part a link. Renaming a model rebuilds the pages below it; renames are rare. |
| OQ-6 Who decides which pages to rebuild | **Worked out automatically.** Each page records a fingerprint of what it was built from. The builder rebuilds only the pages whose inputs changed, and edps-orgmodel-update just runs it. Naming a folder by hand stays possible. |
| OQ-7 Which cost matters most to cut | **All three:** build time at scale (larger organizations with many more models); version-control churn (a small model change shouldn't rewrite big files at the root); assisted refresh time (the time and tokens of the update workflow that runs the rebuild). |
| OQ-8 How a level's map shows content defined at another level | **Show it, link to its home.** The entity appears where it's used, with its properties, and links to the level that defines it. Its data comes from the shared files, so a page isn't rebuilt when only the home level changes. |
