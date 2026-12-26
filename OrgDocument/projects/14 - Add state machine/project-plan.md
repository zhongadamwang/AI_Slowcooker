# Project Plan — 14 - Add state machine

**Project ID**: PRJ-14  
**Archetype**: flat  
**Start Date**: 2026-12-25  
**Target Completion**: TBD  
**Status**: Planning Phase — Awaiting Requirements Analysis  

## Executive Summary
The orgModel describes each business entity by its properties, relationships and the messages that use it, but not by the states it moves through. This project adds a state machine for each entity's lifecycle, kept beside its domain model, written and checked by the skills. To be refined from the requirements.

## Project Phases

### Phase 0: Requirements Analysis and Planning
**Duration**: TBD  
**Deliverables**: Requirements, goals, task breakdown

### Phase 1: Build
**Deliverables**: TBD

### Phase 2: Integration and Testing
**Deliverables**: Lifecycles for the entities of orgModel 01, 02 and 03, testing, documentation updates

## Risk Management
- Where a lifecycle lives (in the entity's `domain-model.md`, or a file of its own) and in what notation (for example a Mermaid `stateDiagram-v2`) is to be decided; it decides which skills write and read it
- Keeping lifecycles consistent with the collaboration diagrams (a message that changes an entity should match a transition) needs a rule and a check, or the two drift apart
- Not every entity has a meaningful lifecycle (reference data, master data); which ones need one is to be decided
- Entities whose class is defined at another level: whose lifecycle applies, and where it is kept, is to be decided
