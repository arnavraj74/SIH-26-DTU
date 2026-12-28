# Domain Model Catalogue

> Authority: [canonical-contracts.md](canonical-contracts.md), [SRS](srs.md) §12–§14, §27, [ownership.md](ownership.md)
> Status: Phase 0 — Canonical Contract Decision Package

## Table of Contents

1. [Entity Classification](#1-entity-classification)
2. [Canonical Domain Entities](#2-canonical-domain-entities)
3. [Canonical Reusable Structures](#3-canonical-reusable-structures)
4. [Four-Level Intelligence Model](#4-four-level-intelligence-model)
5. [Rejected / Consolidated Entities](#5-rejected--consolidated-entities)
6. [Observation Ownership](#6-observation-ownership)
7. [Quality / Environment Decision](#7-quality--environment-decision)

---

## 1. Entity Classification

| Classification | Description | Persistence | Governed by |
|---|---|---|---|
| **Canonical domain entity** | A shared business/domain concept with a defined owner, identifier, lifecycle, and contract | Yes (shared domain store) | ACA + owning service |
| **Canonical reusable structure** | A shared value object embedded within entities; not independently persisted or identified | No (embedded) | ACA |
| **Canonical error contract** | The shared error response structure | No (transient response) | ACA |
| **Internal transport object** | A module-internal mechanism not part of the canonical domain model | No (module-private) | Module owner |

---

## 2. Canonical Domain Entities

### 2.1 Camera

| Property | Value |
|---|---|
| **Purpose** | Represents a physical camera device registered with the platform |
| **Domain** | Infrastructure |
| **Owner** | Platform/Ingestion |
| **Primary identifier** | `camera_id` (UUIDv7) |
| **Lifecycle** | `registered` → `online` → `degraded` → `offline` → `retired` |
| **Producer(s)** | Platform/Ingestion (registration, status updates) |
| **Consumer(s)** | All analytics modules, UI, orchestrator |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API) |
| **Versioned?** | `schema_version`; entity has `updated_at` for optimistic concurrency |
| **Relationships** | Parent of `Stream`, referenced by `Zone`, `FrameContext`, `Track` |
| **Required fields** | `camera_id`, `display_name`, `status`, `created_at`, `updated_at` |
| **Optional fields** | `location` (geographic), `capabilities`, `active_stream_id` |
| **Forbidden fields / data** | Raw stream credentials, internal network addresses exposed to UI |
| **Open questions** | Camera capability schema detail; geographic location format (GeoJSON point assumed) |

---

### 2.2 Stream

| Property | Value |
|---|---|
| **Purpose** | Represents a video stream from a registered camera |
| **Domain** | Infrastructure |
| **Owner** | Platform/Ingestion |
| **Primary identifier** | `stream_id` (UUIDv7) |
| **Lifecycle** | Created at registration; status: `active`, `paused`, `disconnected`, `retired` |
| **Producer(s)** | Platform/Ingestion |
| **Consumer(s)** | All analytics, orchestrator |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API — but source URI is secret/config, never returned to UI) |
| **Versioned?** | `schema_version` |
| **Relationships** | Child of `Camera`; parent of `FrameContext`; referenced by `Track` |
| **Required fields** | `stream_id`, `camera_id`, `source_type`, `status`, `created_at`, `updated_at` |
| **Optional fields** | Sampling configuration version |
| **Forbidden fields / data** | Source URI (secret), stream credentials, raw connection details in API responses |
| **Open questions** | None |

**`source_type` enum:** `rtsp`, `ip_camera`, `recorded`, `simulated`

---

### 2.3 FrameContext

| Property | Value |
|---|---|
| **Purpose** | Provides context for a processed video frame — source identification, timing, dimensions |
| **Domain** | Video / Infrastructure |
| **Owner** | Ingestion |
| **Primary identifier** | `frame_id` (UUIDv7) |
| **Lifecycle** | Created at frame ingestion; immutable once published |
| **Producer(s)** | Ingestion |
| **Consumer(s)** | Preprocessing, all analytics modules |
| **Persistence required?** | Yes (as context; may be ephemeral in high-throughput scenarios — retention policy deferred) |
| **Externally exposed?** | Yes (via event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `camera_id`, `stream_id`; contains `EvidenceReference`; consumed by analytics |
| **Required fields** | `frame_id`, `camera_id`, `stream_id`, `event_at`, `ingested_at`, `frame_width`, `frame_height`, `orientation_degrees`, `evidence` |
| **Optional fields** | `frame_sequence`, sampling configuration version |
| **Forbidden fields / data** | Raw frame pixel data (use `EvidenceReference` instead) |
| **Open questions** | Frame retention policy; high-throughput persistence strategy |

---

### 2.4 QualityContext

| Property | Value |
|---|---|
| **Purpose** | Quality and environment assessment of a frame — enables downstream analytics to understand input reliability |
| **Domain** | Video / Preprocessing |
| **Owner** | Environment/Vision (Preprocessing) |
| **Primary identifier** | References `frame_id` (no separate entity ID — one QualityContext per frame) |
| **Lifecycle** | Created at quality assessment; immutable once published |
| **Producer(s)** | Preprocessing |
| **Consumer(s)** | All analytics modules, validation, correlation |
| **Persistence required?** | Yes (tied to frame lifecycle) |
| **Externally exposed?** | Yes (via event transport, referenced in observations) |
| **Versioned?** | `schema_version` |
| **Relationships** | Linked to `FrameContext` via `frame_id`; referenced by observations as `quality_context_ref` |
| **Required fields** | `frame_id`, `quality_score`, `lighting_condition`, `enhancement_status`, `assessed_at` |
| **Optional fields** | `brightness`, `contrast`, `blur`, `noise`, `visibility`, `fog_haze`, `weather_classification`, `resolution_adequate`, `reasons` |
| **Forbidden fields / data** | None — but quality_score MUST NOT be used as a global frame discard threshold |
| **Open questions** | None (see §7 for EnvironmentContext resolution) |

**`lighting_condition` enum:** `day`, `night`, `dawn_dusk`, `unknown`

**`enhancement_status` enum:** `not_attempted`, `applied`, `not_needed`, `failed`

**Critical rule:** Poor quality does NOT mean the frame is discarded. Quality context is **advisory metadata**, not a universal drop threshold. Each analytics consumer applies its own documented capability thresholds and must return a reason for an unavailable/withheld result.

---

### 2.5 Track

| Property | Value |
|---|---|
| **Purpose** | Time-bounded association of repeated detections of the same entity in one stream |
| **Domain** | Tracking |
| **Owner** | Human analytics (for `entity_kind=human`) or Vehicle analytics (for `entity_kind=vehicle`) |
| **Primary identifier** | `track_id` (UUIDv7) |
| **Lifecycle** | `active` → `ended` or `lost`; termination includes reason |
| **Producer(s)** | Human analytics, Vehicle analytics |
| **Consumer(s)** | Identity, validation, intrusion, correlation, response, UI |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport, API) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `camera_id`, `stream_id`; parent of observations; consumed by intrusion for zone evaluation |
| **Required fields** | `track_id`, `camera_id`, `stream_id`, `entity_kind`, `started_at`, `last_seen_at`, `status` |
| **Optional fields** | Termination reason |
| **Forbidden fields / data** | Cross-camera association (deferred); identity_id replacing track_id |
| **Open questions** | Cross-camera track association mechanism (DEFERRED per system-architecture.md) |

**`entity_kind` enum:** `human`, `vehicle`

**`status` enum:** `active`, `ended`, `lost`

**Critical rules:**
- `track_id` is generated by the analytics owner and is unique within its scope
- `track_id` is NEVER recycled after tracker reset — new track = new ID
- Cross-camera association is DEFERRED and cannot be inferred by renaming a track to an identity

---

### 2.6 HumanObservation

| Property | Value |
|---|---|
| **Purpose** | A detected/tracked human in a frame, published as a canonical observation |
| **Domain** | Human Analytics |
| **Owner** | Human analytics |
| **Primary identifier** | `observation_id` (UUIDv7) |
| **Lifecycle** | Created at detection; immutable once published |
| **Producer(s)** | Human analytics |
| **Consumer(s)** | Identity (for enrichment), validation, correlation, response, UI |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport, API via Observation envelope) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `track_id`, `SourceReference`; has associated `QualityContext` ref; may be enriched by `FaceObservation` |
| **Required fields** | `observation_id`, `track_id`, `source` (SourceReference), `event_at`, `processed_at`, `bounding_box`, `model_confidence`, `model` (ModelProvenance), `quality_context_ref`, `evidence` |
| **Optional fields** | Supported attributes (explicitly named with source) |
| **Forbidden fields / data** | Identity assertion (cannot assert identity); raw model tensors/YOLO output |
| **Open questions** | Attribute schema detail (pose, clothing, etc.) — deferred to human analytics module |

---

### 2.7 VehicleObservation

| Property | Value |
|---|---|
| **Purpose** | A detected/tracked vehicle in a frame, published as a canonical observation |
| **Domain** | Vehicle Analytics |
| **Owner** | Vehicle/ANPR analytics |
| **Primary identifier** | `observation_id` (UUIDv7) |
| **Lifecycle** | Created at detection; immutable once published |
| **Producer(s)** | Vehicle analytics |
| **Consumer(s)** | Validation, correlation, response, UI |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport, API via Observation envelope) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `track_id`, `SourceReference`; has associated `QualityContext` ref; may have child `PlateObservation` |
| **Required fields** | Same as HumanObservation required fields **plus** `vehicle_class` |
| **Optional fields** | `color` (asserted only when supported by model) |
| **Forbidden fields / data** | Raw model tensors; fabricated plate text |
| **Open questions** | None |

**`vehicle_class` enum:** `car`, `motorcycle`, `bus`, `truck`, `van`, `other`, `unknown`

---

### 2.8 PlateObservation

| Property | Value |
|---|---|
| **Purpose** | A detected/read license plate associated with a vehicle observation |
| **Domain** | Vehicle/ANPR Analytics |
| **Owner** | Vehicle/ANPR analytics |
| **Primary identifier** | `observation_id` (UUIDv7) |
| **Lifecycle** | Created at plate detection; immutable once published |
| **Producer(s)** | Vehicle/ANPR analytics |
| **Consumer(s)** | Validation, correlation, response, UI |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport, API via Observation envelope) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `vehicle_observation_id`, `track_id`, `SourceReference` |
| **Required fields** | `observation_id`, `vehicle_observation_id`, `track_id`, `source`, `event_at`, `processed_at`, `bounding_box`, `plate_detection_confidence`, `ocr_confidence`, `model`, `evidence` |
| **Optional fields** | `plate_text` (nullable — MUST be null/omitted when unreadable) |
| **Forbidden fields / data** | Fabricated plate text; asserted text when OCR confidence is below threshold; raw OCR library result objects |
| **Open questions** | Normalized plate format/rules are jurisdiction-policy deferred (canonical-contracts.md §4) |

**Critical rule:** OCR failure produces an unreadable/withheld plate assertion — never invented text.

---

### 2.9 FaceObservation

| Property | Value |
|---|---|
| **Purpose** | A detected face linked to a human track, enabling identity enrichment |
| **Domain** | Identity |
| **Owner** | Human identification (Identity service) |
| **Primary identifier** | `observation_id` (UUIDv7) |
| **Lifecycle** | Created at face detection; immutable once published |
| **Producer(s)** | Identity service |
| **Consumer(s)** | Validation, correlation, response |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport; API access restricted) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `human_observation_id`, `track_id`, `SourceReference` |
| **Required fields** | `observation_id`, `human_observation_id`, `track_id`, `source`, `event_at`, `processed_at`, `bounding_box`, `face_quality_score`, `model_confidence`, `model`, `evidence` |
| **Optional fields** | None in the canonical contract |
| **Forbidden fields / data** | Face embeddings / feature vectors MUST NOT appear in this contract (canonical-contracts.md §4). Embeddings are private to the identity service |
| **Open questions** | None |

---

### 2.10 IdentityMatch

| Property | Value |
|---|---|
| **Purpose** | The result of evaluating a face observation against the identity registry |
| **Domain** | Identity |
| **Owner** | Human identification (Identity service) |
| **Primary identifier** | `identity_match_id` (UUIDv7) |
| **Lifecycle** | Created at identity evaluation; state: `no_candidate` / `candidate` / `verified` / `rejected` / `unavailable` |
| **Producer(s)** | Identity service |
| **Consumer(s)** | Validation, correlation, response |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (authorized only) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `face_observation_id`; optionally references `identity_id` (for candidate/verified states) |
| **Required fields** | `identity_match_id`, `face_observation_id`, `identity_state`, `evaluated_at`, `identity_model` (ModelProvenance), `evidence` |
| **Optional fields** | `identity_id`, `identity_confidence` (required for candidate/verified); `verification_method`, `verified_at`, `verified_by` (required for verified) |
| **Forbidden fields / data** | Embeddings; treating `candidate` as verified; consuming `identity_id` as a replacement for `track_id` |
| **Open questions** | Watch-list source, matching threshold, human-review policy, legal/privacy policy (SRS §24.3) — all DEFERRED |

**`identity_state` enum:** `no_candidate`, `candidate`, `verified`, `rejected`, `unavailable`

**Critical rules:**
- `candidate` is a possibility, NOT a person assertion — must be displayed/consumed as unverified
- Only `verified` state may support wording that an identity is verified
- `verified` requires `verification_method`, `verified_at`, `verified_by`
- `identity_id` is a stable identity-registry reference, NOT a human `track_id`
- A track is NEVER overwritten with an identity_id

---

### 2.11 Zone

| Property | Value |
|---|---|
| **Purpose** | A versioned virtual zone/fence/line bound to a camera coordinate space for intrusion detection |
| **Domain** | Spatial / Intrusion |
| **Owner** | Intrusion service |
| **Primary identifier** | `zone_id` (UUIDv7); compound identity `(zone_id, zone_version)` for versioned snapshots |
| **Lifecycle** | Created at zone definition; versioned on update; status: `active`, `inactive`, `retired` |
| **Producer(s)** | Intrusion service (CRUD) |
| **Consumer(s)** | Analytics (zone evaluation), UI |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API) |
| **Versioned?** | `zone_version` (monotonic integer per zone_id); `schema_version` |
| **Relationships** | References `camera_id`; parent of `IntrusionEvent` evaluations |
| **Required fields** | `zone_id`, `camera_id`, `zone_version`, `zone_type`, `coordinate_space`, `geometry`, `status`, `created_at`, `updated_at` |
| **Optional fields** | `display_name`, `description`, dwell configuration |
| **Forbidden fields / data** | Hard-coded geometry in analytics source code; mutable geometry on published versions |
| **Open questions** | Zone coordinate authoring UX and calibration/geospatial requirements (SRS §24.4) — DEFERRED |

