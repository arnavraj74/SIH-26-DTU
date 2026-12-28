# Database Ownership Specification

> Authority: [ownership.md](ownership.md), [SRS](srs.md) §15, [canonical-contracts.md](canonical-contracts.md) §6
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-023

## 1. Core Rules

1. **Single write owner.** Every persisted shared entity has exactly one service that may create or mutate it.
2. **No cross-service writes.** No service may directly insert, update, or delete another service's owned domain records.
3. **Read access may be broader.** Read consumers access data through canonical query APIs or authorized event transport — never by directly querying another service's database tables.
4. **No shared-table free-for-all.** Application/repository boundaries enforce ownership, not database-level permissions alone.
5. **Database technology is DEFERRED** (DR-023, SRS §24.5). The domain model is defined technology-agnostically. Prototype may use SQLite; production engine is a future decision.
6. **Schema changes require change control.** Direct shared-schema mutation is forbidden. Changes require a change request, impact analysis, migration, compatibility assessment, review, versioned deployment, and rollback plan (SRS §15).

## 2. Entity Ownership Table

| Persisted entity | Owning service | Write authority | Read consumers | Lifecycle authority | Notes |
|---|---|---|---|---|---|
| `Camera` | Platform/Ingestion | Platform/Ingestion only | All analytics, UI, orchestrator | Platform/Ingestion | Status lifecycle: registered→online→degraded→offline→retired |
| `Stream` | Platform/Ingestion | Platform/Ingestion only | All analytics, orchestrator | Platform/Ingestion | Source URI is secret — never returned to UI |
| `FrameContext` | Ingestion | Ingestion only | Preprocessing, analytics | Ingestion | Immutable once published |
| `QualityContext` | Preprocessing | Preprocessing only | Analytics, validation, correlation | Preprocessing | Immutable once published |
| `Track` | Human or Vehicle analytics (respective owner) | Producing analytics module only | Identity, validation, intrusion, correlation, response, UI | Producing analytics module | `last_seen_at` updated by owner; `status` transitions by owner only |
| `HumanObservation` | Human analytics | Human analytics only | Identity, validation, correlation, response, UI | Human analytics | Immutable once published |
| `VehicleObservation` | Vehicle analytics | Vehicle analytics only | Validation, correlation, response, UI | Vehicle analytics | Immutable once published |
| `PlateObservation` | Vehicle/ANPR | Vehicle/ANPR only | Validation, correlation, response, UI | Vehicle/ANPR | Immutable once published; `plate_text` nullable when unreadable |
| `FaceObservation` | Identity | Identity only | Validation, correlation, response | Identity | Embeddings MUST NOT be persisted in shared tables |
| `IdentityMatch` | Identity | Identity only | Validation, correlation, response | Identity | State transitions (candidate→verified) require approved verification fields |
| `Zone` | Intrusion | Intrusion only | Analytics (zone evaluation), UI | Intrusion | Versioned; updates create new zone_version |
| `IntrusionEvent` | Intrusion | Intrusion only | Validation, correlation, response | Intrusion | Immutable once published; retains zone_version at time of evaluation |
| `ValidationResult` | Validation | Validation only | Correlation, response | Validation | Immutable once published |
| `Event` | Event Intelligence (creates) / Event Response (manages lifecycle) | Event Intelligence creates; Event Response manages state transitions | UI, operators | Event Response for lifecycle | State: observed→validated→rejected/superseded |
| `Incident` | Event Intelligence | Event Intelligence creates and updates | Response, UI | Event Intelligence | State: open→investigating→resolved/dismissed; escalation permitted |
| `Alert` | Event Response | Event Response only | UI, notification, operators | Event Response | State: new→delivered/delivery_failed→acknowledged→closed |
| `Notification` | Event Response | Event Response only | UI, audit | Event Response | State: pending→sent/failed/suppressed |
| `AuditRecord` | System (any authorized service writes its own) | Any authorized service (append-only) | Authorized audit consumers | System-level (immutable) | Append-only; never deleted or modified |
| `ModuleRegistration` | Orchestrator | Modules register; orchestrator manages | All services (capability discovery) | Orchestrator | Lifecycle managed by orchestrator |
| Evidence (storage) | Any evidence producer creates | Producing service | Authorized consumers (via `access_scope`) | Platform (storage/retention policy) | Immutable content; deletion follows approved retention policy |

## 3. Shared vs Private Persistence

| Scope | Rules |
|---|---|
| **Shared domain entities** (table above) | Governed by canonical contracts; write ownership is singular; schema changes require ACA approval; migrations are versioned |
| **Private/transient data** | Analytics modules may retain private transient/model data (e.g., tracker state, embedding indices, intermediate results) within their own service boundary. Private data must NOT become a shared source of truth and must NOT be directly accessed by other services |

## 4. Migration Rules

| Rule | Authority |
|---|---|
| Shared database schema changes require a change request | SRS §15 |
| Impact analysis and compatibility assessment required | SRS §15 |
| Migration and rollback plan required | SRS §15 |
| Review by owning service + ACA | ownership.md |
| Versioned deployment | SRS §15 |
| Direct shared-schema mutation is forbidden | SRS §15 |

## 5. Event Entity — Dual Authority Note

The `Event` entity has a split authority model per the ownership matrix:

- **Event Intelligence** creates events and sets initial state
- **Event Response** manages event lifecycle state transitions (validated, rejected, superseded)

This is not a conflict — it reflects the design where Event Intelligence produces event assertions and Event Response owns the persistence, lifecycle, and query layer. The write path is:

```text
Event Intelligence → publishes event via transport
                          ↓
Event Response → persists event, manages state transitions
```

Event Intelligence does NOT directly write to Event Response's database.

## 6. Forbidden Practices

- ❌ A service directly reading/writing another service's database tables
- ❌ Creating a competing shared table for an existing canonical entity
- ❌ Using another module's ORM models or private database schema as an integration interface
- ❌ Mutating audit records after creation
- ❌ Modifying shared database schema without a change request and ACA approval
- ❌ Persisting face embeddings in shared domain tables
- ❌ Exposing internal database IDs (auto-increment sequences) as canonical identifiers
