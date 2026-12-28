# API Governance Specification

## API and transport policy

Shared control/query APIs use `/api/v1/...` and JSON. Analytics observations, validation results, intrusion events, incidents and alerts use asynchronous canonical event transport; the broker/transport is intentionally deferred. REST is not the default transport for high-rate perception output. Every event uses the envelope in [canonical contracts](canonical-contracts.md), a durable idempotency key, and a topic/routing name governed by the Authority (proposed: `sih.v1.<entity>.<action>`).

## Endpoint baseline (15 approved paths, 19 operations)

| Method/path | Contract | Owner | Purpose |
|---|---|---|---|
| `POST /api/v1/cameras` | Camera | Platform/Ingestion | register camera |
| `GET /api/v1/cameras`, `GET /api/v1/cameras/{camera_id}` | Camera | Platform/Ingestion | query camera state |
| `POST /api/v1/cameras/{camera_id}/streams` | Stream | Platform/Ingestion | register/control stream |
| `GET /api/v1/streams/{stream_id}/health` | HealthStatus | Platform/Ingestion | stream health |
| `GET /api/v1/zones`, `POST /api/v1/zones` | Zone | Intrusion | list/create zone |
| `GET/PATCH /api/v1/zones/{zone_id}` | Zone | Intrusion | query/versioned update; no in-place history rewrite |
| `GET /api/v1/observations` | Observation | Event/Response | authorized canonical query |
| `GET /api/v1/events`, `GET /api/v1/events/{event_id}` | Event | Event/Response | event query |
| `GET /api/v1/incidents`, `GET/PATCH /api/v1/incidents/{incident_id}` | Incident | Event/Response | query/state transition |
| `GET /api/v1/alerts`, `POST /api/v1/alerts/{alert_id}/acknowledgements` | Alert | Event/Response | alert query/acknowledge |
| `GET /api/v1/notifications` | Notification | Event/Response | delivery status |
| `GET /api/v1/health` | HealthStatus | each service | standard service status |

`PATCH` accepts only explicitly documented lifecycle/config fields and requires optimistic `version`/ETag semantics. Deleting shared history is not an ordinary API operation. List APIs use documented cursor pagination, filter names and authorization; no private DB shape leaks.

## Event contracts

| Event name | Producer | Consumers |
|---|---|---|
| `human_observation.created` | Human | Validation, Event Intelligence, Event Response |
| `vehicle_observation.created`, `plate_observation.created` | Vehicle/ANPR | Validation, Event Intelligence, Event Response |
| `face_observation.created`, `identity_match.evaluated` | Identity | Identity validation, Event Intelligence, Event Response |
| `intrusion_event.created` | Intrusion | Intrusion validation, Event Intelligence, Event Response |
| `validation_result.created` | Validator | Event Intelligence, Event Response |
| `incident.opened|updated|resolved` | Event Intelligence | Event Response, UI integration |
| `alert.created|acknowledged|closed` | Event Response | Notification adapter, UI integration |

## Error contract

Non-2xx API responses return `{ "error": Error }`. HTTP status maps: 400 malformed payload, 401 unauthenticated, 403 unauthorized, 404 absent, 409 version/idempotency conflict, 422 semantically invalid contract, 429 capacity limit, 500 unexpected, 502 dependency failure, 503 unavailable, 504 timeout. Error messages never expose credentials, embeddings or raw source URIs.

## Versioning and deprecation

Major version changes introduce `/api/v2`, a new event major, migration guide and parallel support period approved by the Authority. Minor releases may add approved optional fields/endpoints; patch releases correct documentation/implementation without contract change. The owner announces deprecation, affected consumers, end date, migration and contract tests before removal. Breaking changes MUST NOT be silently committed. Consumers do not own provider interfaces.

## Contract change request

A request contains: change/rationale; old and proposed contract; affected owners/consumers; compatibility classification; version; migration/rollback; examples; security/privacy impact; test updates; Authority decision. Until approved, an agent reports:

```text
CONTRACT VIOLATION
Expected: <approved contract>
Received: <actual payload/interface>
Required change: <proposal>
```

It must not edit `/contracts` to make local code compile.
