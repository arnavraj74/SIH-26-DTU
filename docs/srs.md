# Software Requirements Specification (SRS)

## 1. Document Control

| Field | Value |
|---|---|
| Project | SIH26187 — AI-Based Intelligent Video Analytics Platform for Border Surveillance |
| Document | System Requirements Specification and System Contract Baseline |
| Version | 1.0.0 (proposed baseline) |
| Status | Draft for Architecture / Contract Authority approval |
| Authority | System Architecture Lead, until explicitly reassigned |
| Date | 2026-09-13 |

This document is the authoritative requirements baseline. The `/contracts` directory is the authoritative machine-readable/shared-contract location. If an implementation conflicts with a contract, the implementation is wrong until the Architecture / Contract Authority approves a change.

## 2. Purpose

Specify a modular, event-oriented platform that transforms existing CCTV/IP-camera video into validated, actionable surveillance intelligence. It enables six independently developed subsystems to integrate through stable canonical contracts, without sharing model internals or silently changing schemas.

## 3. Scope

In scope: camera/stream registration, ingestion, preprocessing and quality context, human and vehicle analytics, ANPR, face/identity enrichment, virtual zones and intrusion detection, validation, event correlation, event/incident/alert lifecycle, evidence references, operator-facing data APIs, notification dispatch, health, audit, and integration readiness.

Out of scope unless separately approved: autonomous enforcement decisions, weapon detection, drone analytics, biometric watch-list policy, command-and-control protocol selection, production-scale hardware sizing, and any claim of operational deployment certification.

## 4. Problem Definition

Passive CCTV requires continuous manual observation and provides little structured history. The system SHALL derive observations from camera video, retain their uncertainty and evidence, validate/correlate them, and expose prioritized incidents and alerts. It SHALL preserve surveillance when image quality is degraded; low quality changes confidence and routing, not the fact that a frame existed.

## 5. Stakeholders

| Stakeholder | Interest |
|---|---|
| Ministry of Home Affairs / SSB | Border-awareness capability and accountable outcomes |
| Operators | Timely, explainable alerts and evidence |
| System Architecture / Contract Authority | Shared-contract integrity |
| Module owners | Independently implementable boundaries |
| Security/privacy authority | Access, biometrics, retention, audit |
| Command-and-control integrator | Stable external integration surface |

## 6. System Context and Boundaries

```text
CCTV / RTSP / recorded-video adapter
          │  video/data plane
          ▼
Ingestion → preprocessing + FrameContext → analytics modules
                                             │ canonical observations
                                             ▼
                                  validation → correlation
                                             │ events/incidents
                                             ▼
                                  event-response → alerts/notifications/UI API
```

**Video/data plane** owns acquisition, decode, frame routing, optional enhancement and inference inputs. It does not publish raw video through every business service. **Intelligence/control plane** owns configuration, module lifecycle and routing decisions. **Event/response plane** owns normalized observations, validation results, correlation, persistence, incidents, alerts, notifications and audit. Large image/video bytes SHALL remain in controlled evidence storage; messages contain `EvidenceReference` values only.

## 7. Assumptions and Constraints

1. Existing cameras may be heterogeneous and intermittently connected.
2. The prototype may use recorded video or a simulated live/RTSP source on one local machine.
3. Camera count, accuracy, latency, hardware, broker, database, cloud use, retention period, identity/watch-list policy, and notification channel are **not official requirements**; they are deferred decisions.
4. Shared contracts use JSON over APIs/events, UTF-8, RFC 3339 UTC timestamps, and semantic versions. This is a design decision for interoperability.
5. Remote sites may have constrained connectivity; services SHALL buffer/retry within configured resource limits and report degraded state.

