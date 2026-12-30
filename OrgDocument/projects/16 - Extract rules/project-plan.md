# Project Plan — 16 - Extract rules

**Project ID**: PRJ-16  
**Archetype**: flat  
**Start Date**: 2026-12-30  
**Target Completion**: TBD  
**Status**: Planning Phase — Requirements Approved  

## Executive Summary
Business rules and constraints get a home in the orgModel: `rules.md`/`rules.json` beside each model's other files, each rule with an ID, statement, kind, target and trace-only source reference. A new skill extracts them, `edps-orgmodel-update` applies them, use-case scripts and API errors cite them, the alignment round checks the references, and the orgModel's 14 existing `## Business Rules` sections are migrated. To be refined from the goals and tasks.

## Project Phases

### Phase 0: Requirements Analysis and Planning
**Duration**: TBD  
**Deliverables**: Requirements, goals, task breakdown

### Phase 1: Build
**Deliverables**: Rules format and contract, extraction skill, rule references and checks

### Phase 2: Migration, Integration and Testing
**Deliverables**: Migrated orgModel rules, catalogue and suite integration, documentation updates

## Risk Management
- The existing sections mix business rules with process policies and design decisions; classifying 63 statements needs the owner's judgement (R-015)
- Most existing rules were written without a recorded source; tracing them back may find none, which must then be stated (R-006)
- Moving the sections touches `place_classes.py` and the lifecycle format, which use the `## Business Rules` heading as a section marker (R-017)
- Matching rule citations to restated conditions in use-case scripts and API errors is judgement, not text matching (R-022)