**`zone_type` enum:** `area`, `fence`, `line`

**Critical rules:**
- Zone updates create a new `zone_version`; prior versions are immutable
- Prior intrusion events retain the `zone_version` against which they were evaluated
- Zone geometry must be valid (non-self-intersecting polygon, valid polyline)

---

### 2.12 IntrusionEvent

| Property | Value |
|---|---|
| **Purpose** | A boundary crossing, zone entry/exit, or dwell-exceeded event detected by zone evaluation |
| **Domain** | Intrusion |
| **Owner** | Intrusion service |
| **Primary identifier** | `event_id` (UUIDv7) |
| **Lifecycle** | Created at detection; consumed by validation and correlation |
| **Producer(s)** | Intrusion service |
| **Consumer(s)** | Validation, Event Intelligence, Event Response |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `zone_id`, `zone_version`, `camera_id`, `track_id`; optionally references observation IDs |
| **Required fields** | `event_id`, `zone_id`, `zone_version`, `camera_id`, `track_id`, `transition`, `event_at`, `event_confidence`, `spatial_validation`, `evidence` |
| **Optional fields** | Linked observation IDs |
| **Forbidden fields / data** | Hard-coded zone coordinates; mutation of zone_version after publication |
| **Open questions** | None |

**`transition` enum:** `entered`, `exited`, `crossed`, `dwell_exceeded`

