# Canonical Contract Decision Package

> **SIH26187 — AI-Based Intelligent Video Analytics Platform for Border Surveillance**
> Phase 0 — Design Freeze Before Implementation
> Date: 2026-09-14
> Principle: *Decide first. Generate second. Implement third.*

## 1. Purpose

This package freezes the domain model and shared contracts before any machine-readable artifact (JSON Schema, Pydantic model, OpenAPI specification, database migration, or service code) is generated.

All decisions in this package are derived from the authoritative project documentation using the established authority hierarchy.

## 2. Authority Hierarchy

| Priority | Source | Governs |
|---|---|---|
| 1 | Contract Source-of-Truth Policy ([contracts/README.md](../contracts/README.md)) | What is the canonical contract and where it lives |
| 2 | [API Governance](api-governance.md) | API behavior, transport, versioning, error semantics |
| 3 | [Canonical Contracts](canonical-contracts.md) | Entity definitions, field semantics, reusable structures |
| 4 | [SRS](srs.md) | Functional requirements, constraints, acceptance criteria |
| 5 | [System Architecture](system-architecture.md) | Logical boundaries, plane rules, interface rules |
| 6 | [Ownership Matrix](ownership.md) | Who owns what |
| 7 | [Integration Test Strategy](integration-test-strategy.md), [AI Rules](ai-coding-agent-rules.md), [CONTRIBUTING.md](../CONTRIBUTING.md), [Traceability](traceability.md) | Testing, governance, development process |

**Conflict resolution:** If sources conflict, the higher-priority source prevails. Conflicts are reported, not silently resolved.

## 3. Contract Source-of-Truth Hierarchy

Status: **LOCKED** (DR-035)

The following hierarchy determines which artifact is authoritative when drift is detected:

```text
1. docs/canonical-contracts.md        ← Human-readable prose specification (ULTIMATE AUTHORITY)
         ↓
2. contracts/schemas/*.json           ← Machine-readable JSON Schema (derived from #1)
         ↓
3. shared/ Pydantic models            ← Python domain models (validated against #2 in CI)
         ↓
4. contracts/openapi/*.yaml           ← OpenAPI specification (validated against #2 in CI)
         ↓
5. Database models (SQLAlchemy)       ← Persistence implementation (validated against #2 in CI)
```

**Rule:** When any lower-level artifact conflicts with a higher-level artifact, the higher-level artifact is correct and the lower-level artifact must be fixed.

**Drift detection (DR-047 — PROVISIONALLY LOCKED):**

| Check | Validates |
|---|---|
| JSON Schema ↔ contract examples | Every example fixture validates against its JSON Schema |
| Pydantic models ↔ JSON Schema | Pydantic model fields, types, and constraints match JSON Schema |
| OpenAPI ↔ JSON Schema | Request/response bodies reference correct JSON Schema definitions |
| Database models ↔ JSON Schema | DB model columns and types are consistent with schema field definitions |
| Invalid examples ↔ JSON Schema | Invalid fixtures are correctly rejected by JSON Schema validation |

All checks run in CI. Contract drift fails the build.

## 4. Specification Conflicts Found

### Status: NO BLOCKING CONFLICTS

The authoritative documentation set is internally consistent. All ambiguities identified in the Architecture Readiness Assessment have been resolved by deferring to the canonical contracts document as the higher-priority authority.

No `CONTRACT / SPECIFICATION CONFLICT` reports are necessary.

## 5. Package Contents

This decision package comprises the following documentation:

| Document | Purpose | Location |
|---|---|---|
| **This document** | Master decision package overview and governance | [canonical-contract-decision-package.md](canonical-contract-decision-package.md) |
| **Domain Model Catalogue** | Definitive list of all 21 canonical entities with full metadata | [domain-model-catalogue.md](domain-model-catalogue.md) |
| **Identifier Governance** | All canonical identifiers with format, ownership, lifecycle | [identifier-governance.md](identifier-governance.md) |
| **Time Governance** | Timestamp policy, ordering, skew handling | [time-governance.md](time-governance.md) |
| **Spatial Governance** | Coordinate model, bounding box, zone geometry | [spatial-governance.md](spatial-governance.md) |
| **Confidence Governance** | Named confidence semantics, ranges, sources | [confidence-governance.md](confidence-governance.md) |
| **Evidence Governance** | Evidence reference model, lifecycle, forbidden practices | [evidence-governance.md](evidence-governance.md) |
| **Module Boundaries** | 9 service definitions with responsibilities, inputs, outputs | [module-boundaries.md](module-boundaries.md) |
| **API Ownership** | REST and event transport ownership, versioning | [api-ownership.md](api-ownership.md) |
| **Database Ownership** | Write authority, read consumers, migration rules | [database-ownership.md](database-ownership.md) |
| **Decision Register** | 47 architectural decisions with status and rationale | [decision-register.md](decision-register.md) |
| **Open Questions** | 23 open questions and 5 assumptions | [open-questions.md](open-questions.md) |

