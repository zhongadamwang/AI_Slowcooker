# Project Plan — 15 - Add API model

**Project ID**: PRJ-15  
**Archetype**: flat  
**Start Date**: 2026-12-26  
**Target Completion**: TBD  
**Status**: Planning Phase — Awaiting Requirements Review  

## Executive Summary
A software boundary used only by other systems has no model of its interface. This project adds an API model beside the UI model: the operations the boundary offers, traced to its use cases and domain entities and checked against its collaboration diagram. To be refined from the requirements.

## Project Phases

### Phase 0: Requirements Analysis and Planning
**Duration**: TBD  
**Deliverables**: Requirements, goals, task breakdown

### Phase 1: Build
**Deliverables**: TBD

### Phase 2: Integration and Testing
**Deliverables**: A worked example or modelled boundary, testing, documentation updates

## Risk Management
- No boundary in this orgModel offers an API, so the model must be proved on a worked example or a boundary modelled for the purpose (OQ-5)
- The UI model and the API model overlap (both map use cases to an interface); two skills could drift apart, one "interface model" could blur both (OQ-5)
- Matching operations to collaboration messages depends on message wording, which is free text (OQ-4)
- How much contract detail is worth keeping in a business model rather than in code (OQ-3)
