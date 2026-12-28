# Open Questions Register

> Status: Phase 0 — Canonical Contract Decision Package
> Date: 2026-09-14

## Classification

| Classification | Definition |
|---|---|
| **Official requirement** | Stated in the SRS as a SHALL/MUST requirement |
| **Engineering decision** | A design choice made by the architecture team, documented in the decision register |
| **Engineering target** | A proposed target value, not an official requirement |
| **Assumption** | A believed-true condition that has not been formally validated |
| **Deferred decision** | A decision explicitly postponed in the SRS or governance documents |
| **Open question** | A question that requires external input or further analysis |

---

## Open Questions from SRS §24

These are explicitly listed as deferred in the SRS and MUST NOT be invented merely to make the architecture look complete.

| # | Question | Classification | Source | Impact if unresolved | Current position |
|---|---|---|---|---|---|
| OQ-01 | Approved camera/RTSP variants and site networking assumptions | Deferred decision | SRS §24.1 | Cannot finalize Ingestion adapter implementation | Prototype supports recorded/simulated video. Production camera support deferred |
| OQ-02 | Latency, throughput, accuracy, and false-positive acceptance targets | Deferred decision | SRS §24.2 | Cannot set performance SLOs or configure analytics thresholds | System exposes measured latency; no fixed ms target. Configurable budget per deployment |
| OQ-03 | Identity/watch-list source, matching threshold, human-review, and legal/privacy policy | Deferred decision | SRS §24.3 | Cannot implement verified identity flow or watch-list matching | Identity service defines `IdentityMatch` states. Verification policy/threshold are deferred |
| OQ-04 | Zone coordinate authoring UX and calibration/geospatial requirements | Deferred decision | SRS §24.4 | Cannot build zone authoring UI or camera calibration | Zone contract supports polygon/line geometry. Calibration and pixel↔geographic conversion deferred |
| OQ-05 | Broker, database, object/evidence store, authentication provider, notification channel, and C2 protocol | Deferred decision | SRS §24.5 | Cannot finalize infrastructure stack | Abstract interfaces defined. Prototype uses in-memory/SQLite. Production choices deferred |
| OQ-06 | Retention, deletion, encryption key management, and offline buffering limits | Deferred decision | SRS §24.6 | Cannot implement retention policies or data lifecycle automation | Evidence lifecycle defined conceptually. Retention policy deferred |
| OQ-07 | Incident taxonomy/rules and operator escalation policy | Deferred decision | SRS §24.7 | Cannot finalize correlation rules or escalation workflows | Incident structure and state machine defined. Rule content deferred |

## Technology Open Questions

| # | Question | Classification | Related DR | Impact if unresolved | Current position |
|---|---|---|---|---|---|
| OQ-08 | Production database engine selection (PostgreSQL, etc.) | Deferred decision | DR-023 | Cannot optimize database schema or choose specific features | Prototype: SQLite. Domain model is technology-agnostic via SQLAlchemy |
| OQ-09 | Event broker selection (Redis Streams, RabbitMQ, Kafka, NATS, or in-process) | Deferred decision | DR-024 | Cannot implement durable event transport | Abstract EventPublisher/EventSubscriber interfaces. In-memory for prototype |
| OQ-10 | Evidence/object storage backend selection (filesystem, S3, MinIO, etc.) | Deferred decision | DR-025 | Cannot implement evidence persistence | Abstract EvidenceStoreInterface. EvidenceReference URIs are opaque |
| OQ-11 | Authentication and authorization implementation | Deferred decision | DR-026 | Cannot implement auth middleware or role-based access | API contracts define authorization semantics. Provider deferred |
| OQ-12 | Notification channel technology (email, SMS, webhook, push, etc.) | Deferred decision | DR-025 | Cannot implement notification delivery | Notification entity tracks delivery state. Channel technology deferred |
| OQ-13 | C2 (command-and-control) integration protocol | Deferred decision | SRS §24.5 | Cannot build C2 integration surface | Deferred. External integration surface defined conceptually |

## Design Open Questions

| # | Question | Classification | Related DR | Impact if unresolved | Current position |
|---|---|---|---|---|---|
| OQ-14 | Cross-camera track association mechanism | Deferred decision | DR-009 | Cannot implement multi-camera tracking | Explicitly deferred per system-architecture.md. Cannot be inferred by renaming tracks |
| OQ-15 | Timestamp precision (millisecond vs microsecond) | Engineering target | DR-038 | Minimal — millisecond is sufficient for video frame timing | Provisionally locked at millisecond. May adopt microsecond if ordering resolution requires it |
| OQ-16 | UUIDv7 Python library selection | Engineering decision | DR-001 | Minor — need to choose between `uuid6`, `uuid_utils`, or other packages | Provisionally locked on UUIDv7 format. Library selection deferred to implementation phase |
| OQ-17 | ModuleRegistration ACA approval | Open question | DR-036 | Cannot finalize orchestrator contract without formal approval | Provisionally locked as new canonical entity. Pending formal ACA inclusion in canonical-contracts.md |
| OQ-18 | Module capability vocabulary and discovery mechanism | Open question | DR-036 | Cannot finalize module registration schema detail | ModuleRegistration defined with capabilities list. Exact vocabulary and push/pull discovery TBD |
| OQ-19 | Validation service architecture (single vs per-type services) | Engineering decision | DR-021 | Minor — affects service deployment topology but not contracts | Provisionally locked as single service with per-type sub-modules |
| OQ-20 | CI/CD pipeline technology | Deferred decision | DR-047 | Cannot implement automated contract drift detection | Contract drift detection defined conceptually. CI tooling deferred |
| OQ-21 | Event type taxonomy (complete list of event types) | Open question | — | Cannot finalize Event.event_type enum | Event types are authority-governed and will be added incrementally. Initial types TBD |
| OQ-22 | Human observation attribute schema (pose, clothing, etc.) | Open question | — | Deferred to human analytics module owner | Optional attributes defined in HumanObservation. Specific attribute schema TBD |
| OQ-23 | Camera capability schema detail | Open question | — | Cannot finalize Camera.capabilities field structure | Camera entity defined with optional capabilities. Internal structure TBD |

## Assumptions

| # | Assumption | Classification | Validated? | Risk if wrong |
|---|---|---|---|---|
| A-01 | Prototype runs on a single machine with co-located services | Assumption | Yes (SRS §19) | Low — architecture supports distributed deployment later |
| A-02 | Recorded/simulated video is acceptable for prototype | Assumption | Yes (SRS §19) | Low — explicit in SRS |
| A-03 | Python is the primary implementation language | Assumption | Not formally validated | Medium — language choice affects library selection, performance |
| A-04 | All team members can access and activate the `SIH` conda environment | Assumption | Not validated | Medium — environment setup is prerequisite for all development |
| A-05 | Six-member team can be mapped to service ownership without conflicts | Assumption | Not validated | Low — ownership matrix allows combined roles |

---

## Rules for This Register

1. Items may only be promoted from DEFERRED/OPEN to a decision status with explicit ACA approval and a documented change request
2. Items must NOT be silently converted into implementation assumptions merely because it is convenient to implement
3. New open questions discovered during implementation must be added to this register
4. Resolved questions must record the decision ID, date, and rationale