## 8. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | The platform SHALL register cameras, streams, capabilities and lifecycle status. |
| FR-02 | Ingestion SHALL create a `FrameContext` for every processed frame and detect interruption/corruption. |
| FR-03 | Preprocessing SHALL assess quality/environment, may enhance/normalize a frame, and SHALL propagate the original quality context and enhancement status. |
| FR-04 | Human analytics SHALL detect, track and publish canonical `HumanObservation` values. |
| FR-05 | Vehicle analytics SHALL detect, track, classify and publish `VehicleObservation`; it SHALL publish `PlateObservation` when a plate is detected/read. |
| FR-06 | Face analytics SHALL detect faces, assess face quality, generate candidates/matches and enrich a human observation/track; it SHALL never replace the human track. |
| FR-07 | Zone intelligence SHALL manage versioned persistent zones/fences and publish spatially validated `IntrusionEvent` values for entry, exit, crossing and configured dwell conditions. |
| FR-08 | Validators SHALL publish `ValidationResult` based on temporal, spatial, evidence, confidence and cross-module consistency. Validators SHALL NOT notify operators directly. |
| FR-09 | Correlation SHALL consume canonical observations/events/context and create/update `Incident` records using temporal, spatial, identity and cross-module rules. |
| FR-10 | Event/response SHALL deduplicate, prioritize, persist and lifecycle-manage events, incidents, alerts, notifications and acknowledgements. |
| FR-11 | Every significant observation/event SHALL support evidence references and model/configuration traceability. |
| FR-12 | Operations UI APIs SHALL expose only canonical camera, zone, observation, event, incident, alert and notification representations. |
| FR-13 | Every service SHALL expose canonical health and error representations. |
| FR-14 | All shared messages and APIs SHALL be versioned and contract-tested before integration. |

## 9. Non-Functional Requirements

| Area | Requirement / proposed engineering target |
|---|---|
| Performance | The system SHALL expose measured end-to-end and per-stage latency. **Proposed target:** configure a latency budget per deployment; no fixed official millisecond target exists. |
| Throughput | Frame sampling SHALL be configurable per stream. Concurrent-camera capacity is deployment-specific and must be load-tested. |
| Reliability | A failed module/camera SHALL isolate its failure, emit health/error state, and not terminate unrelated streams. |
| Scalability | Cameras and horizontally replicated analytics instances SHALL be addable without changing domain contracts. |
| Maintainability | Services SHALL be independently testable against mocks; interfaces SHALL be versioned and documented. |
| Observability | Logs, metrics, traces/requests, event IDs, model versions and queue/backlog indicators SHALL be available. |
| Security | APIs SHALL authenticate callers, authorize by role, protect secrets, encrypt in transit in deployed environments, and audit sensitive actions. |
| Privacy | Face/identity data SHALL be access-controlled, minimized, auditable, and retained only under an approved policy. |
| Deployment | The prototype SHALL run locally/on-premises. The target design SHALL not require cloud-only dependencies. |

## 10. System Architecture and Component Responsibilities

See [system architecture](system-architecture.md). No component may consume another component's private persistence model or model-library output.

| Component | Owns | Does not own |
|---|---|---|
| Ingestion | stream sessions, decode/frame routing | analytics, event state |
| Preprocessing | quality/environment context, optional enhancement | rejection of all poor frames |
| Human | human detections/tracks/observations | identity registry, alerts |
| Vehicle/ANPR | vehicle/plate observations | incidents, alerts |
| Identity | face observations and candidate/match enrichment | human track lifecycle |
| Intrusion | zone evaluation and intrusion events | zone hard-coding, notifications |
| Validation | validation results | alert dispatch |
| Event intelligence | deterministic correlation into incidents | raw-model parsing |
| Event response | event/incident/alert/notification state and audit | vision inference |
| Frontend | operator presentation | canonical-contract redefinition |

## 11. Data Flow

1. Ingestion emits `FrameContext`; preprocessing attaches `QualityContext` and evidence.
2. Analytics consume frame/context and emit canonical observations with `source`, `model`, time and spatial metadata.
3. Corresponding validators emit `ValidationResult` keyed to the observed entity.
4. Event/response normalizes observations into event candidates; zone intelligence publishes its event directly in canonical form.
5. Correlation creates/updates an incident; response creates prioritized alerts and notification attempts.
6. UI queries the canonical API and fetches evidence only through authorized evidence access.

At each hand-off, invalid payloads are rejected/quarantined with canonical `Error`; the producer remains responsible for correction. Consumers may not reinterpret fields to compensate.

