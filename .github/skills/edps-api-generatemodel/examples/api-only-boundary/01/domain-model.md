# Service Status API — Domain Model

## Entities

### ServiceRequest *(E-030)*
A request for field service, reported by a customer's system: description, status, scheduled visit and assigned Technician.

### Customer *(E-031)*
The customer the request is for, known to the service by its customer id.

### Technician *(E-032)*
The field worker assigned to a ServiceRequest, once it is scheduled.

## Business Rules

This model's rules are in [rules.md](rules.md): BR-001, BR-002.
