# Milestone Plan

**Project**: PRJ-09  
**Calendar**: uncommitted; dates assume a start on 2026-12-11, one person, Mon–Fri working days; public holidays and leave not deducted.

## M1 - Convention agreed
**Type**: review  
**Target**: **2026-12-15** (working day 2.83, one person); 2.83 (two people); 2.83 (unlimited)  
**Tasks**: T01, T02  
**Depends on**: —  
**Stakeholders**: Project owner

**Criterion**: Inventory complete and the naming convention reviewed by the project owner

**Deliverables**:
- artifacts/Analysis/inventory.md
- artifacts/Analysis/naming-convention.md

**Risks**:
- A dependency is missed and breaks after the rename — *Search by several patterns (NN - Name, NN-NameBoundary, folder fields, link targets) and re-run the search after T07*
- A schema change ripples into PRJ-08's org-model-map — *Check org-model-map ids against the convention in T01 and T02; keep ids from metadata, not folder names*

## M2 - Skills updated
**Type**: phase_completion  
**Target**: **2026-12-25** (working day 10.83, one person); 9.83 (two people); 9.83 (unlimited)  
**Tasks**: T03, T04, T05  
**Depends on**: M1  
**Stakeholders**: Project owner

**Criterion**: All skills create and read index-only folders; path-length check in place; skill tests and integration suite pass

**Deliverables**:
- Updated hierarchy-management skill and tests
- Updated skills
- Integration suite report
- Path-length rule and tests in hierarchy-validation

**Risks**:
- Old-named trees stop building before they are converted — *Have build_metadata.py report an old-named folder with a pointer to migration-tools instead of silently skipping it*
- org-model-map ids change and break PRJ-08's pages — *Rebuild PRJ-08's pages and run its tests as part of this task*
- Long file names (not folders) push a path over the limit — *Measure against the longest file name the skills write, not just folder depth*

## M3 - Converter ready
**Type**: delivery  
**Target**: **2026-12-31** (working day 14.66, one person); 10.16 (two people); 10.16 (unlimited)  
**Tasks**: T06  
**Depends on**: M2  
**Stakeholders**: Project owner

**Criterion**: migration-tools previews and applies the conversion on fixtures without losing names or links

**Deliverables**:
- Conversion mode in migration-tools, with tests and documentation

**Risks**:
- Links written in unusual forms are not rewritten — *Resolve every link in the converted tree as part of the apply check and report unresolved ones*

## M4 - OrgDocument converted
**Type**: delivery  
**Target**: **2027-01-04** (working day 16.41, one person); 11.91 (two people); 11.91 (unlimited)  
**Tasks**: T07  
**Depends on**: M2, M3  
**Stakeholders**: Project owner

**Criterion**: Every model folder in OrgDocument is index-only and every link resolves

**Deliverables**:
- Converted OrgDocument
- Conversion report in artifacts/Testing

**Risks**:
- Other branches (PRJ-08) still use the old folder names and conflict on merge — *Convert on this branch, which already holds PRJ-08's work, and resume PRJ-08 from it*

## M5 - Release
**Type**: delivery  
**Target**: **2027-01-07** (working day 19.08, one person); 14.58 (two people); 14.58 (unlimited)  
**Tasks**: T08, T09  
**Depends on**: M2, M3, M4  
**Stakeholders**: Project owner, Users of earlier skill versions

**Criterion**: SC-001 to SC-007 pass in the validation report; conversion guide and release notes written

**Deliverables**:
- artifacts/Testing/validation-report.md
- artifacts/Documentation/conversion-guide.md
- Release notes

**Risks**:
- A failure late in the project forces rework in several skills — *Run the suite at the end of T03, T04 and T06, not only here*
- Users convert without preview and lose links — *Guide makes preview the first step and explains the report*

---
**Generated**: 2026-12-11T00:00:00Z
