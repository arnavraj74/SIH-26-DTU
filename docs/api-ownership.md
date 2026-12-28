# API Ownership Specification

> Authority: [api-governance.md](api-governance.md), [ownership.md](ownership.md)
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-034, DR-045

## 1. Communication Model

Status: LOCKED (DR-034)

### Control / Query APIs (REST)

Used for: configuration, status, queries, acknowledgement, health, CRUD operations.

Transport: HTTP REST, JSON, `/api/v1/…` path prefix.

Version: URL-path versioned (DR-045). Major version changes introduce `/api/v2/…`.

### Observation / Event Transport (Async)

Used for: high-frequency analytics observations, validation results, intrusion events, incidents, alerts.

Transport: Asynchronous canonical event transport. **Broker technology is DEFERRED** (SRS §24.5).

Envelope: Every event uses the canonical `MessageEnvelope` from [canonical-contracts.md](canonical-contracts.md) §1.

Topic naming: Authority-governed, proposed format: `sih.v1.<entity>.<action>` (e.g., `sih.v1.human_observation.created`).

**Critical rule:** REST is NOT the default transport for high-rate perception output (api-governance.md §1).

## 2. REST API Ownership Table

Every shared API endpoint has exactly **one owner**. A consumer may request a contract change but cannot independently modify the provider's API contract.

| Method | Path | Contract entity | Owner | Consumers | Write authority | Breaking-change authority | Version |
|---|---|---|---|---|---|---|---|
| `POST` | `/api/v1/cameras` | `Camera` | Platform/Ingestion | Operators, system config | Platform/Ingestion | ACA + Platform/Ingestion | v1 |
| `GET` | `/api/v1/cameras` | `Camera` | Platform/Ingestion | All analytics, UI | Read-only | ACA + Platform/Ingestion | v1 |
| `GET` | `/api/v1/cameras/{camera_id}` | `Camera` | Platform/Ingestion | All analytics, UI | Read-only | ACA + Platform/Ingestion | v1 |
| `POST` | `/api/v1/cameras/{camera_id}/streams` | `Stream` | Platform/Ingestion | Operators, system config | Platform/Ingestion | ACA + Platform/Ingestion | v1 |
| `GET` | `/api/v1/streams/{stream_id}/health` | `HealthStatus` | Platform/Ingestion | Operators, monitoring | Read-only | ACA + Platform/Ingestion | v1 |
| `POST` | `/api/v1/zones` | `Zone` | Intrusion | Operators, system config | Intrusion | ACA + Intrusion | v1 |
| `GET` | `/api/v1/zones` | `Zone` | Intrusion | Operators, analytics, UI | Read-only | ACA + Intrusion | v1 |
| `GET` | `/api/v1/zones/{zone_id}` | `Zone` | Intrusion | Operators, analytics, UI | Read-only | ACA + Intrusion | v1 |
| `PATCH` | `/api/v1/zones/{zone_id}` | `Zone` | Intrusion | Operators | Intrusion (versioned update) | ACA + Intrusion | v1 |
| `GET` | `/api/v1/observations` | `Observation` | Event/Response | UI, correlation | Read-only (authorized) | ACA + Event/Response | v1 |
| `GET` | `/api/v1/events` | `Event` | Event/Response | UI, operators | Read-only (authorized) | ACA + Event/Response | v1 |
| `GET` | `/api/v1/events/{event_id}` | `Event` | Event/Response | UI, operators | Read-only (authorized) | ACA + Event/Response | v1 |
| `GET` | `/api/v1/incidents` | `Incident` | Event/Response | UI, operators | Read-only (authorized) | ACA + Event/Response | v1 |
| `GET` | `/api/v1/incidents/{incident_id}` | `Incident` | Event/Response | UI, operators | Read-only | ACA + Event/Response | v1 |
| `PATCH` | `/api/v1/incidents/{incident_id}` | `Incident` | Event/Response | Operators (state transition) | Event/Response | ACA + Event/Response | v1 |
| `GET` | `/api/v1/alerts` | `Alert` | Event/Response | UI, operators | Read-only (authorized) | ACA + Event/Response | v1 |
| `POST` | `/api/v1/alerts/{alert_id}/acknowledgements` | `Alert` | Event/Response | Operators | Event/Response | ACA + Event/Response | v1 |
| `GET` | `/api/v1/notifications` | `Notification` | Event/Response | UI, operators | Read-only (authorized) | ACA + Event/Response | v1 |
| `GET` | `/api/v1/health` | `HealthStatus` | Each service (own endpoint) | Monitoring, orchestrator | Read-only | ACA | v1 |