## 12. Canonical Domain and API Model

The normative field definitions are in [canonical contracts](canonical-contracts.md), and endpoints/transport rules are in [API governance](api-governance.md). There is exactly one canonical representation per shared entity. A general `Observation` envelope carries one typed human/vehicle/plate/face payload; it is not a duplicate of those payloads.

## 13. Event, Validation and Suspicious-Activity Model

Definitions are strict:

* **Observation:** an asserted perception result, possibly unvalidated.
* **Event:** a meaningful occurrence/state transition (e.g., a confirmed boundary crossing).
* **Incident:** a correlated, security-relevant collection of events with a lifecycle.
* **Alert:** a prioritized operator-attention request associated with an event or incident.

Validation uses evidence quality, temporal/track continuity, spatial/context consistency and cross-module agreement. A second identical model alone is insufficient. Correlation consumes only canonical contracts and must record rule/configuration version, supporting IDs, evidence and confidence rationale. A suspicious outcome remains an incident hypothesis unless policy/rules mark it confirmed; it is never a claim of verified identity solely from a candidate match.

## 14. Event / Incident / Alert Lifecycle

`Event`: `observed → validated|rejected|superseded`; terminal states are `rejected` and `superseded`.

`Incident`: `open → investigating → resolved|dismissed`; `open` may also become `escalated`; reopening requires an audit record.

`Alert`: `new → delivered|delivery_failed → acknowledged → closed`; acknowledgement changes operator state, not underlying event truth. Notification attempts are `pending → sent|failed|suppressed` and may be retried only when retryable.

All state transitions SHALL include actor/service, timestamp, reason and audit record.

## 15. Database Requirements

The canonical backend/domain store owns camera, stream, zone, observation, event, incident, alert, notification and audit entities. Analytics may retain private transient/model data, but may not create a competing shared entity. Shared writes occur through owner-controlled services/repositories. Database changes require a change request, impact analysis, migration, compatibility assessment, review, versioned deployment and rollback plan; direct shared-schema mutation is forbidden.

## 16. Security and Privacy Requirements

* Enforce least-privilege roles for administration, operator review, evidence access and identity access.
* Record authentication principal, authorization outcome and sensitive data accesses in `AuditRecord`.
* Store credentials outside source and contracts; redact them from errors/logs.
* Restrict face crops, embeddings and identity candidates to authorized services/users. Do not expose embeddings to the frontend.
* Define retention, deletion, legal basis, watch-list source and human-review policy before any operational identity deployment; these remain open questions for the prototype.

## 17. Observability Requirements

Every request/message SHALL carry or be assigned `request_id`/correlation ID. Every producer records schema/model/config version. Health reports liveness, readiness, model loaded/version, processing latency, backlog, last successful inference and stream status where applicable. Health is status telemetry, not an alert substitute.

## 18. Failure and Recovery Requirements

| Failure | Required behavior |
|---|---|
| Camera disconnect/stream interruption | Mark stream degraded, emit health/event, retry with bounded backoff; retain unrelated processing. |
| Corrupt frame | Emit error/metric; skip inference only for that frame, preserve stream lifecycle. |
| Low quality | Publish quality context; allow configured analytics/validation routing; lower reliability rather than silently discard. |
| Model unavailable/timeout | Isolate module, report unavailable, apply bounded retry/circuit policy, emit no fabricated result. |
| Module/API unavailable | Queue/retry only idempotent messages; preserve idempotency keys and report health. |
| Duplicate/stale/out-of-order event | Deduplicate by event/idempotency key; evaluate event time with configured skew; record supersession rather than overwrite history. |
| Database failure | Fail the affected persistence action explicitly; do not claim durable acknowledgement; use approved durable buffer only if provided. |
| Notification failure | Record failed attempt and retry per policy; alert remains visible to operators. |
| OCR/identity failure | Emit no asserted plate/verified identity; publish failure/low-quality context where useful. |
| Tracker reset | Terminate/mark affected tracks with reason; do not reuse IDs. |
| Validation failure | Preserve original observation; mark validation unavailable/failed and apply configured correlation policy. |

