# Project Plan — 14 - Add state machine

**Project ID**: PRJ-14  
**Archetype**: flat  
**Start Date**: 2026-12-25  
**Target Completion**: working day 16.07 (calendar uncommitted); about 5–10 hours of work  
**Status**: Complete — owner signed off 2026-12-26  

## Executive Summary
The orgModel describes each business entity by its properties, relationships and the messages that use it, but not by the states it moves through. This project adds a state machine for each entity's lifecycle, kept beside its domain model, written and checked by the skills.

## Project Phases

Five phases, twelve tasks ([task breakdown](artifacts/Analysis/task-breakdown.md)):

### Phase 1: Design
**Tasks**: T01  
**Deliverables**: Design note with worked lifecycles, approved by the owner

### Phase 2: The Lifecycle Skill
**Tasks**: T02-T05  
**Deliverables**: New skill: lifecycle reader and checks, message checks, entity list, draft proposals

### Phase 3: Integration
**Tasks**: T06-T07  
**Deliverables**: Existing skills keep lifecycles and run the check; gate, catalogue and suite

### Phase 4: This Organization's Lifecycles
**Tasks**: T08-T09  
**Deliverables**: Confirmed entity list; lifecycles in this orgModel's domain models

### Phase 5: Verify and Release
**Tasks**: T10-T12  
**Deliverables**: Tests, owner review, documentation, sign-off

## Risk Management
- Where a lifecycle lives (in the entity's `domain-model.md`, or a file of its own) and in what notation (for example a Mermaid `stateDiagram-v2`) is to be decided; it decides which skills write and read it
- Keeping lifecycles consistent with the collaboration diagrams (a message that changes an entity should match a transition) needs a rule and a check, or the two drift apart
- Not every entity has a meaningful lifecycle (reference data, master data); which ones need one is to be decided
- Entities whose class is defined at another level: whose lifecycle applies, and where it is kept, is to be decided
