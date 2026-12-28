# Identifier Governance Specification

> Authority: [canonical-contracts.md](canonical-contracts.md) §1, §6, [SRS](srs.md) §27.4–§27.5
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-001

## 1. Core Rules

1. **One identifier per concept.** No module may invent an alternate global identifier for the same canonical entity.
2. **Opaque identifiers.** IDs are opaque strings. They must never be parsed for business meaning (e.g., extracting timestamps from UUIDs for domain logic).
3. **No reuse.** Entity IDs cannot be reused after deletion, expiry, or tracker reset.
4. **Naming convention.** All identifiers use the `*_id` suffix and refer only to the entity named.
5. **Format.** All entity identifiers are lowercase UUIDv7 strings unless explicitly documented otherwise.

## 2. UUIDv7 Evaluation

Status: **PROVISIONALLY LOCKED** (DR-001)

| Criterion | Assessment |
|---|---|
| **Uniqueness** | Globally unique by specification — 48-bit millisecond timestamp + 74 bits of randomness. No coordination needed between services |
| **Ordering** | Time-sortable — timestamp in high bits provides chronological ordering. Excellent for database B-tree indexes and chronological queries |
| **Database suitability** | Superior to UUIDv4 — time-sorted nature avoids random I/O on B-tree indexes. Compatible with all major databases as string or binary(16) |
| **Python support** | Available via `uuid6` or `uuid_utils` third-party packages. Python stdlib does not yet natively support UUIDv7 — a minor dependency |
| **API serialization** | Standard UUID string format (`8-4-4-4-12` hex). Universally supported in JSON, REST, databases |
| **Implementation compatibility** | Standard RFC 9562 (proposed). Compatible with all major frameworks and databases |

**Reason for PROVISIONALLY LOCKED (not LOCKED):**
- The [canonical-contracts.md](canonical-contracts.md) §1 explicitly calls UUIDv7 a "proposed design decision"
- Python stdlib does not natively support UUIDv7 (requires third-party library dependency)
- If the team later selects a database with native ID generation (e.g., Snowflake IDs), this could be revisited

**Reason not DEFERRED:**
- The benefits are clear and uncontested
- No competing proposal exists
- All downstream design (ordering, indexing, generation) depends on this choice
- The system needs a working ID format to proceed with schema design

## 3. Canonical Identifier Table