---

### 2.13 ValidationResult

| Property | Value |
|---|---|
| **Purpose** | The outcome of validating a canonical observation or event against temporal, spatial, evidence, and confidence criteria |
| **Domain** | Validation |
| **Owner** | Validation service (corresponding validator type) |
| **Primary identifier** | `validation_id` (UUIDv7) |
| **Lifecycle** | Created at validation completion; immutable once published |
| **Producer(s)** | Validation service |
| **Consumer(s)** | Correlation (Event Intelligence), Event Response |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References subject via `EntityReference` (the observation or event being validated) |
| **Required fields** | `validation_id`, `subject` (EntityReference), `validator_type`, `outcome`, `validated_at`, `validation_confidence`, `reasons`, `validator_version` |
| **Optional fields** | Evidence references |
| **Forbidden fields / data** | Direct operator notification — validators MUST NOT notify operators (SRS FR-08) |
| **Open questions** | None |

**`validator_type` enum:** `human`, `vehicle_anpr`, `identity`, `intrusion`

**`outcome` enum:** `accepted`, `rejected`, `inconclusive`, `unavailable`

---

### 2.14 Observation (Envelope)

| Property | Value |
|---|---|
| **Purpose** | Polymorphic transport/query envelope carrying exactly one typed observation payload |
| **Domain** | Intelligence (transport layer) |
| **Owner** | Event/Response (for query API); producing module (for publication) |
| **Primary identifier** | `observation_id` (UUIDv7) — same ID as the contained observation |
| **Lifecycle** | Mirrors the contained observation |
| **Producer(s)** | Any analytics module (wraps their observation) |
| **Consumer(s)** | Event/Response (query), UI (API) |
| **Persistence required?** | The contained observation is persisted; the envelope itself is a query/transport view |
| **Externally exposed?** | Yes (API query responses) |
| **Versioned?** | `schema_version` |
| **Relationships** | Contains exactly one of: `HumanObservation`, `VehicleObservation`, `PlateObservation`, `FaceObservation` |
| **Required fields** | `observation_id`, `observation_type`, `source` (SourceReference), `event_at`, `processed_at`, `payload` |
| **Optional fields** | None |
| **Forbidden fields / data** | The envelope is NOT a duplication of the payload — it is a typed wrapper for polymorphic access |
| **Open questions** | None |