## 6. Summary: Canonical Domain Entities

21 canonical entities + 7 reusable structures:

### Canonical Domain Entities (Persistent, Shared)

| # | Entity | Domain | Owner | Identifier |
|---|---|---|---|---|
| 1 | Camera | Infrastructure | Platform/Ingestion | `camera_id` |
| 2 | Stream | Infrastructure | Platform/Ingestion | `stream_id` |
| 3 | FrameContext | Video | Ingestion | `frame_id` |
| 4 | QualityContext | Preprocessing | Preprocessing | `frame_id` (ref) |
| 5 | Track | Tracking | Human/Vehicle analytics | `track_id` |
| 6 | HumanObservation | Human | Human analytics | `observation_id` |
| 7 | VehicleObservation | Vehicle | Vehicle/ANPR | `observation_id` |
| 8 | PlateObservation | Vehicle/ANPR | Vehicle/ANPR | `observation_id` |
| 9 | FaceObservation | Identity | Identity | `observation_id` |
| 10 | IdentityMatch | Identity | Identity | `identity_match_id` |
| 11 | Zone | Spatial/Intrusion | Intrusion | `zone_id` |
| 12 | IntrusionEvent | Intrusion | Intrusion | `event_id` |
| 13 | ValidationResult | Validation | Validation | `validation_id` |
| 14 | Observation | Intelligence (envelope) | Event/Response (query) | `observation_id` |
| 15 | Event | Intelligence | Event Intelligence / Event Response | `event_id` |
| 16 | Incident | Intelligence | Event Intelligence | `incident_id` |
| 17 | Alert | Event/Response | Event Response | `alert_id` |
| 18 | Notification | Event/Response | Event Response | `notification_id` |
| 19 | HealthStatus | Operations | Each service | (service + observed_at) |
| 20 | AuditRecord | Operations | System | `audit_id` |
| 21 | ModuleRegistration | Orchestration | Orchestrator | `module_id` |

### Canonical Reusable Structures (Embedded)

| # | Structure | Purpose |
|---|---|---|
| 1 | MessageEnvelope | Standard event message wrapper |
| 2 | ModelProvenance | Model/version identification |
| 3 | BoundingBox | Spatial rectangle (x_min/y_min/x_max/y_max) |
| 4 | EvidenceReference | Media/evidence pointer |
| 5 | SourceReference | Source camera/stream/frame pointer |
| 6 | EntityReference | Generic entity pointer |
| 7 | ErrorResponse | Standard error response |

### Rejected / Consolidated (15 proposed → 0 new entities)

