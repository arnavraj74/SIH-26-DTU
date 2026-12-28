# Frontend Architecture Specification

## Overview
The SIH26187 frontend is a React/TypeScript application built using Vite, designed as a direct consumer of the canonical backend contracts. It operates as the Command Console for operators monitoring the border surveillance system.

## Framework & Tooling
* **Framework:** React 19, TypeScript
* **Build Tool:** Vite
* **State Management:** Zustand
* **Data Fetching:** TanStack React Query
* **Styling:** Tailwind CSS (v4)
* **Testing:** Vitest, React Testing Library

## Architectural Boundaries
> **The frontend is a consumer of canonical backend contracts and does not define backend semantics.**

The frontend relies exclusively on the approved REST APIs (15 paths / 19 endpoints) and JSON Schemas defined in the `/contracts` directory.

### API Client & Mock Mode
The frontend currently implements an `api/client.ts` capable of interacting with the real backend. In the current platform state, it heavily utilizes mock data to demonstrate functionality since real AI modules are not yet implemented.
- **Real API Boundary:** All API calls are mapped through the `api/client.ts` layer.
- **Mock Responses:** Generated based strictly on the canonical schemas.

### Media & Intelligence Separation
The video playback state is completely isolated from the surveillance intelligence state.

```text
VIDEO PLAYER
    |
    +-- Play
    +-- Pause
    +-- Buffer
    +-- Behind-live
    +-- Go Live
```
is independent from:
```text
SURVEILLANCE INTELLIGENCE
    |
    +-- Detection
    +-- Tracking
    +-- Validation
    +-- Events
    +-- Incidents
    +-- Alerts
    +-- Notifications
```

**Crucially:** Pausing the player MUST NOT pause backend intelligence. The system continues to process frames and raise alerts even if the operator is reviewing past footage.

## Current Frontend Status

### Available Now
* Command Console
* Alerts
* Incidents
* Events
* Notifications
* Zones
* Health
* Mock data API layer
* API client structure
* Analytics-layer controls
* Video-player state model
* `VIDEO FEED NOT FOUND` empty state
* Dark/light mode theme toggling

### Not Yet Available
* Real CCTV stream integration
* Real AI observations from models
* Real model-generated alerts
* Operator feedback (👍/👎) - Deferred as not part of the current backend contract
* Production event transport integration