**`observation_type` enum:** `human`, `vehicle`, `plate`, `face`

---

### 2.15 Event

| Property | Value |
|---|---|
| **Purpose** | A meaningful occurrence or state transition — a validated, semantically significant assertion |
| **Domain** | Intelligence |
| **Owner** | Event Intelligence (creates); Event Response (lifecycle) |
| **Primary identifier** | `event_id` (UUIDv7) |
| **Lifecycle** | `observed` → `validated` / `rejected` / `superseded` (terminal: `rejected`, `superseded`) |
| **Producer(s)** | Event Intelligence, Intrusion (for IntrusionEvent) |
| **Consumer(s)** | Event Response, UI, operators |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API, event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References observation IDs via `subject_refs`; references evidence; parent of `Incident` correlation |
| **Required fields** | `event_id`, `event_type`, `state`, `event_at`, `created_at`, `event_confidence`, `subject_refs` (list of EntityReference), `evidence`, `source_refs` |
| **Optional fields** | Validation references |
| **Forbidden fields / data** | Raw model outputs; "event" as a generic catch-all (see §4) |
| **Open questions** | Complete event type taxonomy (authority-governed — types added incrementally) |

**See §4 for the full four-level intelligence model.**

---

### 2.16 Incident

| Property | Value |
|---|---|
| **Purpose** | A correlated, security-relevant collection of related events with a managed lifecycle |
| **Domain** | Intelligence |
| **Owner** | Event Intelligence |
| **Primary identifier** | `incident_id` (UUIDv7) |
| **Lifecycle** | `open` → `investigating` → `resolved` / `dismissed` (also: `open` → `escalated`); reopening requires audit record |
| **Producer(s)** | Event Intelligence |
| **Consumer(s)** | Event Response, UI, operators |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API, event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `event_ids` (list); contains `rule_version`; may trigger `Alert` |
| **Required fields** | `incident_id`, `incident_type`, `state`, `opened_at`, `updated_at`, `incident_confidence`, `event_ids`, `rule_version`, `priority` |
| **Optional fields** | Correlation rationale, evidence, escalation details |
| **Forbidden fields / data** | Private model state; raw detector outputs; verified identity assertion from candidate match alone |
| **Open questions** | Incident taxonomy/rules and operator escalation policy (SRS §24.7) — DEFERRED |

