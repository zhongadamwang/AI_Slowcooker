# Project Plan — 13 - Split map and navigator to depth

**Project ID**: PRJ-13  
**Archetype**: flat  
**Start Date**: 2026-12-25  
**Target Completion**: TBD  
**Status**: Planning Phase — Awaiting Requirements Analysis  

## Executive Summary
Today the org model map and the process navigator are each one page at the orgModel root, rebuilt in full whenever any model changes. This project builds a map and a navigator for each model level, in a separate Model navigation folder that mirrors the model hierarchy, covering only that level, linked to the parent's and children's pages, so a change rebuilds only what it touches and browsing can start at any level. To be refined from the requirements.

## Project Phases

### Phase 0: Requirements Analysis and Planning
**Duration**: TBD  
**Deliverables**: Requirements, goals, task breakdown

### Phase 1: Build
**Deliverables**: TBD

### Phase 2: Integration and Testing
**Deliverables**: Testing against orgModel 01, 02 and 03, documentation updates

## Risk Management
- Shared data (the organization's domain model, figure set, verbs) is needed at every level: whether it is repeated per page or kept in one place is to be decided
- Cross-level features (stepping inside a sub-process, the map's view of the whole hierarchy) become links between pages: how much of the whole each page still shows is to be decided
- Deciding which pages a change affects (the changed level, its parent's links, its children's) must stay correct, or pages fall out of date