## 19. Prototype and Target System

| Prototype | Target-system direction |
|---|---|
| Recorded/simulated live video; limited cameras; local models and simulated notifications permitted | Multiple IP cameras, remote deployment, scalable processing, persistent history, operational monitoring and C2 integration readiness |
| Single-machine/containerized deployment permitted | Deployment topology selected from measured need, not architectural fashion |

The prototype SHALL clearly label simulated capability. Kubernetes, blockchain, LLM agents, cloud-only dependencies, many microservices and a broker are not requirements; introduce them only after a concrete need and Authority decision.

## 20. Contract Governance and Change Management

See [API governance](api-governance.md) and [AI coding-agent rules](ai-coding-agent-rules.md). **No module may unilaterally change a shared schema, API, event taxonomy, identifier, coordinate/timestamp semantics, or ownership boundary.** A single field can be breaking: `confidence: float` to object, `track_id` to `person_id`, and `[x1,y1,x2,y2]` to `[x,y,w,h]` each require formal change control.

## 21. Module Ownership

The full one-owner matrix is in [ownership](ownership.md). One person—the Architecture / Contract Authority—owns the truth of shared contracts. Module owners control private implementation details only.

## 22. Requirement Traceability and Test Strategy

See [traceability matrix](traceability.md) and [integration test strategy](integration-test-strategy.md). Development order SHALL be: **contract → schema → mock → contract test → module implementation → integration test**. A module is not integration-ready until contract tests pass.

## 23. Acceptance Criteria

**Module:** uses approved schemas, validates required fields/types/enums/IDs/times/coordinates/confidence/nullability, passes unit and contract tests, and emits valid canonical outputs.

**Integration:** independent modules work against mocks and preserve IDs/time/context; failure of one service is observable and isolated; invalid/duplicate/out-of-order messages follow the specified behavior.

**System:** a demonstrable path exists: `video → ingestion → preprocessing → analytics → validation → correlation → event → alert → logging → operator visibility`. It must show evidence references, model/version traceability, an acknowledged alert, and graceful handling of one injected failure.

## 24. Open Questions / Explicitly Deferred Decisions

1. Approved camera/RTSP variants and site networking assumptions.
2. Latency, throughput, accuracy and false-positive acceptance targets.
3. Identity/watch-list source, matching threshold, human-review and legal/privacy policy.
4. Zone coordinate authoring UX and calibration/geospatial requirements.
5. Broker, database, object/evidence store, authentication provider, notification channel and C2 protocol.
6. Retention, deletion, encryption key management and offline buffering limits.
7. Incident taxonomy/rules and operator escalation policy.

## 25. Glossary

**Canonical contract**: versioned shared definition that controls inter-module meaning. **Evidence**: immutable/retrievable media or metadata supporting an assertion. **Track**: time-bounded association of repeated detections in one stream. **Identity candidate**: non-verified possible association. **Verified identity**: association marked verified by approved policy/review. **Zone**: versioned spatial rule bound to a camera coordinate space. **Idempotency key**: stable key allowing duplicate delivery without duplicate effect.

## 26. Self-Audit

FR-01–14 map to a component, contract and test in the traceability matrix. All hand-offs use defined canonical contracts; APIs have one owner; mocks and contract tests are mandatory; failure isolation is specified; models are replaceable behind observations; the UI consumes no model internals; correlation consumes canonical forms; changes are governed; prototype/target limits are explicit.

## 27. Detailed Architecture Design and Delivery Instructions

This section is normative. It converts the logical architecture into implementation boundaries and working rules without selecting unnecessary libraries or deployment products. A contributor SHALL follow these directives unless the Architecture / Contract Authority (ACA) approves an exception.

### 27.1 Design objectives

1. **Model replaceability:** a detector, tracker, OCR engine or face matcher may be replaced without changing downstream domain contracts, frontend payloads, incident rules or persisted shared entities.
2. **Failure isolation:** camera, model, analytics, validation, notification and storage failures are contained at the responsible boundary and surfaced through canonical health/error state.
3. **Explainability:** every event, incident and alert is traceable through supporting observation IDs, rule/configuration version, timestamps, producer and evidence references.
4. **Parallel development:** each module can be implemented and tested using contract fixtures/mocks without waiting for another module’s code.
5. **Minimum infrastructure:** logical isolation and stable contracts are mandatory; process count, broker, database and orchestration technology are deployment decisions.