**`priority` enum:** `low`, `medium`, `high`, `critical`

**See §4 for the full four-level intelligence model.**

---

### 2.17 Alert

| Property | Value |
|---|---|
| **Purpose** | A prioritized operator-attention request associated with an event or incident |
| **Domain** | Event/Response |
| **Owner** | Event Response |
| **Primary identifier** | `alert_id` (UUIDv7) |
| **Lifecycle** | `new` → `delivered` / `delivery_failed` → `acknowledged` → `closed` |
| **Producer(s)** | Event Response |
| **Consumer(s)** | Notification adapters, UI, operators |
| **Persistence required?** | Yes |
| **Externally exposed?** | Yes (REST API, event transport) |
| **Versioned?** | `schema_version` |
| **Relationships** | References subject via `EntityReference`; references `event_or_incident_id` |
| **Required fields** | `alert_id`, `subject` (EntityReference), `priority`, `state`, `created_at`, `message`, `event_or_incident_id` |
| **Optional fields** | Acknowledgement object (actor, timestamp, reason) |
| **Forbidden fields / data** | Direct creation by analytics modules or validators |
| **Open questions** | None |

**Critical rules:**
- Acknowledgement changes operator state, NOT underlying event truth
- Alert creation follows approved severity/priority policy only
- Validators and analytics modules MUST NOT create alerts directly

**See §4 for the full four-level intelligence model.**

---

### 2.18 Notification

| Property | Value |
|---|---|
| **Purpose** | A delivery attempt for an alert through a configured notification channel |
| **Domain** | Event/Response |
| **Owner** | Event Response |
| **Primary identifier** | `notification_id` (UUIDv7) |
| **Lifecycle** | `pending` → `sent` / `failed` / `suppressed` |
| **Producer(s)** | Event Response |
| **Consumer(s)** | UI (delivery status), audit |
| **Persistence required?** | Yes |
| **Externally exposed?** | Limited (REST API for delivery status) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `alert_id` |
| **Required fields** | `notification_id`, `alert_id`, `channel`, `state`, `created_at`, `attempt_count` |
| **Optional fields** | Receipt confirmation, error details |
| **Forbidden fields / data** | Notification channel details exposing credentials |
| **Open questions** | Notification channel technology (SRS §24.5) — DEFERRED |

---

### 2.19 HealthStatus

| Property | Value |
|---|---|
| **Purpose** | Standard service health and readiness report |
| **Domain** | Operations |
| **Owner** | ACA (contract); each service (own implementation) |
| **Primary identifier** | None (keyed by `service` name + `observed_at`) |
| **Lifecycle** | Snapshot — each report is a new observation, not a mutated entity |
| **Producer(s)** | Every service |
| **Consumer(s)** | Orchestrator, monitoring, UI |
| **Persistence required?** | Optional (snapshots may be retained for history; not a transactional entity) |
| **Externally exposed?** | Yes (REST API: `GET /api/v1/health`) |
| **Versioned?** | `schema_version` |
| **Relationships** | None — standalone |
| **Required fields** | `service`, `status`, `observed_at`, `liveness`, `readiness`, `schema_version` |
| **Optional fields** | `model_status`, `model_version`, `queue_backlog`, `processing_latency`, `last_successful_inference`, `stream_status` |
| **Forbidden fields / data** | Health is status telemetry, NOT an alert substitute. Health data must not trigger alerts directly |
| **Open questions** | None |

**`status` enum:** `healthy`, `degraded`, `unhealthy`, `unknown`

---

### 2.20 AuditRecord

| Property | Value |
|---|---|
| **Purpose** | Immutable, append-only record of a security/operationally significant action |
| **Domain** | Operations |
| **Owner** | System-level (any authorized service writes its own audit records) |
| **Primary identifier** | `audit_id` (UUIDv7) |
| **Lifecycle** | Created at action; **immutable** — never updated or deleted |
| **Producer(s)** | Any authorized service |
| **Consumer(s)** | Authorized audit consumers |
| **Persistence required?** | Yes (append-only) |
| **Externally exposed?** | Limited (authorized access only) |
| **Versioned?** | `schema_version` |
| **Relationships** | References `target` (EntityReference); contains `request_id` |
| **Required fields** | `audit_id`, `occurred_at`, `actor_type`, `actor_id`, `action`, `target` (EntityReference), `outcome`, `request_id` |
| **Optional fields** | Before/after summaries (must be redacted of sensitive data) |
| **Forbidden fields / data** | Credentials, embeddings, unredacted PII, raw evidence content |
| **Open questions** | None |

