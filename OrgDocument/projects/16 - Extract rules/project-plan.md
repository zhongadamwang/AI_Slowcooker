# Project Plan — 16 - Extract rules

**Project ID**: PRJ-16  
**Archetype**: flat  
**Start Date**: 2026-12-30  
**Target Completion**: working day 20.14 (calendar uncommitted); about 3–9 hours of work  
**Status**: Complete — owner signed off 2026-12-31  

## Executive Summary
Business rules and constraints get a home in the orgModel: `rules.md`/`rules.json` beside each model's other files, each rule with an ID, statement, kind, target and trace-only source reference. A new skill extracts them, `edps-orgmodel-update` applies them, use-case scripts and API errors cite them, the alignment round checks the references, and the orgModel's 14 existing `## Business Rules` sections are migrated.

## Project Phases

Five phases, fourteen tasks ([task breakdown](artifacts/Analysis/task-breakdown.md)):

### Phase 1: Design
**Tasks**: T01  
**Deliverables**: Design note with one model's rules worked through, approved by the owner

### Phase 2: Rules Format and Skill
**Tasks**: T02-T04  
**Deliverables**: Rules in the alignment contract; the new extraction skill; edps-orgmodel-update applies accepted rules

### Phase 3: Citations and Checks
**Tasks**: T05-T08  
**Deliverables**: Rules checked in the alignment round; citations from use-case scripts, API errors and lifecycle transitions; trace-only references and the context rule

### Phase 4: Migration and Integration
**Tasks**: T09-T11  
**Deliverables**: The 63 existing statements classified with the owner and migrated; gate, catalogue and suite

### Phase 5: Verify and Release
**Tasks**: T12-T14  
**Deliverables**: Fixtures and tests, owner review, documentation, sign-off

## Risk Management
- The existing sections mix business rules with process policies and design decisions; classifying 63 statements needs the owner's judgement (R-015)
- Most existing rules were written without a recorded source; tracing them back may find none, which must then be stated (R-006)
- Moving the sections touches `place_classes.py` and the lifecycle format, which use the `## Business Rules` heading as a section marker (R-017)
- Matching rule citations to restated conditions in use-case scripts and API errors is judgement, not text matching (R-022)