### 27.2 Required logical components

| Logical component | Required inputs | Required outputs | Mandatory boundary |
|---|---|---|---|
| Stream ingestion | registered Camera/Stream configuration | FrameContext, stream HealthStatus | Owns connection/decode lifecycle only; does not infer security meaning. |
| Preprocessing | frame handle and FrameContext | QualityContext, optional enhanced evidence reference | Must retain original context and report enhancement status; cannot globally discard poor visibility. |
| Human analytics | frame/context | Track, HumanObservation | Converts model results at its adapter; does not create identities, incidents or alerts. |
| Vehicle/ANPR analytics | frame/context | Track, VehicleObservation, PlateObservation | OCR failure produces an unreadable/withheld plate assertion, never invented text. |
| Face/identity analytics | frame/context and linked human observation | FaceObservation, IdentityMatch | Links to human track/observation; embeddings remain private; candidate is not verified. |
| Zone/intrusion | Track/observation position and versioned Zone | IntrusionEvent | Reads persistent zone versions; cannot hard-code geometry in model code. |
| Validation | canonical observation/event/context | ValidationResult | Applies deterministic evidence/consistency checks; cannot send notifications. |
| Event intelligence | canonical observations, validations and intrusion events | Incident updates and correlation rationale | Cannot parse proprietary model outputs or invent missing evidence. |
| Event/response | canonical events/incidents | Event state, Alert, Notification, AuditRecord | Owns deduplication, priorities, acknowledgement and notification dispatch. |
| Operations UI | query APIs and authorized evidence access | operator action requests | Must not call model libraries or private databases. |

A physical prototype may co-locate logical components in one process only when it preserves the interfaces, ownership, tests and failure semantics listed above.

### 27.3 Canonical processing sequence

For every sampled frame, the system SHALL execute or explicitly record the following state progression:

1. Ingestion assigns `frame_id`, source references and source-event time; it reports source interruption separately from inference failure.
2. Preprocessing assesses image quality and environment context. Optional enhancement creates a derivative evidence reference while retaining the original evidence relationship.
3. Each enabled analytics module makes an independent capability decision using its documented quality requirements. It publishes a valid canonical observation, a documented unavailable outcome/health state, or no observation when no target is detected; these cases must not be conflated.
4. The producer includes model provenance, model confidence, evidence, source references and all required timestamps.
5. The corresponding validator assesses confidence, temporal continuity, spatial/context consistency and available cross-module evidence. It returns one canonical `ValidationResult`.
6. Event/response normalizes meaningful transitions and applies idempotency/deduplication before durable event state is claimed.
7. Event intelligence evaluates versioned deterministic rules over canonical messages only and creates/updates an incident with support references and rationale.
8. Event/response creates an alert only according to approved severity/priority policy, persists notification attempts, and records operator acknowledgement as an audit action.

No stage may replace, mutate or erase an earlier assertion to hide uncertainty. Later correction is represented by a new result, a lifecycle transition or a supersession reference.

### 27.4 Explicit boundary contracts

* **Frame hand-off:** `FrameContext` identifies a frame and `EvidenceReference` identifies durable/retrievable evidence. Raw frame bytes may be passed only inside the video/data plane using a private adapter; they must not be placed in event/API payloads.
* **Analytics hand-off:** only canonical `HumanObservation`, `VehicleObservation`, `PlateObservation`, `FaceObservation`, `Track` and their approved envelope are shared. Model tensors, detection-library classes, OCR result objects, embeddings and arbitrary dictionaries are private.
* **Identity hand-off:** `FaceObservation` must reference a `human_observation_id` and `track_id`. `IdentityMatch.identity_state=candidate` has no verified-person meaning. A verified state requires the contract’s explicit verification fields and an audit trail.
* **Spatial hand-off:** every box declares a coordinate space. Zone evaluation uses the zone’s immutable `zone_version` and declared coordinate space. Pixel geometry and normalized geometry are never compared without an approved transformation.
* **Correlation hand-off:** correlation consumes canonical IDs, timestamps, evidence/context and validation outputs. It cannot query a detector’s internal cache or private database to make a shared decision.
* **UI hand-off:** query responses are canonical domain contracts. The UI gets a bounded, authorized evidence locator; it does not receive secret source URLs, embeddings, model implementation metadata beyond approved provenance, or database records.