**`actor_type` enum:** `user`, `service`, `system`

---

### 2.21 ModuleRegistration

| Property | Value |
|---|---|
| **Purpose** | Declaration by an analytics module of its identity, capabilities, and contract compliance for orchestrator registration |
| **Domain** | Orchestration |
| **Owner** | Orchestrator (Platform) |
| **Primary identifier** | `module_id` (UUIDv7) |
| **Lifecycle** | Created at module startup/registration; updated on configuration change; removed on deregistration |
| **Producer(s)** | Each analytics/service module (self-declares); orchestrator manages |
| **Consumer(s)** | Orchestrator, all services (capability discovery) |
| **Persistence required?** | Yes (service registry) |
| **Externally exposed?** | Yes (management/health API) |
| **Versioned?** | `schema_version` |
| **Relationships** | None (standalone registry entry) |
| **Required fields** | `module_id`, `module_type`, `version`, `capabilities` (list), `input_contracts` (list), `output_contracts` (list), `health_endpoint`, `status` |
| **Optional fields** | `configuration_schema`, `supported_modes`, `display_name` |
| **Forbidden fields / data** | Model weights, internal implementation details |
| **Open questions** | Exact capability vocabulary; module discovery mechanism (push vs pull); configuration schema format |

**Status:** PROVISIONALLY LOCKED (DR-036) — This is a new entity not in the existing canonical-contracts.md. It is required by the orchestrator design. Pending formal ACA approval for inclusion in the canonical contract set.

**`module_type` enum (proposed):** `preprocessing`, `human_analytics`, `vehicle_analytics`, `identity_analytics`, `intrusion_analytics`, `validation`, `event_intelligence`, `event_response`

---

## 3. Canonical Reusable Structures

These are shared value objects embedded within entities. They are NOT independently persisted or identified.

### 3.1 MessageEnvelope

```text
schema_version:  SemVer string
message_id:      UUIDv7 string
request_id:      UUIDv7 string
producer:        string (service name)
published_at:    RFC 3339 UTC string
payload:         object (the canonical entity)
```

Every canonical message uses this envelope (canonical-contracts.md §1).

### 3.2 ModelProvenance

```text
model_name:            string (required)
model_version:         SemVer string (required)
inference_version:     string (required)
configuration_version: string (optional)
```

Identifies the exact model/build that produced an observation.

### 3.3 BoundingBox

```text
x_min:            number (required)
y_min:            number (required)
x_max:            number (required)
y_max:            number (required)
coordinate_space: string (required) — "pixel_frame" or "normalized_frame"
```

See [spatial-governance.md](spatial-governance.md) for constraints and forbidden representations.

### 3.4 EvidenceReference

```text
evidence_id:   UUIDv7 string (required)
evidence_type: enum string (required) — frame, frame_range, video_segment, image_crop, metadata, detection_region
uri:           string (required) — opaque authorized locator
captured_at:   RFC 3339 UTC string (required)
access_scope:  string (required)
checksum:      string (optional)
start_time:    RFC 3339 UTC string (optional)
end_time:      RFC 3339 UTC string (optional)
region:        BoundingBox (optional)
```

See [evidence-governance.md](evidence-governance.md) for full rules.

### 3.5 SourceReference

```text
camera_id: UUIDv7 string (required)
stream_id: UUIDv7 string (required)
frame_id:  UUIDv7 string (required)
```

Identifies the source camera, stream, and frame for an asserted observation.

### 3.6 EntityReference

```text
entity_type: enum string (required) — camera, stream, frame, track, observation, event, incident, alert, zone, identity
entity_id:   UUIDv7 string (required)
```

Generic reference to any canonical entity. Used in `ValidationResult.subject`, `Alert.subject`, `AuditRecord.target`.

### 3.7 ErrorResponse

```text
error_code:     string (required) — namespaced SERVICE_CATEGORY_CODE
message:        string (required) — human-readable, safe
details:        object (required) — structured, safe data only
request_id:     UUIDv7 string (required)
timestamp:      RFC 3339 UTC string (required)
service:        string (required)
schema_version: SemVer string (required)
retryable:      boolean (required)
```

See api-governance.md §Error contract for HTTP status mapping.

---

## 4. Four-Level Intelligence Model

### Overview

```text
Observation  →  Event  →  Incident  →  Alert
(perception)   (meaning)  (correlation)  (communication)
```

These MUST remain explicitly distinct. The system does NOT use "event" as a generic word for everything.

### 4.1 Observation

