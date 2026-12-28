# Canonical Data Contract Specification

## 1. Normative conventions

All fields use `snake_case`. JSON keys are UTF-8. All IDs are lowercase UUIDv7 strings (proposed design decision) unless a later approved contract specifies an external immutable identifier; IDs are opaque and never parsed for business meaning. IDs named `*_id` refer only to the entity named. `schema_version` is SemVer. All `*_at` timestamps are RFC 3339 with `Z` (UTC). Local display time is a UI conversion only. Clock skew tolerance is configurable (proposed default: 5 seconds) and records remain ordered primarily by `event_at`, then `published_at`, then ID.

Every message has this envelope:

```json
{"schema_version":"1.0.0","message_id":"uuid","request_id":"uuid","producer":"service-name","published_at":"2026-09-13T00:00:00Z","payload":{}}
```

Required values are never omitted. Optional values are omitted rather than set to a sentinel; `null` is allowed only where explicitly marked nullable. Enumerations are closed within a major version. Unknown fields must be ignored by compatible consumers; producers must not rely on them until the version is approved.

## 2. Time, space, confidence and evidence

* `event_at`: when the physical observation/transition occurred, usually source-frame time.
* `ingested_at`: when platform ingress accepted the frame/message.
* `processed_at`: when producer completed processing.
* `published_at`: when the canonical message was emitted.
* Image coordinate reference is the **unrotated decoded frame pixel space**, origin top-left, x rightward, y downward. `BoundingBox` is `{x_min,y_min,x_max,y_max}` in pixels and requires `0 ≤ x_min < x_max ≤ frame_width`, `0 ≤ y_min < y_max ≤ frame_height`.
* Normalized geometry uses `[0,1]` relative to that same frame and is explicitly identified as `coordinate_space: normalized_frame`. Zone points use the same coordinate space declared by their zone; do not mix pixel and normalized points.
* Geographic location is optional GeoJSON WGS84 longitude/latitude, declared separately as `geographic_location`; it is never substituted for image coordinates.
* Scores are decimal numbers in inclusive `[0,1]`: `model_confidence` is the producer model’s confidence; `validation_confidence` is validator support; `identity_confidence` is match similarity/calibration output; `event_confidence` is confidence in an event assertion; `incident_confidence` is correlation confidence. They are not interchangeable and never appear as generic `confidence`.
* `EvidenceReference` references, never embeds, media bytes.

## 3. Reusable structures

| Structure | Required fields | Meaning |
|---|---|---|
| `ModelProvenance` | `model_name`, `model_version`, `inference_version` | Exact producing model/build; optional `configuration_version`. |
| `BoundingBox` | `x_min`, `y_min`, `x_max`, `y_max`, `coordinate_space` | Pixel or normalized frame rectangle under the convention above. |
| `EvidenceReference` | `evidence_id`, `evidence_type`, `uri`, `captured_at`, `access_scope` | `evidence_type`: `frame`, `frame_range`, `video_segment`, `image_crop`, `metadata`, `detection_region`; URI is an opaque, authorized locator. Optional checksum, start/end time, region. |
| `SourceReference` | `camera_id`, `stream_id`, `frame_id` | Source of an asserted observation. |
| `EntityReference` | `entity_type`, `entity_id` | `entity_type`: camera, stream, frame, track, observation, event, incident, alert, zone, identity. |

## 4. Entity contracts

