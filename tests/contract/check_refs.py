import json
import os
from jsonschema import Draft202012Validator, FormatChecker
import traceback
import sys

from test_schema_validation import REGISTRY

contracts_dir = r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\schemas"
for file in os.listdir(contracts_dir):
    if not file.endswith('.json'): continue
    with open(os.path.join(contracts_dir, file)) as f:
        schema = json.load(f)
    try:
        Draft202012Validator.check_schema(schema)
        # Check references are resolvable by trying to validate an empty object
        validator = Draft202012Validator(schema, registry=REGISTRY)
        list(validator.iter_errors({}))
    except Exception as e:
        print(f"Error in {file}: {e}")
        sys.exit(1)
print("All schemas valid and references resolved.")
