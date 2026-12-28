# Evidence Governance Specification

> Authority: [canonical-contracts.md](canonical-contracts.md) §2–§3, [SRS](srs.md) §27.4, §27.6
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-031

## 1. Core Principle

The canonical domain payload **MUST NOT** contain embedded binary image or video data. All evidence is referenced, never embedded.

Status: LOCKED (DR-031)

## 2. EvidenceReference — Canonical Reusable Structure

`EvidenceReference` is a **reusable structure**, not a standalone persisted entity. It is embedded within entities that assert observations, events, or other evidence-backed claims.

### Required Fields

| Field | Type | Meaning |
|---|---|---|
| `evidence_id` | UUIDv7 string | Globally unique identifier for this evidence item |
| `evidence_type` | Enum string | Type of evidence (see §3) |
| `uri` | String | Opaque, authorized locator for the evidence media/metadata |
| `captured_at` | RFC 3339 UTC string | When the evidence was captured |
| `access_scope` | String | Authorization scope required to access this evidence |

### Optional Fields

| Field | Type | Meaning |
|---|---|---|
| `checksum` | String | Integrity checksum (algorithm:value format, e.g., `sha256:abc123…`) |
| `start_time` | RFC 3339 UTC string | Start time for temporal evidence (frame_range, video_segment) |
| `end_time` | RFC 3339 UTC string | End time for temporal evidence |
| `region` | BoundingBox | Spatial region within the evidence (for detection_region, image_crop) |

## 3. Evidence Types

| `evidence_type` | Description | Typical use |
|---|---|---|
| `frame` | A single video frame | Source frame for an observation |
| `frame_range` | A contiguous range of frames | Track evidence spanning multiple frames |
| `video_segment` | A time-bounded video clip | Incident evidence, review clip |
| `image_crop` | A cropped region of a frame | Face crop, plate crop, detection region |
| `metadata` | Structured metadata (JSON/text) | Model output metadata, configuration snapshot |
| `detection_region` | A marked region within a frame | Bounding box visualization, annotation overlay |

This enumeration is **closed** within a major schema version (DR-039). Adding a new evidence type requires a minor schema version bump with ACA approval.

## 4. URI Semantics

| Rule | Description |
|---|---|
| Opacity | The URI is an opaque locator. Consumers must not parse it for path structure, file extension, or storage location |
| Authorization | Access to the URI is controlled by the `access_scope`. Unauthorized consumers receive an authorization error, not a broken link |
| Not a public path | The URI is never a raw filesystem path, camera stream URL, or credential-bearing URL |
| Immutability | Once published, the evidence URI must remain stable for the evidence's retention lifetime |
| Storage backend | The actual storage backend (file system, object store, database BLOB) is **DEFERRED** (SRS §24.5). The URI scheme abstracts over the backend |

## 5. Evidence Lifecycle

| Phase | Rule |
|---|---|
| Creation | Evidence is created by the producing service at the time of observation/event. The producer assigns `evidence_id` and `captured_at` |
| Immutability | Evidence content is immutable once captured. Metadata may be enriched (e.g., adding checksum after upload) but content must not change |
| Retention | Retention and deletion follow an approved policy. Retention policy is **DEFERRED** (SRS §24.6) |
| Deletion audit | Deletion of evidence is itself auditable where legally or operationally required |
| Access control | Evidence access is restricted by `access_scope`. Face crops, embeddings, and identity-related evidence have elevated access restrictions |

## 6. Evidence in Entities

Entities that reference evidence:

| Entity | Evidence field | Typical evidence types |
|---|---|---|
| `FrameContext` | `evidence` (single or list) | `frame` |
| `HumanObservation` | `evidence` (list) | `frame`, `image_crop`, `detection_region` |
| `VehicleObservation` | `evidence` (list) | `frame`, `image_crop`, `detection_region` |
| `PlateObservation` | `evidence` (list) | `image_crop`, `detection_region` |
| `FaceObservation` | `evidence` (list) | `image_crop` |
| `IdentityMatch` | `evidence` (list) | `image_crop`, `metadata` |
| `IntrusionEvent` | `evidence` (list) | `frame`, `frame_range`, `video_segment` |
| `ValidationResult` | `evidence` (optional list) | `metadata` |
| `Event` | `evidence` (list) | `frame`, `frame_range`, `video_segment`, `metadata` |
| `Incident` | Evidence via referenced events | Inherited from constituent events |

## 7. Forbidden Practices

- ❌ Embedding raw image bytes (JPEG, PNG, BMP) in canonical domain messages
- ❌ Embedding raw video bytes (H.264, MP4) in canonical domain messages
- ❌ Embedding face embeddings / feature vectors in canonical contracts (SRS §16, canonical-contracts.md §4)
- ❌ Using raw camera stream URLs as evidence URIs
- ❌ Including storage credentials or access tokens in evidence URIs
- ❌ Exposing internal filesystem paths as evidence URIs
- ❌ Modifying evidence content after capture
- ❌ Deleting evidence without an audit record (when required by policy)
- ❌ Returning evidence URIs to unauthorized consumers