| Entity | Required fields | Optional fields / notes |
|---|---|---|
| `Camera` | `camera_id`, `display_name`, `status`, `created_at`, `updated_at` | location, capabilities, `active_stream_id`; status: `registered`, `online`, `degraded`, `offline`, `retired`. |
| `Stream` | `stream_id`, `camera_id`, `source_type`, `status`, `created_at`, `updated_at` | source type `rtsp`, `ip_camera`, `recorded`, `simulated`; source URI is secret/config, never returned to ordinary UI. |
| `FrameContext` | `frame_id`, `camera_id`, `stream_id`, `event_at`, `ingested_at`, `frame_width`, `frame_height`, `orientation_degrees`, `evidence` | `frame_sequence`, sampling configuration version. |
| `QualityContext` | `frame_id`, `quality_score`, `lighting_condition`, `enhancement_status`, `assessed_at` | brightness, contrast, blur, noise, visibility, fog_haze indicator, weather classification, reasons. Lighting: `day`, `night`, `dawn_dusk`, `unknown`; enhancement: `not_attempted`, `applied`, `not_needed`, `failed`. |
| `Track` | `track_id`, `camera_id`, `stream_id`, `entity_kind`, `started_at`, `last_seen_at`, `status` | entity kind `human` or `vehicle`; status `active`, `ended`, `lost`; termination reason. |
| `HumanObservation` | `observation_id`, `track_id`, `source`, `event_at`, `processed_at`, `bounding_box`, `model_confidence`, `model`, `quality_context_ref`, `evidence` | supported attributes only; attributes need explicit name/source and cannot assert identity. |
| `VehicleObservation` | Human fields plus `vehicle_class` | vehicle class controlled enum `car`, `motorcycle`, `bus`, `truck`, `van`, `other`, `unknown`; color optional and asserted only when supported. |
| `PlateObservation` | `observation_id`, `vehicle_observation_id`, `track_id`, `source`, `event_at`, `processed_at`, `bounding_box`, `plate_detection_confidence`, `ocr_confidence`, `model`, `evidence` | `plate_text` optional/nullable when unreadable; normalized plate format/rules are jurisdiction-policy deferred. |
| `FaceObservation` | `observation_id`, `human_observation_id`, `track_id`, `source`, `event_at`, `processed_at`, `bounding_box`, `face_quality_score`, `model_confidence`, `model`, `evidence` | embeddings are private and MUST NOT appear in this contract. |
| `IdentityMatch` | `identity_match_id`, `face_observation_id`, `identity_state`, `evaluated_at`, `identity_model`, `evidence` | state `no_candidate`, `candidate`, `verified`, `rejected`, `unavailable`; candidate/verified requires `identity_id`, `identity_confidence`; verified requires `verification_method`, `verified_at`, `verified_by`. |
| `Zone` | `zone_id`, `camera_id`, `zone_version`, `zone_type`, `coordinate_space`, `geometry`, `status`, `created_at`, `updated_at` | type `area`, `fence`, `line`; geometry valid non-self-intersecting polygon/line as applicable; status `active`, `inactive`, `retired`. |
| `IntrusionEvent` | `event_id`, `zone_id`, `zone_version`, `camera_id`, `track_id`, `transition`, `event_at`, `event_confidence`, `spatial_validation`, `evidence` | transition `entered`, `exited`, `crossed`, `dwell_exceeded`; linked observation IDs optional. |
| `ValidationResult` | `validation_id`, `subject`, `validator_type`, `outcome`, `validated_at`, `validation_confidence`, `reasons`, `validator_version` | subject is `EntityReference`; type `human`, `vehicle_anpr`, `identity`, `intrusion`; outcome `accepted`, `rejected`, `inconclusive`, `unavailable`; evidence refs optional. |
| `Observation` | `observation_id`, `observation_type`, `source`, `event_at`, `processed_at`, `payload` | type `human`, `vehicle`, `plate`, `face`; payload is exactly one corresponding canonical object; serves transport/query polymorphism, not duplication. |
| `Event` | `event_id`, `event_type`, `state`, `event_at`, `created_at`, `event_confidence`, `subject_refs`, `evidence`, `source_refs` | state `observed`, `validated`, `rejected`, `superseded`; event types are authority-governed. |
| `Incident` | `incident_id`, `incident_type`, `state`, `opened_at`, `updated_at`, `incident_confidence`, `event_ids`, `rule_version`, `priority` | state from SRS; priority `low`, `medium`, `high`, `critical`; correlation rationale/evidence optional. |
| `Alert` | `alert_id`, `subject`, `priority`, `state`, `created_at`, `message`, `event_or_incident_id` | subject `EntityReference`; state lifecycle from SRS; acknowledgement object optional. |
| `Notification` | `notification_id`, `alert_id`, `channel`, `state`, `created_at`, `attempt_count` | channel policy-defined; state `pending`, `sent`, `failed`, `suppressed`; receipt/error optional. |
| `HealthStatus` | `service`, `status`, `observed_at`, `liveness`, `readiness`, `schema_version` | status `healthy`, `degraded`, `unhealthy`, `unknown`; model status/version, queue backlog, latency, last inference, stream status. |
| `Error` | `error_code`, `message`, `details`, `request_id`, `timestamp`, `service`, `schema_version`, `retryable` | details is safe structured data only; error code namespaced `SERVICE_CATEGORY_CODE`. |
| `AuditRecord` | `audit_id`, `occurred_at`, `actor_type`, `actor_id`, `action`, `target`, `outcome`, `request_id` | actor type `user`, `service`, `system`; before/after summaries must be redacted; immutable append-only. |

## 5. Identity and uncertainty rules

An `IdentityMatch` with `candidate` is a possibility, not a person assertion. It SHALL be displayed/consumed as unverified. Only state `verified` may support wording that an identity is verified, and it requires the approved verification method/actor fields. `identity_id` is a stable identity-registry reference, not a human `track_id`; a track is never overwritten with it.

## 6. Identifier, idempotency and version rules

Producers generate `frame_id`, `observation_id`, `event_id`, etc. only for their owned entity. Event-response owns incident/alert/notification IDs. A retried publication retains message/entity IDs and uses the same idempotency key. `model_version` and schema version are mandatory wherever model output or inter-service data is persisted/published. Entity IDs cannot be reused after deletion, expiry or tracker reset.

## 7. Schema change rule

Additive optional fields may be introduced only after approval and a compatible minor-version release. Required-field additions, type/meaning/enum/time/space/ID changes, field removals and changed nullability are breaking: new major version plus migration are mandatory. Examples and machine-readable JSON Schema/OpenAPI artifacts shall be added to `/contracts/schemas`, `/contracts/events`, and `/contracts/openapi` when implementation begins.