### 27.5 State and idempotency rules

1. A producer SHALL retain the same entity ID and idempotency key for a retry of the same assertion. Retries may create a new transport message ID only when the envelope specification permits it; the entity/idempotency identity remains stable.
2. Event/response SHALL treat duplicate delivery as a no-op or recorded duplicate, not a second incident/alert.
3. An observation/event older than the configured ordering window is retained or quarantined according to policy, never silently reinterpreted as current. The outcome must be observable.
4. A tracker reset ends or marks affected tracks and creates new track IDs; it never reassociates an old track ID with a new subject merely to preserve UI continuity.
5. Zone updates create a new version. Prior intrusion events retain the version against which they were evaluated.
6. Alert acknowledgement records actor, time, reason and target. It does not by itself resolve/dismiss the event or incident.

### 27.6 Configuration, rules and evidence

All operational configuration that changes shared behavior SHALL be versioned and auditable: stream sampling, model configuration, quality thresholds, zone definitions, validation policy, correlation rules, priority mapping and notification routing. An incident records the `rule_version`; an observation records applicable model/configuration provenance. Configuration may be revised, but prior output must remain explainable against the version that produced it.

Evidence storage location, checksum, access scope and capture time are represented by `EvidenceReference`. Deleting/retaining evidence follows approved policy and is itself auditable where legally/operationally required. Evidence URIs are opaque capabilities or controlled locators, not public filesystem paths or camera credentials.

## 28. Strict Constraints for Human Contributors

The following are release-blocking rules for human developers, reviewers and maintainers.

1. Read the SRS, relevant contract and ownership matrix before starting work. If they conflict with a task request, escalate to the ACA.
2. Work only inside the assigned module boundary unless a change request expressly authorizes cross-boundary work.
3. Do not copy a provider’s schema, enum or API into your module. Import/use the approved source contract or fixture so drift can be detected.
4. Do not create a second shared table, DTO, event or identifier for an existing canonical entity. Private caches are permitted only when they cannot become a shared source of truth.
5. Do not bypass provider APIs by reading/writing another module’s private store, source directory or runtime memory.
6. Do not log credentials, raw stream URLs, face embeddings, sensitive identity values or unredacted evidence references. Use structured, correlation-aware logs.
7. Do not make a model score appear as validation, identity, event or incident confidence. Preserve the named score semantics.
8. Do not convert a candidate identity into a verified identity in UI text, database state or notification content.
9. Do not delete or overwrite audit/event history to simplify a demonstration. Use documented lifecycle transitions or supersession.
10. Include tests and fixtures for every shared input/output. A manual screenshot is not contract-test evidence.
11. Stop rather than guess when a contract, privacy decision, severity rule, retention rule or source authority is absent.

Before requesting review, a human contributor SHALL report: affected requirement IDs; owned boundary; contract versions consumed/emitted; test commands/results; failure behavior considered; migrations/configuration changes; and any unresolved contract issue.

## 29. Strict Constraints for AI Coding Agents

Every AI agent operating in this repository SHALL treat the following instructions as higher priority than convenience, inferred architecture or generated boilerplate.