StreamSession, EnvironmentContext, TrackAssociation, IdentityCandidate, VehicleClassification, BoundaryCrossing, ZoneVersion, ANPRResult, AlertCandidate, ValidationRequest, ServiceConfig, StreamConfig, NotificationDelivery, ModuleCapability, ServiceStatus — all resolved via consolidation, deferral, or classification as internal. See [domain-model-catalogue.md §5](domain-model-catalogue.md#5-rejected--consolidated-entities).

## 7. Summary: Service Boundaries

| Service | Owner role | Produces | Consumes |
|---|---|---|---|
| orchestrator | Platform | Routing decisions, configuration, health aggregation | ModuleRegistration, HealthStatus |
| preprocessing | Environment/Vision | QualityContext | FrameContext |
| human | Human analytics | Track (human), HumanObservation | FrameContext, QualityContext |
| vehicle | Vehicle/ANPR | Track (vehicle), VehicleObservation, PlateObservation | FrameContext, QualityContext |
| identity | Human identification | FaceObservation, IdentityMatch | HumanObservation, FrameContext, QualityContext |
| intrusion | Intrusion | IntrusionEvent, Zone (CRUD) | Track, Zone, observation positions |
| validation | Validation | ValidationResult | All canonical observations/events |
| event-intelligence | Event Intelligence | Event, Incident | Observations, ValidationResult, IntrusionEvent |
| event-response | Event/Response | Alert, Notification, AuditRecord, query APIs | Event, Incident |

## 8. Summary: Decision Status

| Status | Count | Examples |
|---|---|---|
| **LOCKED** | 37 | Bounding box format, timestamp standard, four-level model, entity consolidations, snake_case, evidence by reference, API versioning |
| **PROVISIONALLY LOCKED** | 6 | UUIDv7, clock skew default, timestamp precision, validation service structure, ModuleRegistration entity, contract drift CI |
| **DEFERRED** | 5 | Database technology, event broker, evidence storage, authentication, TrackAssociation |
| **OPEN** | 0 | — |

## 9. Summary: Idempotency and Ordering

### Idempotency (DR-041 — LOCKED)

| Rule | Description |
|---|---|
| Entity ID as idempotency key | The entity ID (observation_id, event_id, etc.) serves as the primary idempotency key |
| Retry identity | Retried publications retain the same entity ID; transport message_id may differ |
| Duplicate delivery | Event/Response treats duplicates as no-op or recorded duplicate — never a second incident/alert |
| Replay | Replayed messages processed idempotently; outcome is observable |

### Ordering (DR-042 — LOCKED)

| Rule | Description |
|---|---|
| Ordering precedence | `event_at` → `published_at` → entity ID |
| Transport ≠ occurrence | Transport delivery order does NOT equal event occurrence order |
| Late events | Retained/tagged as late-arriving; do NOT overwrite more-recent state |
| Stale events | Retained/quarantined per policy; never silently reinterpreted as current (DR-043) |
| Out-of-order | Evaluated by `event_at` with configured skew tolerance; recorded via supersession, not history overwrite |

### Correlation Windows

| Parameter | Status |
|---|---|
| Temporal correlation window | DEFERRED — depends on incident taxonomy/rules (SRS §24.7) |
| Spatial correlation proximity | DEFERRED — depends on zone and camera configuration |
| Cross-module correlation rules | DEFERRED — Event Intelligence rule content is future work |

## 10. Summary: Versioning (DR-044, DR-045 — LOCKED)

| Artifact | Versioning scheme | Breaking change handling |
|---|---|---|
| API | URL path (`/api/v1/`, `/api/v2/`) | New major version + migration guide + parallel support period |
| Schema | SemVer (`schema_version` field) | New major version + migration plan + fixture updates |
| Event | SemVer (via schema_version in envelope) | New major event version + coexistence plan |
| Module | SemVer (in ModuleRegistration) | Module owner responsibility |
| Model | SemVer (`model_version` in ModelProvenance) | Module owner responsibility; does not affect domain contracts |

| Change classification | Action required |
|---|---|
| Documentation-only | Patch version bump |
| Compatible additive (new optional field/endpoint) | Minor version bump + ACA approval |
| Breaking (required field, type change, removal, enum change, semantic change) | New major version + migration + ACA approval |
| Deprecated | Announcement + consumer notification + end date + migration guide + tests |

## 11. Summary: Error Semantics (DR-040 — LOCKED)

Global error model: `ErrorResponse` structure (see [domain-model-catalogue.md §3.7](domain-model-catalogue.md#37-errorresponse)).

| Error classification | HTTP status | Retryable? |
|---|---|---|
| Malformed payload | 400 | No |
| Unauthenticated | 401 | No (fix credentials) |
| Unauthorized | 403 | No (fix permissions) |
| Resource not found | 404 | No |
| Version/idempotency conflict | 409 | Yes (with correct version) |
| Semantically invalid | 422 | No (fix payload) |
| Rate limit | 429 | Yes (after backoff) |
| Internal error | 500 | Yes (transient) |
| Dependency failure | 502 | Yes (transient) |
| Service unavailable | 503 | Yes (transient) |
| Timeout | 504 | Yes (transient) |

Error messages NEVER expose: credentials, embeddings, raw source URIs, internal filesystem paths, PII.

## 12. Self-Audit Checklist

| # | Check | Status |
|---|---|---|
| 1 | Every canonical entity has exactly one definition | ✅ 21 entities, each defined once in domain-model-catalogue.md |
| 2 | Every shared entity has exactly one owner | ✅ Verified in domain-model-catalogue.md and ownership cross-check |
| 3 | Every API has exactly one owner | ✅ Verified in api-ownership.md |
| 4 | Every database domain entity has exactly one write owner | ✅ Verified in database-ownership.md |
| 5 | Every global identifier has defined semantics | ✅ 20 identifiers in identifier-governance.md |
| 6 | All timestamps have defined semantics | ✅ 16 timestamp fields in time-governance.md |
| 7 | All coordinate representations are unambiguous | ✅ BoundingBox, 3 coordinate spaces in spatial-governance.md |
| 8 | Confidence values are semantically defined | ✅ 9 named confidence types in confidence-governance.md |
| 9 | Evidence references are defined | ✅ EvidenceReference in evidence-governance.md |
| 10 | Observation/Event/Incident/Alert are distinct | ✅ Four-level model in domain-model-catalogue.md §4 |
| 11 | Module boundaries are explicit | ✅ 9 services in module-boundaries.md |
| 12 | Orchestration responsibilities are explicit | ✅ Orchestrator boundary in module-boundaries.md §3 |
| 13 | Communication patterns are defined | ✅ REST vs event transport in api-ownership.md §1 |
| 14 | Versioning is defined | ✅ SemVer + URL path in decision-register.md (DR-044, DR-045) |
| 15 | Error semantics are defined | ✅ ErrorResponse + HTTP mapping in §11 above |
| 16 | Idempotency is defined | ✅ §9 above, DR-041 |
| 17 | Ordering/staleness is defined | ✅ §9 above, DR-042, DR-043 |
| 18 | Contract source-of-truth is explicitly defined | ✅ §3 above, DR-035 |
| 19 | Contract drift detection is defined | ✅ §3 above, DR-047 |
| 20 | No unresolved issue silently converted to implementation assumption | ✅ 23 open questions + 5 assumptions explicitly registered in open-questions.md |
