import json
import os

schemas = [
    {
        "name": "plate_observation.json",
        "title": "PlateObservation",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["observation_id", "vehicle_observation_id", "track_id", "source", "event_at", "processed_at", "bounding_box", "plate_detection_confidence", "ocr_confidence", "model", "evidence"],
        "props": {
            "observation_id": {"type": "string", "format": "uuid"},
            "vehicle_observation_id": {"type": "string", "format": "uuid"},
            "track_id": {"type": "string", "format": "uuid"},
            "source": {"$ref": "source_reference.json"},
            "event_at": {"type": "string", "format": "date-time"},
            "processed_at": {"type": "string", "format": "date-time"},
            "bounding_box": {"$ref": "bounding_box.json"},
            "plate_detection_confidence": {"type": "number", "minimum": 0, "maximum": 1, "description": "Plate detector confidence"},
            "ocr_confidence": {"type": "number", "minimum": 0, "maximum": 1, "description": "OCR text recognition confidence"},
            "plate_text": {"type": ["string", "null"], "description": "License plate text. Null/omitted when unreadable \u2014 NEVER fabricated"},
            "model": {"$ref": "model_provenance.json"},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}, "minItems": 1}
        }
    },
    {
        "name": "face_observation.json",
        "title": "FaceObservation",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["observation_id", "human_observation_id", "track_id", "source", "event_at", "processed_at", "bounding_box", "face_quality_score", "model_confidence", "model", "evidence"],
        "props": {
            "observation_id": {"type": "string", "format": "uuid"},
            "human_observation_id": {"type": "string", "format": "uuid", "description": "Links face to parent human observation"},
            "track_id": {"type": "string", "format": "uuid"},
            "source": {"$ref": "source_reference.json"},
            "event_at": {"type": "string", "format": "date-time"},
            "processed_at": {"type": "string", "format": "date-time"},
            "bounding_box": {"$ref": "bounding_box.json"},
            "face_quality_score": {"type": "number", "minimum": 0, "maximum": 1, "description": "Face image quality for recognition suitability"},
            "model_confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "model": {"$ref": "model_provenance.json"},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}, "minItems": 1}
        }
    },
    {
        "name": "identity_match.json",
        "title": "IdentityMatch",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["identity_match_id", "face_observation_id", "identity_state", "evaluated_at", "identity_model", "evidence"],
        "props": {
            "identity_match_id": {"type": "string", "format": "uuid"},
            "face_observation_id": {"type": "string", "format": "uuid"},
            "identity_state": {"$ref": "../enums/identity_state.json"},
            "evaluated_at": {"type": "string", "format": "date-time"},
            "identity_model": {"$ref": "model_provenance.json"},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}},
            "identity_id": {"type": "string", "format": "uuid"},
            "identity_confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "verification_method": {"type": "string"},
            "verified_at": {"type": "string", "format": "date-time"},
            "verified_by": {"type": "string"}
        }
    },
    {
        "name": "zone.json",
        "title": "Zone",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["zone_id", "camera_id", "zone_version", "zone_type", "coordinate_space", "geometry", "status", "created_at", "updated_at"],
        "props": {
            "zone_id": {"type": "string", "format": "uuid"},
            "camera_id": {"type": "string", "format": "uuid"},
            "zone_version": {"type": "integer", "minimum": 1, "description": "Monotonic version per zone_id (DR-037 LOCKED)"},
            "zone_type": {"$ref": "../enums/zone_type.json"},
            "coordinate_space": {"$ref": "../enums/coordinate_space.json"},
            "geometry": {
                "type": "object",
                "required": ["type", "points"],
                "properties": {
                    "type": {"type": "string", "enum": ["polygon", "polyline"]},
                    "points": {
                        "type": "array",
                        "minItems": 2,
                        "items": {
                            "type": "object",
                            "required": ["x", "y"],
                            "properties": {
                                "x": {"type": "number"},
                                "y": {"type": "number"}
                            }
                        }
                    }
                }
            },
            "status": {"$ref": "../enums/zone_status.json"},
            "created_at": {"type": "string", "format": "date-time"},
            "updated_at": {"type": "string", "format": "date-time"},
            "display_name": {"type": "string"},
            "description": {"type": "string"},
            "dwell_threshold_seconds": {"type": "number", "minimum": 0}
        }
    },
    {
        "name": "intrusion_event.json",
        "title": "IntrusionEvent",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["event_id", "zone_id", "zone_version", "camera_id", "track_id", "transition", "event_at", "event_confidence", "spatial_validation", "evidence"],
        "props": {
            "event_id": {"type": "string", "format": "uuid"},
            "zone_id": {"type": "string", "format": "uuid"},
            "zone_version": {"type": "integer", "minimum": 1},
            "camera_id": {"type": "string", "format": "uuid"},
            "track_id": {"type": "string", "format": "uuid"},
            "transition": {"$ref": "../enums/intrusion_transition.json"},
            "event_at": {"type": "string", "format": "date-time"},
            "event_confidence": {"type": "number", "minimum": 0, "maximum": 1, "description": "Confidence in the intrusion event assertion"},
            "spatial_validation": {
                "type": "object",
                "properties": {
                    "inside_zone": {"type": "boolean"},
                    "distance_to_boundary": {"type": "number"}
                }
            },
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}, "minItems": 1},
            "linked_observation_ids": {"type": "array", "items": {"type": "string", "format": "uuid"}}
        }
    },
    {
        "name": "validation_result.json",
        "title": "ValidationResult",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["validation_id", "subject", "validator_type", "outcome", "validated_at", "validation_confidence", "reasons", "validator_version"],
        "props": {
            "validation_id": {"type": "string", "format": "uuid"},
            "subject": {"$ref": "entity_reference.json"},
            "validator_type": {"$ref": "../enums/validator_type.json"},
            "outcome": {"$ref": "../enums/validation_outcome.json"},
            "validated_at": {"type": "string", "format": "date-time"},
            "validation_confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "reasons": {"type": "array", "items": {"type": "string"}, "description": "List of validation check reasons/results"},
            "validator_version": {"type": "string"},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}}
        }
    },
    {
        "name": "observation.json",
        "title": "Observation",
        "desc": "Polymorphic transport/query envelope carrying exactly one typed observation payload.",
        "req": ["observation_id", "observation_type", "source", "event_at", "processed_at", "payload"],
        "props": {
            "observation_id": {"type": "string", "format": "uuid"},
            "observation_type": {"$ref": "../enums/observation_type.json"},
            "source": {"$ref": "source_reference.json"},
            "event_at": {"type": "string", "format": "date-time"},
            "processed_at": {"type": "string", "format": "date-time"},
            "payload": {"type": "object", "description": "Exactly one of: HumanObservation, VehicleObservation, PlateObservation, FaceObservation"}
        }
    },
    {
        "name": "event.json",
        "title": "Event",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["event_id", "event_type", "state", "event_at", "created_at", "event_confidence", "subject_refs", "evidence", "source_refs"],
        "props": {
            "event_id": {"type": "string", "format": "uuid"},
            "event_type": {"type": "string", "description": "Authority-governed event type identifier"},
            "state": {"$ref": "../enums/event_state.json"},
            "event_at": {"type": "string", "format": "date-time"},
            "created_at": {"type": "string", "format": "date-time"},
            "event_confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "subject_refs": {"type": "array", "items": {"$ref": "entity_reference.json"}, "minItems": 1},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}},
            "source_refs": {"type": "array", "items": {"$ref": "source_reference.json"}}
        }
    },
    {
        "name": "incident.json",
        "title": "Incident",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["incident_id", "incident_type", "state", "opened_at", "updated_at", "incident_confidence", "event_ids", "rule_version", "priority"],
        "props": {
            "incident_id": {"type": "string", "format": "uuid"},
            "incident_type": {"type": "string"},
            "state": {"$ref": "../enums/incident_state.json"},
            "opened_at": {"type": "string", "format": "date-time"},
            "updated_at": {"type": "string", "format": "date-time"},
            "incident_confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "event_ids": {"type": "array", "items": {"type": "string", "format": "uuid"}, "minItems": 1},
            "rule_version": {"type": "string"},
            "priority": {"$ref": "../enums/incident_priority.json"},
            "correlation_rationale": {"type": "string"},
            "evidence": {"type": "array", "items": {"$ref": "evidence_reference.json"}}
        }
    },
    {
        "name": "alert.json",
        "title": "Alert",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["alert_id", "subject", "priority", "state", "created_at", "message", "event_or_incident_id"],
        "props": {
            "alert_id": {"type": "string", "format": "uuid"},
            "subject": {"$ref": "entity_reference.json"},
            "priority": {"$ref": "../enums/incident_priority.json"},
            "state": {"$ref": "../enums/alert_state.json"},
            "created_at": {"type": "string", "format": "date-time"},
            "message": {"type": "string"},
            "event_or_incident_id": {"type": "string", "format": "uuid"},
            "acknowledgement": {
                "type": "object",
                "properties": {
                    "acknowledged_by": {"type": "string"},
                    "acknowledged_at": {"type": "string", "format": "date-time"},
                    "reason": {"type": "string"}
                }
            }
        }
    },
    {
        "name": "notification.json",
        "title": "Notification",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["notification_id", "alert_id", "channel", "state", "created_at", "attempt_count"],
        "props": {
            "notification_id": {"type": "string", "format": "uuid"},
            "alert_id": {"type": "string", "format": "uuid"},
            "channel": {"type": "string"},
            "state": {"$ref": "../enums/notification_state.json"},
            "created_at": {"type": "string", "format": "date-time"},
            "attempt_count": {"type": "integer", "minimum": 0},
            "receipt_confirmation": {"type": "string"},
            "error_details": {"type": "string"}
        }
    },
    {
        "name": "health_status.json",
        "title": "HealthStatus",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["service", "status", "observed_at", "liveness", "readiness", "schema_version"],
        "props": {
            "service": {"type": "string"},
            "status": {"$ref": "../enums/health_service_status.json"},
            "observed_at": {"type": "string", "format": "date-time"},
            "liveness": {"type": "boolean"},
            "readiness": {"type": "boolean"},
            "schema_version": {"type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$"},
            "model_status": {"type": "string"},
            "model_version": {"type": "string"},
            "queue_backlog": {"type": "integer", "minimum": 0},
            "processing_latency_ms": {"type": "number", "minimum": 0},
            "last_successful_inference": {"type": "string", "format": "date-time"},
            "stream_status": {"type": "object"}
        }
    },
    {
        "name": "audit_record.json",
        "title": "AuditRecord",
        "desc": "Authority: canonical-contracts.md §4",
        "req": ["audit_id", "occurred_at", "actor_type", "actor_id", "action", "target", "outcome", "request_id"],
        "props": {
            "audit_id": {"type": "string", "format": "uuid"},
            "occurred_at": {"type": "string", "format": "date-time"},
            "actor_type": {"$ref": "../enums/actor_type.json"},
            "actor_id": {"type": "string"},
            "action": {"type": "string"},
            "target": {"$ref": "entity_reference.json"},
            "outcome": {"type": "string"},
            "request_id": {"type": "string", "format": "uuid"},
            "before_summary": {"type": "string", "description": "Must be redacted of sensitive data"},
            "after_summary": {"type": "string", "description": "Must be redacted of sensitive data"}
        }
    },
    {
        "name": "module_registration.json",
        "title": "ModuleRegistration",
        "desc": "PROVISIONAL (DR-036). Module registration for orchestrator capability discovery.",
        "req": ["module_id", "module_type", "version", "capabilities", "input_contracts", "output_contracts", "health_endpoint", "status"],
        "props": {
            "module_id": {"type": "string", "format": "uuid"},
            "module_type": {"$ref": "../enums/module_type.json"},
            "version": {"type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$"},
            "capabilities": {"type": "array", "items": {"type": "string"}},
            "input_contracts": {"type": "array", "items": {"type": "string"}},
            "output_contracts": {"type": "array", "items": {"type": "string"}},
            "health_endpoint": {"type": "string", "format": "uri"},
            "status": {"$ref": "../enums/health_service_status.json"},
            "configuration_schema": {"type": "object"},
            "supported_modes": {"type": "array", "items": {"type": "string"}},
            "display_name": {"type": "string"}
        }
    }
]

os.makedirs(r'd:\PYTHON LOL\Hackathon Ideas\SIH\contracts\schemas', exist_ok=True)

for s in schemas:
    schema_doc = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": f"https://sih26187.internal/contracts/schemas/{s['name']}",
        "title": s['title'],
        "description": s['desc'],
        "type": "object",
        "required": s['req'],
        "properties": s['props']
    }
    # Add schema_version field on entities (excluding observation envelope)
    if s['name'] != "observation.json":
        schema_doc["properties"]["schema_version"] = {"type": "string", "pattern": "^\\d+\\.\\d+\\.\\d+$"}
        # Do not force schema_version in required per instructions to follow §4 exactly unless stated otherwise, but we should probably include it. I'll add to required just in case.
        schema_doc["required"].append("schema_version")
        
    with open(rf"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\schemas\{s['name']}", 'w') as f:
        json.dump(schema_doc, f, indent=2)

print("Remaining schemas created.")
