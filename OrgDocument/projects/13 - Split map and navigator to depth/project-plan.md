# Project Plan — 13 - Split map and navigator to depth

**Project ID**: PRJ-13  
**Archetype**: flat  
**Start Date**: 2026-12-25  
**Target Completion**: calendar uncommitted; 27.71 person-days (PERT), about 8–17 hours at the recorded pace  
**Status**: Complete — signed off 2026-12-25  

## Executive Summary
Today the org model map and the process navigator are each one page at the orgModel root, rebuilt in full whenever any model changes. This project builds a map and a navigator for each model level, in a separate Model navigation folder that mirrors the model hierarchy, covering only that level, linked to the parent's and children's pages, so a change rebuilds only what it touches and browsing can start at any level. To be refined from the requirements.

## Project Phases

Tasks are in the [task breakdown](artifacts/Analysis/task-breakdown.md); durations come with the effort estimates.

### Phase 1: Design (T01)
**Deliverables**: Design note and mock of one level's pages, approved by the owner

### Phase 2: Per-Level Data and Build (T02-T05)
**Deliverables**: Map and scene data per level, shared files, a build that rewrites only changed pages

### Phase 3: The Pages (T06-T08)
**Deliverables**: Per-level map and navigator pages linked up, down and across; organization-level pages at the root

### Phase 4: Integration (T09-T11)
**Deliverables**: Update workflow runs the build; model folders link to their pages; this organization's pages in Model navigation, root pages retired

### Phase 5: Verify and Release (T12-T15)
**Deliverables**: Tests and gates, rebuild-cost measurement, owner walkthrough, docs and sign-off

## Risk Management
- Shared data (the organization's domain model, figure set, verbs) is needed at every level: whether it is repeated per page or kept in one place is to be decided
- Cross-level features (stepping inside a sub-process, the map's view of the whole hierarchy) become links between pages: how much of the whole each page still shows is to be decided
- Deciding which pages a change affects (the changed level, its parent's links, its children's) must stay correct, or pages fall out of date
