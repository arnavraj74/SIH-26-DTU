import json
import os
import pytest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
import referencing
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012

def build_registry():
    contracts_dir = Path(r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts")
    resources = []
    
    # Load all enums
    enums_dir = contracts_dir / "enums"
    for file in enums_dir.glob("*.json"):
        with open(file) as f:
            schema = json.load(f)
            resources.append((schema["$id"], Resource(contents=schema, specification=DRAFT202012)))
            
    # Load all schemas
    schemas_dir = contracts_dir / "schemas"
    for file in schemas_dir.glob("*.json"):
        with open(file) as f:
            schema = json.load(f)
            resources.append((schema["$id"], Resource(contents=schema, specification=DRAFT202012)))
            
    return Registry().with_resources(resources)

REGISTRY = build_registry()

def get_schema(schema_name):
    schema_path = Path(r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\schemas") / schema_name
    with open(schema_path) as f:
        return json.load(f)

def validate_fixture(schema_name, fixture_path, expect_valid=True):
    schema = get_schema(schema_name)
    with open(fixture_path) as f:
        instance = json.load(f)
        
    validator = Draft202012Validator(schema, registry=REGISTRY, format_checker=FormatChecker())
    errors = list(validator.iter_errors(instance))
    
    if expect_valid:
        assert len(errors) == 0, f"Expected valid, but got errors: {errors}"
    else:
        assert len(errors) > 0, "Expected invalid, but validation passed"

def test_camera_valid():
    validate_fixture("camera.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\valid\camera.json")

def test_camera_invalid():
    validate_fixture("camera.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\invalid\camera.json", expect_valid=False)

def test_stream_valid():
    validate_fixture("stream.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\valid\stream.json")

def test_track_valid():
    validate_fixture("track.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\valid\track.json")
    
def test_frame_valid():
    validate_fixture("frame_context.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\valid\frame_context.json")

def test_human_invalid_bbox():
    validate_fixture("human_observation.json", r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\examples\invalid\human_observation_bounding_box.json", expect_valid=False)