## 3. Event Transport Ownership Table

| Event name | Producer | Consumers | Contract entity |
|---|---|---|---|
| `sih.v1.human_observation.created` | Human Analytics | Validation, Event Intelligence, Event Response | `HumanObservation` |
| `sih.v1.vehicle_observation.created` | Vehicle/ANPR | Validation, Event Intelligence, Event Response | `VehicleObservation` |
| `sih.v1.plate_observation.created` | Vehicle/ANPR | Validation, Event Intelligence, Event Response | `PlateObservation` |
| `sih.v1.face_observation.created` | Identity | Validation, Event Intelligence, Event Response | `FaceObservation` |
| `sih.v1.identity_match.evaluated` | Identity | Validation, Event Intelligence, Event Response | `IdentityMatch` |
| `sih.v1.intrusion_event.created` | Intrusion | Validation, Event Intelligence, Event Response | `IntrusionEvent` |
| `sih.v1.validation_result.created` | Validation | Event Intelligence, Event Response | `ValidationResult` |
| `sih.v1.incident.opened` | Event Intelligence | Event Response, UI integration | `Incident` |
| `sih.v1.incident.updated` | Event Intelligence | Event Response, UI integration | `Incident` |
| `sih.v1.incident.resolved` | Event Intelligence | Event Response, UI integration | `Incident` |
| `sih.v1.alert.created` | Event Response | Notification adapter, UI integration | `Alert` |
| `sih.v1.alert.acknowledged` | Event Response | Notification adapter, UI integration | `Alert` |
| `sih.v1.alert.closed` | Event Response | Notification adapter, UI integration | `Alert` |

## 4. PATCH Semantics

Per [api-governance.md](api-governance.md):

- `PATCH` accepts only explicitly documented lifecycle/configuration fields
- Requires optimistic concurrency via `version` / ETag semantics
- Deleting shared history is NOT an ordinary API operation

## 5. List API Semantics

- All list endpoints use documented **cursor pagination**
- Filter names are documented per endpoint
- Authorization is required
- No private database shape leaks through query parameters or responses

## 6. Error Responses

All non-2xx API responses return `{ "error": ErrorResponse }` per the canonical error contract.

HTTP status mapping (from [api-governance.md](api-governance.md)):

| HTTP Status | Meaning |
|---|---|
| 400 | Malformed payload |
| 401 | Unauthenticated |
| 403 | Unauthorized |
| 404 | Resource not found |
| 409 | Version/idempotency conflict |
| 422 | Semantically invalid contract payload |
| 429 | Capacity/rate limit |
| 500 | Unexpected internal error |
| 502 | Dependency failure |
| 503 | Service unavailable |
| 504 | Timeout |

## 7. Versioning Policy

Status: LOCKED (DR-044, DR-045)

| Change type | Action required |
|---|---|
| Documentation-only | Patch version bump |
| Compatible additive (new optional field/endpoint) | Minor version bump + ACA approval |
| Breaking (required field, type change, removal, enum change) | New major version (`/api/v2/`), migration guide, parallel support period, ACA approval |

Deprecation requires: announcement, affected consumer list, end date, migration guide, contract tests — all before removal.

## 8. Forbidden Practices

- ❌ A consumer modifying a provider's API contract without ACA approval
- ❌ Silently committing breaking API changes
- ❌ Two services independently owning the same API endpoint
- ❌ Exposing private database structure through API query parameters
- ❌ Using REST for high-frequency analytics observation transport
- ❌ Inventing API endpoints outside the governed baseline without ACA approval
