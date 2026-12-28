# Decision Register

> Status: Phase 0 — Canonical Contract Decision Package
> Date: 2026-09-14

## Status Definitions

| Status | Meaning |
|---|---|
| **LOCKED** | Final decision. Derived from or consistent with existing authoritative documentation. Changing requires ACA-approved change request |
| **PROVISIONALLY LOCKED** | Adopted for design purposes. The authoritative documentation uses language like "proposed" or the decision involves a technology choice not yet field-validated. May be revised before implementation |
| **DEFERRED** | Cannot be responsibly determined yet. Explicitly listed as an open question in the SRS or requires external input |
| **OPEN** | Identified as needing a decision but no position has been taken |

---

## Identifier & Format Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-001 | Use UUIDv7 for all canonical entity identifiers | PROVISIONALLY LOCKED | 2026-09-14 | Time-sortable, globally unique without coordination, excellent B-tree performance. Canonical-contracts.md §1 calls this a "proposed design decision". Python requires third-party library | [canonical-contracts.md](canonical-contracts.md) §1 | All entities, all services, database schemas | Yes, with migration — but would affect every entity |
| DR-037 | `zone_version` is a monotonically increasing integer per `zone_id` (not UUIDv7) | LOCKED | 2026-09-14 | Zone versions are sequentially meaningful; integer is more natural for version counting | [canonical-contracts.md](canonical-contracts.md) §4 — Zone entity | Intrusion service, IntrusionEvent, zone evaluation | No — version ordering semantics depend on integers |
| DR-046 | All field names use `snake_case` | LOCKED | 2026-09-14 | Explicit convention in canonical-contracts.md §1 | [canonical-contracts.md](canonical-contracts.md) §1 | All schemas, models, APIs | No |

## Time Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-027 | All canonical timestamps are RFC 3339 with Z (UTC) | LOCKED | 2026-09-14 | Explicit requirement in canonical-contracts.md §1 | [canonical-contracts.md](canonical-contracts.md) §1 | All services, all schemas | No |
| DR-022 | Clock skew tolerance is configurable; proposed default 5 seconds | PROVISIONALLY LOCKED | 2026-09-14 | Canonical-contracts.md §1 uses "proposed default" language | [canonical-contracts.md](canonical-contracts.md) §1 | Event ordering, stale-event handling | Yes — configuration value |
| DR-038 | Timestamp precision: millisecond (3 decimal places) | PROVISIONALLY LOCKED | 2026-09-14 | Sufficient for video frame timing; microsecond may be adopted if needed | Engineering decision | All timestamp fields | Yes — additive precision change |
| DR-042 | Event ordering: primary by `event_at`, secondary by `published_at`, tertiary by entity ID | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §1 | [canonical-contracts.md](canonical-contracts.md) §1 | All event consumers, correlation, response | No |
| DR-043 | Stale events are retained/quarantined, never silently reinterpreted as current | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §1, SRS §27.5 | [canonical-contracts.md](canonical-contracts.md) §1, [SRS](srs.md) §27.5 | Event processing, correlation | No |

## Spatial Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-028 | Bounding box is `x_min/y_min/x_max/y_max` with named fields — `[x,y,w,h]` is FORBIDDEN | LOCKED | 2026-09-14 | Explicit requirement in canonical-contracts.md §2, SRS core rules, README | [canonical-contracts.md](canonical-contracts.md) §2, [SRS](srs.md), [README.md](../README.md) | All spatial entities | No |
| DR-029 | Three coordinate spaces: `pixel_frame`, `normalized_frame`, `geographic` | LOCKED | 2026-09-14 | Derived from canonical-contracts.md §2 | [canonical-contracts.md](canonical-contracts.md) §2 | All spatial entities, zone evaluation | No |

## Confidence Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-030 | All confidence scores are [0,1] with named semantics; generic `confidence` is FORBIDDEN | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §2, ai-coding-agent-rules Rule 6 | [canonical-contracts.md](canonical-contracts.md) §2, [ai-coding-agent-rules.md](ai-coding-agent-rules.md) Rule 6 | All observation/event entities | No |

## Evidence Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-031 | Evidence by reference only (`EvidenceReference`); embedded binaries FORBIDDEN | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §2, SRS §6, §27.4 | [canonical-contracts.md](canonical-contracts.md) §2, [SRS](srs.md) | All observation/event entities | No |