| Property | Value |
|---|---|
| **Definition** | An asserted perception result from an analytics subsystem — possibly unvalidated |
| **Purpose** | Record what was seen in a frame by a specific model, with confidence and evidence |
| **Producer** | Analytics modules: Human, Vehicle/ANPR, Identity, (wrapped in `Observation` envelope by Event/Response for queries) |
| **Consumers** | Validation, Event Intelligence, Event Response, UI (via query API) |
| **Lifecycle** | Created → consumed by validation and correlation. Immutable once published |
| **Persistence** | Yes |
| **Identifier** | `observation_id` |
| **Parent/child** | Child of `Track`; may be enriched by `FaceObservation`/`IdentityMatch`; referenced by `Event` |
| **Examples** | "Human detected at bounding box [100,200,300,400] with model_confidence 0.87" |
| **Forbidden interpretations** | An observation is NOT an event. A detection is NOT an alert. An observation does NOT assert identity |

### 4.2 Event

| Property | Value |
|---|---|
| **Definition** | A meaningful occurrence or state transition — a validated, semantically significant assertion |
| **Purpose** | Represent that something meaningful happened (e.g., a person entered a restricted zone) |
| **Producer** | Event Intelligence (for correlated events); Intrusion (for `IntrusionEvent` — a specific Event subtype) |
| **Consumers** | Event Response, correlation (for multi-event incidents), UI, operators |
| **Lifecycle** | `observed` → `validated` \| `rejected` \| `superseded`. Terminal states: `rejected`, `superseded` |
| **Persistence** | Yes |
| **Identifier** | `event_id` |
| **Parent/child** | References observations via `subject_refs`; child contributes to `Incident` |
| **Examples** | "PersonEnteredRestrictedZone", "VehicleApproachedBorder", "UnreadablePlateDetected" |
| **Forbidden interpretations** | An event is NOT a raw model detection. An event is NOT an incident. A model confidence score is NOT event confidence. An event does NOT directly trigger notifications |

### 4.3 Incident

| Property | Value |
|---|---|
| **Definition** | A correlated, security-relevant collection of one or more related events with a managed lifecycle |
| **Purpose** | Group related events into an investigated, prioritized security assessment |
| **Producer** | Event Intelligence (using deterministic, versioned correlation rules) |
| **Consumers** | Event Response (alert generation), UI, operators |
| **Lifecycle** | `open` → `investigating` → `resolved` \| `dismissed`. `open` may also become `escalated`. Reopening requires an audit record |
| **Persistence** | Yes |
| **Identifier** | `incident_id` |
| **Parent/child** | References `event_ids` (list); may trigger `Alert`; records `rule_version` |
| **Examples** | "PotentialUnauthorizedEntry (person + zone crossing + night time)", "SuspiciousVehicleActivity (unknown plate + loitering + restricted area)" |
| **Forbidden interpretations** | An incident is NOT an alert. A single unvalidated observation cannot become an incident. An incident hypothesis is NOT a claim of verified identity solely from a candidate match. A suspicious outcome remains a hypothesis unless policy/rules mark it confirmed |

### 4.4 Alert

| Property | Value |
|---|---|
| **Definition** | A prioritized operational communication that requires operator attention |
| **Purpose** | Notify operators of events or incidents requiring human awareness or action |
| **Producer** | Event Response ONLY — no other module may create alerts |
| **Consumers** | Notification adapters, UI, operators |
| **Lifecycle** | `new` → `delivered` \| `delivery_failed` → `acknowledged` → `closed` |
| **Persistence** | Yes |
| **Identifier** | `alert_id` |
| **Parent/child** | References `event_or_incident_id`; triggers `Notification` |
| **Examples** | "HIGH severity alert: Potential unauthorized entry at Camera-7 Zone-A" |
| **Forbidden interpretations** | An alert is NOT an event. Acknowledgement changes operator state, NOT underlying event truth. An unvalidated detection does NOT directly become an alert. Validators and analytics modules MUST NOT create alerts. A detector or OCR engine MUST NOT trigger a notification |

---

## 5. Rejected / Consolidated Entities

The following concepts from the task prompt were evaluated and determined NOT to be canonical domain entities:

