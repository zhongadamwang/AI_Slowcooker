# 01 - Project Initialization and Tracking Boundary — Rules

The business rules and constraints that govern this model and every model below it. Sources are for tracing only: each statement is meant to be enough on its own.

**Generated**: 2026-12-30T00:00:00Z

## BR-006 main.md in every folder and a registry row *(entity constraint, must)*
Every project has a main.md in every folder it creates, and a registry row in projects.md.

**Applies to**: Project Setup (participant) · Project Record (entity)  
**Sources**:
- `.github/skills/edps-project-document-management/SKILL.md`, main.md Directory Documentation Rules: "every directory created or managed by this skill must contain a `main.md` that describes the directory and its contents"
- `.github/skills/edps-project-document-management/SKILL.md`, Project registry: "Add row to `OrgDocument/projects/projects.md`"

## BR-007 Complete only when criteria are met *(entity constraint, must)*
A task is marked complete only when its acceptance criteria are met.

**Applies to**: Planning and Tracking (participant) · Task File (entity)  
**Source**: `.github/skills/edps-project-planning-tracking/SKILL.md`, Tracking progress: "Mark a task completed only when its acceptance criteria are met."

## BR-008 Report figures come from project documents *(entity constraint, must)*
Every figure in a status report comes from a project document, which the report names; a figure no document records is left out, never estimated.

**Applies to**: Status Reporting (participant) · Status Report (entity)  
**Source**: `.github/skills/edps-project-status-reporting/SKILL.md`, Rules: "Every figure comes from a project document; cite which one."

## BR-009 Collaboration mode never inferred *(entity constraint, must)*
A project's collaboration mode is never inferred: missing means traditional.

**Applies to**: Project Setup (participant) · Project Record (entity)  
**Source**: `.github/skills/edps-project-document-management/SKILL.md`, Rules, rule 8: "**Never infer `collaboration_mode`**: If `project-metadata.json` lacks the field, treat the project as `traditional`."

## BR-010 Credentials never committed *(business rule, must)*
GitHub credentials stay in the local credentials file and are never committed.

**Applies to**: Issue Create and Update, Issue Sync (participants)  
**Source**: `.github/skills/edps-github-issue-create-update/SKILL.md`, Inputs, Credentials: "Never put a token in a task file, a command line that gets logged, or a commit."

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-30 | Migrated from the domain model's Business Rules section (BR-008 restated to match its source): add BR-006, add BR-007, add BR-008, add BR-009, add BR-010 |
