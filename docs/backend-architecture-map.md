# Backend Architecture Map

This document outlines the pipeline flow and maps each logical module to its owner, contracts, and repository sandbox.

## System Flow

```text
CCTV
 ↓
Preprocessing
 ↓
Orchestrator boundary
 ↓
Human
Vehicle
Identity
Intrusion
 ↓
Validation
 ↓
Event Intelligence
 ↓
Event Response
 ↓
Database / API / Notifications
```

## Module Boundaries

### Orchestrator
- **Owner**: Platform
- **Purpose**: Module registration, configuration, and routing
- **Inputs**: Service states
- **Outputs**: Control instructions
- **Owned Contracts**: ModuleRegistration
- **Consumed Contracts**: HealthStatus
- **API Ownership**: `/api/v1/cameras`, `/api/v1/streams`
- **Database Ownership**: cameras, streams tables
- **Forbidden Responsibilities**: Does not process video frames or perform inference.
- **Sandbox**: `/services/orchestrator`

### Preprocessing
- **Owner**: Preprocessing
- **Purpose**: Frame selection and quality assessment
- **Inputs**: Video stream
- **Outputs**: FrameContext, QualityContext
- **Owned Contracts**: QualityContext
- **Consumed Contracts**: None
- **API Ownership**: None (Internal pipeline component)
- **Database Ownership**: None
- **Forbidden Responsibilities**: Must not perform business object detection (e.g. YOLO).
- **Sandbox**: `/services/preprocessing`

### Human Analytics
- **Owner**: Human Analytics
- **Purpose**: Human detection and tracking
- **Inputs**: FrameContext
- **Outputs**: HumanObservation, Track
- **Owned Contracts**: HumanObservation
- **Consumed Contracts**: QualityContext
- **API Ownership**: None (Produces async events)
- **Database Ownership**: observations (human slice)
- **Forbidden Responsibilities**: Must not classify vehicles or resolve identities.
- **Sandbox**: `/services/human`

### Vehicle Analytics
- **Owner**: Vehicle/ANPR
- **Purpose**: Vehicle detection and license plate recognition
- **Inputs**: FrameContext
- **Outputs**: VehicleObservation, PlateObservation, Track
- **Owned Contracts**: VehicleObservation, PlateObservation
- **Consumed Contracts**: QualityContext
- **API Ownership**: None (Produces async events)
- **Database Ownership**: observations (vehicle slice)
- **Forbidden Responsibilities**: Must not track humans.
- **Sandbox**: `/services/vehicle`

### Identity Enrichment
- **Owner**: Identity
- **Purpose**: Face extraction and identity matching
- **Inputs**: FrameContext, HumanObservation
- **Outputs**: FaceObservation, IdentityMatch
- **Owned Contracts**: FaceObservation, IdentityMatch
- **Consumed Contracts**: HumanObservation
- **API Ownership**: None (Produces async events)
- **Database Ownership**: observations (identity slice)
- **Forbidden Responsibilities**: Must not create bounding boxes for whole humans, only faces.
- **Sandbox**: `/services/identity`

### Intrusion Detection
- **Owner**: Intrusion
- **Purpose**: Zone definition and spatial crossing rules
- **Inputs**: Track, Zone configuration
- **Outputs**: IntrusionEvent
- **Owned Contracts**: Zone, IntrusionEvent
- **Consumed Contracts**: Track
- **API Ownership**: `/api/v1/zones`
- **Database Ownership**: zones, events (intrusion slice)
- **Forbidden Responsibilities**: Does not own object tracking logic.
- **Sandbox**: `/services/intrusion`

### Validation
- **Owner**: Validation
- **Purpose**: Rule-based validation of observations and events
- **Inputs**: Observations, Events
- **Outputs**: ValidationResult
- **Owned Contracts**: ValidationResult
- **Consumed Contracts**: All Observation/Event types
- **API Ownership**: None (Produces async events)
- **Database Ownership**: None (Stateless rule engine)
- **Forbidden Responsibilities**: Does not persist events or trigger alerts.
- **Sandbox**: `/services/validation`

### Event Intelligence
- **Owner**: Event Intelligence
- **Purpose**: Correlation of validated events into actionable incidents
- **Inputs**: ValidationResult, Event
- **Outputs**: Incident
- **Owned Contracts**: Event, Incident
- **Consumed Contracts**: ValidationResult
- **API Ownership**: None (Produces async events)
- **Database Ownership**: events, incidents
- **Forbidden Responsibilities**: Does not perform notification dispatch.
- **Sandbox**: `/services/event-intelligence`

### Event Response
- **Owner**: Event Response
- **Purpose**: Alerting, acknowledgement, and notification dispatch
- **Inputs**: Incident
- **Outputs**: Alert, Notification
- **Owned Contracts**: Alert, Notification
- **Consumed Contracts**: Incident
- **API Ownership**: `/api/v1/observations`, `/api/v1/events`, `/api/v1/incidents`, `/api/v1/alerts`, `/api/v1/notifications`
- **Database Ownership**: alerts, notifications
- **Forbidden Responsibilities**: Does not define correlation rules.
- **Sandbox**: `/services/event-response`