## Entity Consolidation Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-002 | `EnvironmentContext` consolidated into `QualityContext` | LOCKED | 2026-09-14 | Canonical-contracts.md §4 defines QualityContext with all environment fields. No separate entity exists in the authoritative docs | [canonical-contracts.md](canonical-contracts.md) §4 | Preprocessing, analytics consumers | Yes — but would require new entity + contract change |
| DR-003 | Use `PlateObservation` instead of `ANPRResult` | LOCKED | 2026-09-14 | Canonical-contracts.md §4 defines PlateObservation. ANPRResult does not exist | [canonical-contracts.md](canonical-contracts.md) §4 | Vehicle/ANPR, validation, correlation | No — canonical name |
| DR-004 | Use `IntrusionEvent` instead of `IntrusionObservation` | LOCKED | 2026-09-14 | Canonical-contracts.md §4 defines IntrusionEvent. IntrusionObservation does not exist | [canonical-contracts.md](canonical-contracts.md) §4 | Intrusion, validation, correlation | No — canonical name |
| DR-005 | Use `Alert` instead of `AlertCandidate` | LOCKED | 2026-09-14 | Canonical-contracts.md §4 defines Alert with lifecycle. No candidate state for alerts | [canonical-contracts.md](canonical-contracts.md) §4 | Event Response | No — canonical name |
| DR-006 | `IdentityCandidate` is represented by `IdentityMatch` with `identity_state=candidate` | LOCKED | 2026-09-14 | IdentityMatch.identity_state enum includes `candidate`. Separate entity would duplicate semantics | [canonical-contracts.md](canonical-contracts.md) §4–§5 | Identity, validation, correlation | No |
| DR-007 | `ValidationRequest` is internal transport, not canonical entity | LOCKED | 2026-09-14 | Triggering validation is a service-internal concern. Not defined in canonical contracts | Engineering decision, no canonical authority for it | Validation service internal | Yes — could be promoted if cross-service need arises |
| DR-008 | `StreamSession` is internal to Ingestion | LOCKED | 2026-09-14 | Stream entity with status lifecycle + FrameContext covers cross-service needs. Session is transient connection state | Engineering decision, [canonical-contracts.md](canonical-contracts.md) §4 | Ingestion internal | Yes — could be promoted if other services need session awareness |
| DR-009 | `TrackAssociation` is DEFERRED | DEFERRED | 2026-09-14 | Cross-camera track association explicitly deferred: "cannot be inferred by renaming a track to an identity" | [system-architecture.md](system-architecture.md) §Processing decisions | Future cross-camera feature | N/A — deferred |
| DR-010 | `VehicleClassification` is a field (`vehicle_class`) within `VehicleObservation` | LOCKED | 2026-09-14 | Canonical-contracts.md §4 defines vehicle_class as a field on VehicleObservation, not a separate entity | [canonical-contracts.md](canonical-contracts.md) §4 | Vehicle analytics | No |
| DR-011 | `BoundaryCrossing` is spatial detail within `IntrusionEvent` | LOCKED | 2026-09-14 | IntrusionEvent.transition + spatial_validation covers crossing semantics. Separate entity is unnecessary | [canonical-contracts.md](canonical-contracts.md) §4 | Intrusion | No |
| DR-012 | `ZoneVersion` is versioning mechanism within `Zone` (zone_version field) | LOCKED | 2026-09-14 | Zone entity has zone_version field. Updates create new versions. This is versioning strategy, not a separate entity | [canonical-contracts.md](canonical-contracts.md) §4 | Intrusion, zone evaluation | No |
| DR-013 | `ServiceConfig` is internal to each service | LOCKED | 2026-09-14 | Service configuration is private. Shared config needs handled by orchestrator | Engineering decision | Each service internal | Yes |
| DR-014 | `StreamConfig` is internal to Ingestion/Platform | LOCKED | 2026-09-14 | Stream configuration is private to Ingestion | Engineering decision | Ingestion internal | Yes |
| DR-015 | `NotificationDelivery` is internal to Notification entity | LOCKED | 2026-09-14 | Delivery tracking (attempt_count, receipt/error) lives within Notification entity | [canonical-contracts.md](canonical-contracts.md) §4 | Event Response | Yes |
| DR-016 | `ModuleCapability` is nested structure within `ModuleRegistration` | LOCKED | 2026-09-14 | Capabilities are a property of a module registration, not standalone entities | Engineering decision | Orchestrator | Yes |
| DR-017 | `ServiceStatus` consolidated into `HealthStatus` | LOCKED | 2026-09-14 | HealthStatus covers all service status needs per canonical-contracts.md §4 | [canonical-contracts.md](canonical-contracts.md) §4 | All services | No |

