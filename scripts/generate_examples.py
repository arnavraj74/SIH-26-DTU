import json
import os
from jsonschema import validate, Draft202012Validator, RefResolver, FormatChecker
import uuid
from datetime import datetime, timezone

def save_json(data, path):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)

valid_dir = r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\valid"
invalid_dir = r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\invalid"

t_now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
some_uuid = str(uuid.uuid4())

# Camera valid
camera_valid = {
    "schema_version": "1.0.0",
    "camera_id": some_uuid,
    "display_name": "Front Gate Camera",
    "status": "online",
    "created_at": t_now,
    "updated_at": t_now
}
save_json(camera_valid, os.path.join(valid_dir, "camera.json"))

# Camera invalid (wrong status enum)
camera_invalid = {
    "schema_version": "1.0.0",
    "camera_id": some_uuid,
    "display_name": "Front Gate Camera",
    "status": "broken", # invalid enum
    "created_at": t_now,
    "updated_at": t_now
}
save_json(camera_invalid, os.path.join(invalid_dir, "camera.json"))

# Stream valid
stream_valid = {
    "schema_version": "1.0.0",
    "stream_id": str(uuid.uuid4()),
    "camera_id": some_uuid,
    "source_type": "rtsp",
    "status": "active",
    "created_at": t_now,
    "updated_at": t_now
}
save_json(stream_valid, os.path.join(valid_dir, "stream.json"))

# Track valid
track_valid = {
    "schema_version": "1.0.0",
    "track_id": str(uuid.uuid4()),
    "camera_id": some_uuid,
    "stream_id": str(uuid.uuid4()),
    "entity_kind": "vehicle",
    "started_at": t_now,
    "last_seen_at": t_now,
    "status": "active"
}
save_json(track_valid, os.path.join(valid_dir, "track.json"))

# FrameContext valid
frame_valid = {
    "schema_version": "1.0.0",
    "frame_id": str(uuid.uuid4()),
    "camera_id": some_uuid,
    "stream_id": str(uuid.uuid4()),
    "event_at": t_now,
    "ingested_at": t_now,
    "frame_width": 1920,
    "frame_height": 1080,
    "orientation_degrees": 0,
    "evidence": [{
        "evidence_id": str(uuid.uuid4()),
        "evidence_type": "frame",
        "uri": "s3://bucket/path/to/frame.jpg",
        "captured_at": t_now,
        "access_scope": "internal"
    }]
}
save_json(frame_valid, os.path.join(valid_dir, "frame_context.json"))

# Bounding box invalid (w,h used instead of x_max, y_max)
human_invalid = {
    "schema_version": "1.0.0",
    "observation_id": str(uuid.uuid4()),
    "track_id": str(uuid.uuid4()),
    "source": {
        "camera_id": some_uuid,
        "stream_id": str(uuid.uuid4()),
        "frame_id": str(uuid.uuid4())
    },
    "event_at": t_now,
    "processed_at": t_now,
    "bounding_box": {
        "x": 10,
        "y": 10,
        "w": 100,
        "h": 100,
        "coordinate_space": "pixel_frame"
    },
    "model_confidence": 0.95,
    "model": {
        "model_name": "human-detector",
        "model_version": "1.0.0",
        "inference_version": "v1"
    },
    "quality_context_ref": str(uuid.uuid4()),
    "evidence": [{
        "evidence_id": str(uuid.uuid4()),
        "evidence_type": "image_crop",
        "uri": "s3://bucket/path",
        "captured_at": t_now,
        "access_scope": "internal"
    }]
}
save_json(human_invalid, os.path.join(invalid_dir, "human_observation_bounding_box.json"))

print("Examples created.")