| Proposed concept | Decision | Reason | Status |
|---|---|---|---|
| **StreamSession** | Internal to Ingestion | Represents a transient connection instance. The existing `Stream` entity with status lifecycle + `FrameContext` adequately covers cross-service needs. Session tracking is internal to Ingestion | LOCKED (DR-008) |
| **EnvironmentContext** | Consolidated into QualityContext | Canonical-contracts.md §4 defines `QualityContext` with all environment fields (lighting, brightness, blur, noise, visibility, fog/haze, weather). No separate entity needed. See §7 | LOCKED (DR-002) |
| **TrackAssociation** | DEFERRED | Cross-camera track association is explicitly deferred by system-architecture.md: "cannot be inferred by renaming a track to an identity" | DEFERRED (DR-009) |
| **IdentityCandidate** | Represented by IdentityMatch | `IdentityMatch` with `identity_state=candidate` fully represents this concept. A separate entity would duplicate semantics | LOCKED (DR-006) |
| **VehicleClassification** | Field within VehicleObservation | `vehicle_class` is a controlled enum field on `VehicleObservation`, not a standalone entity | LOCKED (DR-010) |
| **BoundaryCrossing** | Contained within IntrusionEvent | `IntrusionEvent.transition` field (entered/exited/crossed/dwell_exceeded) with spatial_validation covers boundary crossing semantics | LOCKED (DR-011) |
| **ZoneVersion** | Versioning mechanism within Zone | Zone uses `zone_version` (monotonic integer per zone_id) for versioning. Prior versions are immutable. This is a versioning strategy, not a separate entity | LOCKED (DR-012) |
| **ANPRResult** | PlateObservation | Canonical-contracts.md defines `PlateObservation`. No `ANPRResult` entity exists | LOCKED (DR-003) |
| **AlertCandidate** | Alert | The canonical contract defines `Alert` with a lifecycle. There is no intermediate "candidate" state for alerts | LOCKED (DR-005) |
| **ValidationRequest** | Internal transport | Triggering validation is an internal mechanism (event subscription or service call). It is not a canonical domain entity that needs to be persisted or shared | LOCKED (DR-007) |
| **ServiceConfig** | Internal to each service | Service configuration is private to each module. Shared configuration semantics are handled by the orchestrator's configuration distribution | LOCKED (DR-013) |
| **StreamConfig** | Internal to Ingestion/Platform | Stream configuration (sampling, connection params) is private to Ingestion. The `Stream` entity and orchestrator configuration cover cross-service needs | LOCKED (DR-014) |
| **NotificationDelivery** | Internal to Notification | Delivery attempt details are tracked within the `Notification` entity (`attempt_count`, receipt/error). A separate entity would fragment the notification lifecycle | LOCKED (DR-015) |
| **ModuleCapability** | Nested structure within ModuleRegistration | Capabilities are a list/structure within `ModuleRegistration`, not a standalone entity | LOCKED (DR-016) |
| **ServiceStatus** | Consolidated into HealthStatus | `HealthStatus` covers all service status needs including liveness, readiness, model status, queue backlog, latency | LOCKED (DR-017) |

---

## 6. Observation Ownership

Every observation type has exactly ONE producing domain owner. No two modules independently own the same canonical observation concept.

| Observation type | Producing owner | Authority |
|---|---|---|
| `HumanObservation` | Human Analytics | [ownership.md](ownership.md) — "Human analytics owner" |
| `VehicleObservation` | Vehicle/ANPR Analytics | [ownership.md](ownership.md) — "Vehicle/ANPR owner" |
| `PlateObservation` | Vehicle/ANPR Analytics | [ownership.md](ownership.md) — "Vehicle/ANPR owner" |
| `FaceObservation` | Identity (Human Identification) | [ownership.md](ownership.md) — "Human identification owner" |
| `IdentityMatch` | Identity (Human Identification) | [ownership.md](ownership.md) — "Human identification owner" |
| `IntrusionEvent` | Intrusion | [ownership.md](ownership.md) — "Intrusion owner" |
| `ValidationResult` | Validation (corresponding validator type) | [ownership.md](ownership.md) — "Corresponding validator owner" |
| `Event` | Event Intelligence / Event Response | [ownership.md](ownership.md) — "Event intelligence owner" (creates), "Event/Response owner" (lifecycle) |
| `Incident` | Event Intelligence | [ownership.md](ownership.md) — "Event intelligence owner" |
| `Alert` | Event Response | [ownership.md](ownership.md) — "Event/Response owner" |
| `Notification` | Event Response | [ownership.md](ownership.md) — "Event/Response owner" |

**No conflicts found** with the existing ownership matrix.

---

## 7. Quality / Environment Decision

**Decision:** DR-002 — LOCKED

**Question:** Should `EnvironmentContext` be a separate canonical entity from `QualityContext`?

**Answer:** No. They are consolidated into `QualityContext`.

**Reasoning:**

1. [canonical-contracts.md](canonical-contracts.md) §4 explicitly defines `QualityContext` with fields covering both quality AND environment assessment: `quality_score`, `lighting_condition`, `enhancement_status`, brightness, contrast, blur, noise, visibility, `fog_haze`, `weather_classification`.

2. The canonical contract already supports all the required environment concepts:
   - Day/night → `lighting_condition` enum (`day`, `night`, `dawn_dusk`, `unknown`)
   - Brightness → `brightness` (optional)
   - Visibility → `visibility` (optional)
   - Blur → `blur` (optional)
   - Noise → `noise` (optional)
   - Low-light → derivable from `lighting_condition` + `brightness`
   - Fog/haze → `fog_haze` (optional indicator)
   - Resolution → implied by `FrameContext.frame_width/frame_height`; `resolution_adequate` may be added as optional
   - Orientation → `FrameContext.orientation_degrees`
   - Enhancement status → `enhancement_status` enum
   - Overall quality assessment → `quality_score`

3. Splitting into two entities would create a coordination problem: analytics modules would need to join two separate context objects for every frame, increasing coupling without adding semantic value.

4. The preprocessing service is the single owner of `QualityContext`. Having a single entity preserves clear ownership.

**Key requirement preserved:** Poor video quality MUST NOT automatically discard the observation. Quality context is advisory metadata. Each analytics consumer applies its own documented capability thresholds.