## Architecture Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-018 | Orchestrator under Platform ownership | LOCKED | 2026-09-14 | Ownership matrix assigns "Orchestration/control routing" to Platform owner | [ownership.md](ownership.md) | Orchestrator, all services | No — ownership assignment |
| DR-019 | 9 logical service sandboxes (orchestrator, preprocessing, human, vehicle, identity, intrusion, validation, event-intelligence, event-response) | LOCKED | 2026-09-14 | Derived from ownership matrix protected repository rule plus preprocessing | [ownership.md](ownership.md) | All services | Adding services: yes. Removing: requires change request |
| DR-020 | Identity is a separate service from Human Analytics | LOCKED | 2026-09-14 | Ownership matrix defines separate owners: "Human analytics owner" vs "Human identification owner" | [ownership.md](ownership.md) | Human, Identity services | No — separate ownership |
| DR-021 | Validation is a single service with per-type sub-modules | PROVISIONALLY LOCKED | 2026-09-14 | Ownership says "Corresponding validator owner" — suggests per-type ownership. Single service is pragmatic for prototype | Engineering decision, [ownership.md](ownership.md) | Validation service | Yes — could split into per-type services |
| DR-032 | Four-level intelligence model (Observation→Event→Incident→Alert) is DISTINCT | LOCKED | 2026-09-14 | Explicit in SRS §13–§14, canonical-contracts.md §4 | [SRS](srs.md) §13–§14 | Event Intelligence, Event Response, UI | No |
| DR-033 | One canonical representation per shared entity | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §4 — "exactly one canonical representation per shared entity" | [canonical-contracts.md](canonical-contracts.md) | All entities | No |
| DR-034 | Observation/event transport is async; control/query is REST | LOCKED | 2026-09-14 | Explicit in api-governance.md §1: "REST is not the default transport for high-rate perception output" | [api-governance.md](api-governance.md) §1 | All services | No — fundamental design |
| DR-036 | `ModuleRegistration` as new canonical entity for orchestrator | PROVISIONALLY LOCKED | 2026-09-14 | Required for orchestrator module-registration capability. Not in existing canonical-contracts.md — pending ACA approval | Task requirement, engineering decision | Orchestrator, all modules | Yes — pending ACA review |
| DR-039 | Enumerations are closed within a major version | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §1 | [canonical-contracts.md](canonical-contracts.md) §1 | All schemas | No |
| DR-040 | Error response uses canonical ErrorResponse structure | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §4, api-governance.md §Error contract | [canonical-contracts.md](canonical-contracts.md) §4, [api-governance.md](api-governance.md) | All services | No |
| DR-041 | Idempotency via entity ID + idempotency key; duplicates are no-op | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §6, SRS §27.5 | [canonical-contracts.md](canonical-contracts.md) §6, [SRS](srs.md) §27.5 | All event producers, Event Response | No |
| DR-044 | SemVer for schema_version, model_version; URL path for API version | LOCKED | 2026-09-14 | Explicit in canonical-contracts.md §1, §7, api-governance.md §Versioning | [canonical-contracts.md](canonical-contracts.md), [api-governance.md](api-governance.md) | All schemas, APIs | No |
| DR-045 | API versioning via URL path (`/api/v1/`) | LOCKED | 2026-09-14 | Explicit in api-governance.md §1 | [api-governance.md](api-governance.md) §1 | All REST APIs | No |

## Contract Governance Decisions

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-035 | Contract source-of-truth hierarchy: canonical-contracts.md → JSON Schema → Pydantic → OpenAPI → DB models | LOCKED | 2026-09-14 | contracts/README.md establishes that human-readable baseline is in docs/canonical-contracts.md. Machine-readable schemas are derived and validated against it | [contracts/README.md](../contracts/README.md) | All contracts, CI | No — fundamental governance |
| DR-047 | Contract drift detected via automated CI checks between JSON Schema ↔ Pydantic ↔ OpenAPI ↔ examples | PROVISIONALLY LOCKED | 2026-09-14 | Necessary to prevent contract drift. Specific CI tooling not yet selected | Engineering decision | CI pipeline, all contracts | Yes — tooling may change |

## Technology Decisions (Deferred)

| ID | Decision | Status | Date | Reason | Source/Authority | Affected components | Reversible? |
|---|---|---|---|---|---|---|---|
| DR-023 | Database technology is DEFERRED (prototype: SQLite; production: TBD) | DEFERRED | 2026-09-14 | SRS §24.5 explicitly defers database selection | [SRS](srs.md) §24.5 | Database layer | N/A |
| DR-024 | Event broker technology is DEFERRED | DEFERRED | 2026-09-14 | API governance intentionally defers broker selection | [api-governance.md](api-governance.md) §1 | Event transport layer | N/A |
| DR-025 | Evidence storage backend is DEFERRED | DEFERRED | 2026-09-14 | SRS §24.5 defers object/evidence store | [SRS](srs.md) §24.5 | Evidence layer | N/A |
| DR-026 | Authentication provider is DEFERRED | DEFERRED | 2026-09-14 | SRS §24.5 defers authentication provider | [SRS](srs.md) §24.5 | Auth layer | N/A |
