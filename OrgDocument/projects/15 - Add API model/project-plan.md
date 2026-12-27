# Project Plan — 15 - Add API model

**Project ID**: PRJ-15  
**Archetype**: flat  
**Start Date**: 2026-12-26  
**Target Completion**: working day 15.48 (calendar uncommitted); about 4–8 hours of work  
**Status**: Complete — owner signed off 2026-12-27  

## Executive Summary
A software boundary used only by other systems has no model of its interface. This project adds an API model beside the UI model: the operations the boundary offers, traced to its use cases and domain entities and checked against its collaboration diagram.

## Project Phases

Five phases, twelve tasks ([task breakdown](artifacts/Analysis/task-breakdown.md)):

### Phase 1: Design
**Tasks**: T01  
**Deliverables**: Design note with a worked API model, approved by the owner

### Phase 2: The API Model Skill
**Tasks**: T02-T03  
**Deliverables**: The API model in the alignment contract; new skill edps-api-generatemodel

### Phase 3: Alignment Checks
**Tasks**: T04-T06  
**Deliverables**: References, collaboration messages and missing API models checked in the alignment round

### Phase 4: Worked Example and Integration
**Tasks**: T07-T09  
**Deliverables**: API-only boundary in the worked example; alignment fixtures; gate, catalogue and suite

### Phase 5: Verify and Release
**Tasks**: T10-T12  
**Deliverables**: Tests, owner review, documentation, sign-off

## Risk Management
- No boundary in this orgModel offers an API, so the model is proved only on the worked example and fixtures (R-020)
- The UI and API skills could drift apart in style; the new skill follows edps-ui-generatemodel's structure (T03)
- Matching operations to collaboration messages depends on message wording, which is free text; findings name both sides (T05)
- Existing fixtures with external-system actors may start reporting a missing API model; each is reviewed with the owner (T06)
- The API model could grow into a full contract; detail stays at R-004 (T01)