1. Inspect `docs/srs.md`, `docs/canonical-contracts.md`, `docs/api-governance.md`, `docs/ownership.md`, and the relevant module contract before proposing or changing implementation.
2. Implement only the assigned module’s approved public interface. Private helper types are allowed only within that module.
3. Never create, rename, remove or repurpose a shared field, endpoint, event name, entity, enum, identifier, coordinate convention, timestamp policy or confidence meaning without explicit ACA-approved change control.
4. Never silently modify `/contracts`, shared migrations, another module’s API, or another module’s private persistence to make generated code compile or tests pass.
5. Never substitute arbitrary Python dictionaries, ORM objects, raw YOLO/OCR results, embeddings or model-library data structures for a canonical contract.
6. Never introduce a generic `confidence` field where a specific model/validation/identity/event/incident confidence is required.
7. Never fabricate observations, plate text, identity states, health data, evidence or successful notification delivery in production paths. Test fixtures must be clearly isolated.
8. Never disable validation, authorization, audit, error handling, version checks or contract tests to demonstrate a flow.
9. Never treat low image quality as an excuse to silently remove frame context; report quality and the actual capability result.
10. Never make external, irreversible operational decisions or claim production readiness from a prototype demonstration.
11. When uncertain, search the canonical documents and existing approved fixtures before adding anything new.
12. If the task needs an unapproved interface, stop and return the exact contract-violation report below. Do not implement a workaround that changes another boundary.

```text
CONTRACT VIOLATION
Expected: <canonical contract/version and applicable rule>
Received: <payload, API, implementation need, or ambiguous requirement>
Required change: <specific proposed change, affected owners/consumers, compatibility risk>
```

An AI agent’s completion report SHALL list files changed, requirement IDs, contract version(s), tests run, compatibility conclusion, assumptions, and unresolved risks. It may not declare a contract change approved merely because it wrote code.

## 30. Architecture / Contract Authority Operating Procedure

The ACA is the single arbiter of shared truth. It reviews shared changes for semantic consistency, producer/consumer impact, versioning, privacy/security implications, fixture updates, migration and rollback feasibility. Module owners own implementation decisions inside their boundary; they do not own shared meaning.

A change request is evaluated in this order:

1. Identify the affected canonical entity/API/event and current version.
2. Classify as documentation-only, compatible additive or breaking.
3. Identify all owners and consumers from the ownership matrix.
4. Provide before/after schema/examples and explicitly identify time, space, ID, confidence, privacy and lifecycle effects.
5. Specify migration, compatibility window, rollback and data handling.
6. Add/update provider, consumer, compatibility and integration tests.
7. Obtain ACA approval before merging shared artifacts or deploying the change.

Breaking changes require a new major contract/API version and a coexistence/migration plan. No urgent demo need is an exception to this rule.

## 31. Definition of Done and Review Gates

A feature is complete only when all applicable gates pass:

| Gate | Required proof |
|---|---|
| Requirements | Requirement ID and acceptance criterion are identified. |
| Contract | Shared input/output uses an approved version; no local reinterpretation exists. |
| Implementation | Work remains in the owned boundary and has no private cross-module coupling. |
| Tests | Unit, contract and applicable integration/resilience tests pass using approved fixtures. |
| Observability | Health/error, request/event IDs, model/config version and failure behavior are represented. |
| Security/privacy | Sensitive data/access implications are assessed; no secrets/embeddings/media leak into source or logs. |
| Documentation | Examples, configuration notes and traceability are updated. |
| Review | Provider owner and ACA review is completed for any shared change. |

A demonstration is accepted at system level only when it shows the full canonical chain—video, context, analytics, validation, correlation, event, incident/alert, evidence/logging and operator visibility—and includes at least one intentional degraded/failure scenario.

## 32. Prohibited Shortcuts

The following approaches are explicitly prohibited unless the SRS is formally amended:

* A monolithic application where UI, models, event lifecycle and persistence share unbounded internal objects.
* Routing every raw video frame through REST/business services solely to connect modules.
* Treating a database table, Python class or message broker payload as a shared contract without an approved canonical definition.
* Letting each model define its own person/vehicle/event ID semantics.
* Hard-coding virtual-fence coordinates in analytics source code.
* Triggering a notification directly from a detector, OCR engine or validator.
* Exposing raw source stream locations, model output structures or identity embeddings to the frontend.
* Claiming a candidate face match, low-confidence OCR result or unvalidated detection as verified intelligence.
* Updating historical events when a zone/rule/model changes rather than retaining versioned provenance.
* Adding infrastructure, microservices or AI agents merely to appear sophisticated without a stated requirement and ownership/operational plan.
