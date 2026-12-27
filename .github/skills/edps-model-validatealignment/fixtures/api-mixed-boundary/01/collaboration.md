# 01 - Service Status API — Collaboration

## Participants

- **Customer CRM** (actor): the customer's own CRM system, which reports requests and asks for their status.
- **Status API** (boundary): the entry point every outside request goes through.
- **Request Handling** (control): records requests and reads their status.
- **Service Request**, **Customer**, **Technician** (entity): the records it reads and writes.

## Interaction Diagram

```mermaid
sequenceDiagram
    %% Stereotypes: CustomerCRM=actor, Dispatcher=actor | StatusAPI=boundary | RequestHandling=control | ServiceRequest=entity, Customer=entity, Technician=entity
    participant CustomerCRM@{ "type": "actor", "label": "Customer CRM" }
    participant Dispatcher@{ "type": "actor", "label": "Dispatcher" }

    box Service Status API
        participant StatusAPI@{ "type": "boundary", "label": "Status API" }
        participant RequestHandling@{ "type": "control", "label": "Request Handling" }
        participant ServiceRequest@{ "type": "entity", "label": "Service Request" }
        participant Customer@{ "type": "entity", "label": "Customer" }
        participant Technician@{ "type": "entity", "label": "Technician" }
    end

    CustomerCRM->>StatusAPI: Report a service request
    StatusAPI->>RequestHandling: Record the request
    RequestHandling->>Customer: Read the customer
    RequestHandling->>ServiceRequest: Write the service request
    StatusAPI-->>CustomerCRM: Request reported
    CustomerCRM->>StatusAPI: Get the request status
    StatusAPI->>RequestHandling: Read the status
    RequestHandling->>ServiceRequest: Read the service request
    RequestHandling->>Technician: Read the assigned technician
    StatusAPI-->>CustomerCRM: Request status
    Dispatcher->>StatusAPI: Review open requests
    StatusAPI->>RequestHandling: Read the open requests
    StatusAPI-->>Dispatcher: Open requests
```
