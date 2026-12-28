import json
import os

enums = [
    {"name": "camera_status.json", "title": "CameraStatus", "enum": ["registered", "online", "degraded", "offline", "retired"], "desc": "Camera lifecycle status"},
    {"name": "stream_source_type.json", "title": "StreamSourceType", "enum": ["rtsp", "ip_camera", "recorded", "simulated"], "desc": "Video stream source type"},
    {"name": "stream_status.json", "title": "StreamStatus", "enum": ["active", "paused", "disconnected", "error", "retired"], "desc": "Stream connection status"},
    {"name": "lighting_condition.json", "title": "LightingCondition", "enum": ["day", "night", "dawn_dusk", "unknown"], "desc": "Lighting/environment condition"},
    {"name": "enhancement_status.json", "title": "EnhancementStatus", "enum": ["not_attempted", "applied", "not_needed", "failed"], "desc": "Frame enhancement status"},
    {"name": "coordinate_space.json", "title": "CoordinateSpace", "enum": ["pixel_frame", "normalized_frame", "geographic"], "desc": "Spatial coordinate space (DR-029 LOCKED)"},
    {"name": "track_entity_kind.json", "title": "TrackEntityKind", "enum": ["human", "vehicle"], "desc": "Kind of tracked entity"},
    {"name": "track_status.json", "title": "TrackStatus", "enum": ["active", "ended", "lost"], "desc": "Track lifecycle status"},
    {"name": "vehicle_class.json", "title": "VehicleClass", "enum": ["car", "motorcycle", "bus", "truck", "van", "other", "unknown"], "desc": "Vehicle classification type"},
    {"name": "identity_state.json", "title": "IdentityState", "enum": ["no_candidate", "candidate", "verified", "rejected", "unavailable"], "desc": "Identity match evaluation state"},
    {"name": "zone_type.json", "title": "ZoneType", "enum": ["area", "fence", "line"], "desc": "Virtual zone geometry type"},
    {"name": "zone_status.json", "title": "ZoneStatus", "enum": ["active", "inactive", "retired"], "desc": "Zone lifecycle status"},
    {"name": "intrusion_transition.json", "title": "IntrusionTransition", "enum": ["entered", "exited", "crossed", "dwell_exceeded"], "desc": "Zone boundary transition type"},
    {"name": "validator_type.json", "title": "ValidatorType", "enum": ["human", "vehicle_anpr", "identity", "intrusion"], "desc": "Validation domain type"},
    {"name": "validation_outcome.json", "title": "ValidationOutcome", "enum": ["accepted", "rejected", "inconclusive", "unavailable"], "desc": "Validation assessment outcome"},
    {"name": "evidence_type.json", "title": "EvidenceType", "enum": ["frame", "frame_range", "video_segment", "image_crop", "metadata", "detection_region"], "desc": "Evidence media/data type"},
    {"name": "event_state.json", "title": "EventState", "enum": ["observed", "validated", "rejected", "superseded"], "desc": "Event lifecycle state"},
    {"name": "incident_state.json", "title": "IncidentState", "enum": ["open", "investigating", "escalated", "resolved", "dismissed"], "desc": "Incident lifecycle state"},
    {"name": "incident_priority.json", "title": "IncidentPriority", "enum": ["low", "medium", "high", "critical"], "desc": "Incident/alert priority level"},
    {"name": "alert_state.json", "title": "AlertState", "enum": ["new", "delivered", "delivery_failed", "acknowledged", "closed"], "desc": "Alert lifecycle state"},
    {"name": "notification_state.json", "title": "NotificationState", "enum": ["pending", "sent", "failed", "suppressed"], "desc": "Notification delivery state"},
    {"name": "actor_type.json", "title": "ActorType", "enum": ["user", "service", "system"], "desc": "Audit record actor type"},
    {"name": "health_service_status.json", "title": "HealthServiceStatus", "enum": ["healthy", "degraded", "unhealthy", "unknown"], "desc": "Service health status"},
    {"name": "entity_type.json", "title": "EntityType", "enum": ["camera", "stream", "frame", "track", "observation", "event", "incident", "alert", "zone", "identity"], "desc": "Canonical entity type for EntityReference"},
    {"name": "observation_type.json", "title": "ObservationType", "enum": ["human", "vehicle", "plate", "face"], "desc": "Observation payload type"},
    {"name": "module_type.json", "title": "ModuleType", "enum": ["preprocessing", "human_analytics", "vehicle_analytics", "identity_analytics", "intrusion_analytics", "validation", "event_intelligence", "event_response"], "desc": "Analytics/service module type (DR-036 PROVISIONAL)"}
]

os.makedirs(r'd:\PYTHON LOL\Hackathon Ideas\SIH\contracts\enums', exist_ok=True)

for e in enums:
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": f"https://sih26187.internal/contracts/enums/{e['name']}",
        "title": e['title'],
        "description": f"{e['desc']}. Closed within major schema version (DR-039 LOCKED).",
        "type": "string",
        "enum": e['enum']
    }
    with open(rf"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\enums\{e['name']}", 'w') as f:
        json.dump(schema, f, indent=2)

print("Enums created.")
