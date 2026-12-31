# API Model — BND-STATUS-API

**Model**: APIM-STATUS-API  
**Boundary**: BND-STATUS-API  
**Generated**: 2026-12-26T00:00:00Z  

## Operations

### Report a service request *(OP-001)*
**Called by**: Customer CRM (A-001) · **Answers**: "Report a service request"  
**Reads**: Customer (E-031) · **Changes**: ServiceRequest (E-030)

| Request | From |
|---|---|
| customerId | Customer (E-031) |
| description | ServiceRequest (E-030).description |
| externalReference | string: The CRM's own case number |

| Response | From |
|---|---|
| requestId | ServiceRequest (E-030).requestId |
| status | ServiceRequest (E-030).status |

| Error | When | Rule |
|---|---|---|
| UNKNOWN_CUSTOMER | No Customer has that id; nothing is recorded | BR-001 |
| DESCRIPTION_REQUIRED | The description is empty | BR-002 |

*(Boundary: BND-STATUS-API; Ref: UC-001)*

### Get the request status *(OP-002)*
**Called by**: Customer CRM (A-001) · **Answers**: "Get the request status"  
**Reads**: ServiceRequest (E-030), Technician (E-032) · **Changes**: —

| Request | From |
|---|---|
| requestId | ServiceRequest (E-030).requestId |

| Response | From |
|---|---|
| status | ServiceRequest (E-030).status |
| scheduledVisit | ServiceRequest (E-030).scheduledVisit |
| technicianName | Technician (E-032).name |

| Error | When |
|---|---|
| UNKNOWN_REQUEST | No ServiceRequest has that id |

*(Boundary: BND-STATUS-API; Ref: UC-002)*

## Changelog

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-26 | Initial generation from use-case-model.json (UCM-STATUS-API) |
| 1.1 | 2026-12-30 | OP-001's errors cite the rules they enforce (BR-001, BR-002) |
