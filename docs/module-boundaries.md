# Module Boundaries Specification

> Authority: [ownership.md](ownership.md), [system-architecture.md](system-architecture.md), [SRS](srs.md) §10, §27.2
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-018, DR-019, DR-020, DR-021

## 1. Service List

Nine logical services are defined. Status: LOCKED (DR-019).

Developer ownership and software-service boundaries are **different concepts**. A teammate may own multiple services; this does not merge service boundaries.

| # | Service | Logical domain |
|---|---|---|
| 1 | `orchestrator` | Platform — control, routing, lifecycle |
| 2 | `preprocessing` | Environment/Vision — quality, enhancement |
| 3 | `human` | Human Analytics — detection, tracking |
| 4 | `vehicle` | Vehicle/ANPR Analytics — detection, classification, tracking, plate reading |
| 5 | `identity` | Human Identification — face analytics, identity enrichment |
| 6 | `intrusion` | Zone/Intrusion Intelligence — zone management, boundary evaluation |
| 7 | `validation` | Validation — temporal, spatial, evidence, confidence assessment |
| 8 | `event-intelligence` | Event Intelligence — correlation, incident creation |
| 9 | `event-response` | Event/Response — lifecycle, alerts, notifications, audit, query APIs |

## 2. Service Boundary Matrix

| Service | Responsibility | Canonical inputs | Canonical outputs | Owns | Must NOT own |
|---|---|---|---|---|---|
| **orchestrator** | Module registration, capability discovery, routing/control, lifecycle management, configuration distribution, health monitoring, task dispatch, failure handling | `ModuleRegistration`, `HealthStatus` from all services, configuration | Routing decisions, configuration distribution, aggregated health | Orchestration/control routing, `ModuleRegistration` | Model inference, analytics, database domain entities, perception algorithms |
| **preprocessing** | Frame quality/environment assessment, optional enhancement, evidence creation for enhanced frames | `FrameContext`, frame handle (video-plane internal) | `QualityContext`, enhanced `EvidenceReference` | `QualityContext` | Frame rejection decisions (quality is advisory), analytics algorithms, alerts |
| **human** | Human detection, tracking, canonical observation publishing | `FrameContext`, `QualityContext` | `Track` (entity_kind=`human`), `HumanObservation` | `Track`/`HumanObservation` for human entities | Identity registry, face matching, incidents, alerts, vehicle observations |
| **vehicle** | Vehicle detection, classification, tracking, plate detection/OCR, canonical observation publishing | `FrameContext`, `QualityContext` | `Track` (entity_kind=`vehicle`), `VehicleObservation`, `PlateObservation` | `VehicleObservation`, `PlateObservation` | Human observations, identity, incidents, alerts, fabricated plate text |
| **identity** | Face detection, face quality assessment, candidate matching, identity enrichment of human tracks | `FrameContext`, `QualityContext`, linked `HumanObservation`/`Track` | `FaceObservation`, `IdentityMatch` | `FaceObservation`, `IdentityMatch` | Human track lifecycle, verified identity assertion without approved verification method, embedding exposure |
| **intrusion** | Versioned zone management (CRUD), zone evaluation, boundary crossing / dwell detection | `Track`, observation positions, `Zone` definitions | `IntrusionEvent`, `Zone` (CRUD) | `Zone`, `IntrusionEvent` | Hard-coded geometry, notifications, identity, analytics |
| **validation** | Temporal, spatial, evidence, confidence, and cross-module consistency validation | Canonical observations, events, context | `ValidationResult` | `ValidationResult` | Alert dispatch, operator notification (SRS FR-08, ai-coding-agent-rules Rule 11) |
| **event-intelligence** | Deterministic rule-based correlation of validated observations and events into incidents | Canonical observations, `ValidationResult`, `IntrusionEvent`, context | `Event` (state transitions), `Incident` | Correlation rules, `Incident` | Raw model parsing, analytics, direct notification, private database queries on other modules |
| **event-response** | Event/incident/alert lifecycle management, deduplication, prioritisation, notification dispatch, audit trail, canonical query APIs | `Event`, `Incident` | `Alert`, `Notification`, `AuditRecord`, canonical query API responses | Event lifecycle state, `Alert`, `Notification`, `AuditRecord`, canonical query/list APIs | Model inference, raw video transport |

## 3. Orchestrator Boundary (Detail)

Status: LOCKED (DR-018) — Orchestrator exists under Platform ownership per [ownership.md](ownership.md).

### Orchestrator IS responsible for:

| Responsibility | Description |
|---|---|
| Module registration | Accepting and managing `ModuleRegistration` declarations |
| Capability discovery | Maintaining a registry of what each module can consume and produce |
| Stream/module association | Routing frames from streams to appropriate analytics modules |
| Task dispatch | Coordinating which modules process which streams/frames |
| Lifecycle management | Starting, stopping, health-checking modules |
| Configuration distribution | Distributing approved configuration to modules |
| Health monitoring | Aggregating and surfacing module health status |
| Failure handling | Isolating failed modules, routing around failures |

### Orchestrator is NOT responsible for:

| Non-responsibility | Reason |
|---|---|
| Human/vehicle/face detection | Analytics module responsibility |
| OCR / ANPR | Vehicle module responsibility |
| Intrusion / zone evaluation | Intrusion module responsibility |
| Suspicious-activity model logic | Event Intelligence responsibility |
| Database ownership for domain entities | Respective module responsibility |
| Raw video proxying | It must NOT become a giant raw-video proxy (SRS §32) |
| Observation/event persistence | Event/Response responsibility |
| Alert creation or notification | Event/Response responsibility |

## 4. Identity Service Separation

Status: LOCKED (DR-020) — Identity is a separate service from Human Analytics.

**Rationale:** The [ownership matrix](ownership.md) defines separate owners: "Human analytics owner" for `Track`/`HumanObservation` and "Human identification owner" for `FaceObservation`/`IdentityMatch`. Identity is an **enrichment** of a human track, not a replacement. The identity service depends on human analytics output but has its own lifecycle, models, privacy constraints, and ownership.

### Dependency flow:

```text
Human Analytics → produces Track + HumanObservation
                         ↓
Identity Service → consumes HumanObservation, produces FaceObservation + IdentityMatch
                         ↓ (enriches, does NOT replace)
Human Track remains the primary entity
```

## 5. Validation Service Structure

Status: PROVISIONALLY LOCKED (DR-021) — Single service with per-type sub-modules.

The validation service is a single logical service that contains type-specific validator sub-modules:

| Validator type | Validates | Produces |
|---|---|---|
| `human` | `HumanObservation` | `ValidationResult` |
| `vehicle_anpr` | `VehicleObservation`, `PlateObservation` | `ValidationResult` |
| `identity` | `IdentityMatch` | `ValidationResult` |
| `intrusion` | `IntrusionEvent` | `ValidationResult` |

Each validator type is documented in the `ValidationResult.validator_type` field. The validators apply deterministic checks (temporal, spatial, evidence, confidence, cross-module consistency) and **cannot directly notify operators** (SRS FR-08).

## 6. Sandbox Directory Structure

```text
services/
├── orchestrator/
│   ├── README.md
│   ├── pyproject.toml
│   ├── src/
│   └── tests/
│       ├── unit/
│       └── contract/
├── preprocessing/
│   ├── README.md
│   ├── pyproject.toml
│   ├── src/
│   └── tests/
│       ├── unit/
│       └── contract/
├── human/
│   ├── (same structure)
├── vehicle/
│   ├── (same structure)
├── identity/
│   ├── (same structure)
├── intrusion/
│   ├── (same structure)
├── validation/
│   ├── (same structure)
├── event-intelligence/
│   ├── (same structure)
└── event-response/
    ├── (same structure)
```

## 7. Sandbox Rules

A service sandbox **MAY** contain:

- Private helper functions and utilities
- Internal (non-canonical) data models
- Module-specific test code
- Service-specific configuration
- Private persistence models (not shared)

A service sandbox **MUST NOT**:

- Redefine canonical contracts
- Create duplicate global schemas or identifiers
- Directly depend on another module's private implementation
- Directly read/write another module's database tables
- Bypass canonical API/event contracts
- Import another module's private source directory

## 8. Inter-Service Communication Summary

| From | To | Mechanism | Data |
|---|---|---|---|
| Ingestion | Preprocessing | Video-plane internal (frame handle) | Frame + `FrameContext` |
| Preprocessing | Analytics modules | Event transport (via orchestrator routing) | `FrameContext` + `QualityContext` |
| Human analytics | Identity | Event transport | `HumanObservation` (with `track_id`) |
| Analytics modules | Validation | Event transport | Canonical observations |
| Analytics modules | Event Intelligence | Event transport | Canonical observations |
| Intrusion | Validation | Event transport | `IntrusionEvent` |
| Intrusion | Event Intelligence | Event transport | `IntrusionEvent` |
| Validation | Event Intelligence | Event transport | `ValidationResult` |
| Event Intelligence | Event Response | Event transport | `Event`, `Incident` |
| Event Response | Notification adapters | Event transport / internal | `Notification` |
| All services | Orchestrator | REST / health endpoint | `HealthStatus`, `ModuleRegistration` |
| UI | Event Response | REST API | Query requests / responses |
| UI | Platform/Intrusion | REST API | Camera, zone, configuration queries |