| Identifier | Generation authority | Format | Persistent? | Uniqueness scope | Externally exposed? | Parent entity | Lifecycle |
|---|---|---|---|---|---|---|---|
| `camera_id` | Platform/Ingestion | UUIDv7 | Yes | Global | Yes (REST API) | None (root entity) | Created at camera registration; never reused after retirement |
| `stream_id` | Platform/Ingestion | UUIDv7 | Yes | Global | Yes (REST API) | `camera_id` | Created at stream registration; never reused |
| `session_id` | Ingestion (internal) | UUIDv7 | No (internal only) | Per stream | No | `stream_id` | Created at stream connection; ends at disconnection. **Internal to Ingestion** |
| `frame_id` | Ingestion | UUIDv7 | Yes (via `FrameContext`) | Global | Yes (event transport) | `stream_id` | Created at frame ingestion; immutable |
| `track_id` | Analytics owner (human or vehicle) | UUIDv7 | Yes | Per `camera_id` + `stream_id` | Yes (event transport, API) | `camera_id`, `stream_id` | Created at first detection; never recycled after tracker reset (new track = new ID) |
| `observation_id` | Producing analytics module | UUIDv7 | Yes | Global | Yes (REST API) | `track_id` | Created at observation publication; immutable |
| `identity_match_id` | Identity service | UUIDv7 | Yes | Global | Yes (authorized only) | `face_observation_id` | Created at identity evaluation; immutable |
| `event_id` | Event Intelligence or Intrusion (for `IntrusionEvent`) | UUIDv7 | Yes | Global | Yes (REST API) | None (references `observation_id`s) | Created at event assertion; lifecycle: observed→validated→rejected/superseded |
| `incident_id` | Event Intelligence | UUIDv7 | Yes | Global | Yes (REST API) | None (references `event_id`s) | Created at incident opening; lifecycle: open→investigating→resolved/dismissed |
| `alert_id` | Event Response | UUIDv7 | Yes | Global | Yes (REST API) | `event_id` or `incident_id` | Created at alert generation; lifecycle: new→acknowledged→closed |
| `notification_id` | Event Response | UUIDv7 | Yes | Global | Limited (internal + audit) | `alert_id` | Created at notification dispatch attempt |
| `zone_id` | Intrusion service | UUIDv7 | Yes | Global | Yes (REST API) | `camera_id` | Created at zone creation; never reused after retirement |
| `zone_version` | Intrusion service | Integer (monotonic per `zone_id`) | Yes | Per `zone_id` | Yes (REST API) | `zone_id` | Incremented on each zone update; immutable once published |
| `identity_id` | Identity service | UUIDv7 | Yes | Global (identity registry) | Yes (authorized only) | None (identity registry root) | Created in identity registry; lifecycle managed by identity service + policy |
| `evidence_id` | Any evidence producer | UUIDv7 | Yes | Global | Yes (authorized access) | None | Created at evidence capture; immutable |
| `validation_id` | Validation service | UUIDv7 | Yes | Global | Yes (event transport) | None (references subject via `EntityReference`) | Created at validation completion; immutable |
| `audit_id` | System (any authorized service) | UUIDv7 | Yes | Global | Limited (authorized audit) | None | Created at audit event; immutable, append-only |
| `request_id` | Any API caller / system | UUIDv7 | Yes (via audit, logs) | Global | Yes (API request/response headers) | None | Created per API request; carried through processing chain |
| `message_id` | Any event producer | UUIDv7 | Transient (transport only) | Global | No (transport internal) | None | Created per message publication; transport-scoped |
| `module_id` | Orchestrator | UUIDv7 | Yes | Global | Yes (health/management API) | None | Created at module registration |

## 4. Non-Identifier Version/Provenance Fields

These are not entity identifiers but are governed fields:

| Field | Format | Set by | Meaning |
|---|---|---|---|
| `model_name` | Namespaced string (e.g., `human.yolov8n`) | Analytics module owner | Name of the producing model |
| `model_version` | SemVer string (e.g., `1.2.0`) | Analytics module owner | Version of the producing model |
| `inference_version` | String | Analytics module owner | Build/inference runtime version |
| `configuration_version` | String (optional) | Any service | Version of the configuration used for processing |
| `schema_version` | SemVer string (e.g., `1.0.0`) | ACA | Version of the canonical schema for the entity/message |
| `rule_version` | String | Event Intelligence | Version of the correlation rule set used |
| `validator_version` | String | Validation service | Version of the validator implementation/rules |

## 5. Idempotency Key

Every event-producing interface must include a deterministic idempotency key.

| Rule | Description |
|---|---|
| **Key composition** | The entity ID (e.g., `observation_id`, `event_id`) serves as the primary idempotency key |
| **Retry identity** | A retried publication retains the same entity ID and idempotency key. A new transport `message_id` is permitted if the envelope specification allows it |
| **Deduplication** | Event/Response treats duplicate delivery (same entity ID) as a no-op or recorded duplicate, never creating a second incident/alert |
| **Replay** | Replayed messages with previously-seen entity IDs are processed idempotently; the outcome is observable |

## 6. Forbidden Practices

- ❌ Inventing alternate global identifiers for existing canonical entities
- ❌ Parsing UUIDs for embedded timestamps in domain logic (IDs are opaque)
- ❌ Reusing entity IDs after deletion, expiry, or tracker reset
- ❌ Creating a `person_id` that replaces `track_id` (SRS §20)
- ❌ Using auto-incrementing integers as global identifiers (database-local sequences are permitted for internal ordering only)
- ❌ Using different ID formats in different services for the same entity type
- ❌ Omitting `schema_version` from persisted/published messages
