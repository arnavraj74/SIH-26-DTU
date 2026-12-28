import json
import os

contracts_dir = r"d:\PYTHON LOL\Hackathon Ideas\SIH\contracts\schemas"
for file in os.listdir(contracts_dir):
    if not file.endswith('.json'): continue
    filepath = os.path.join(contracts_dir, file)
    with open(filepath, 'r') as f:
        schema = json.load(f)
        
    if "required" in schema:
        # Remove duplicates while preserving order
        seen = set()
        new_req = []
        for x in schema["required"]:
            if x not in seen:
                new_req.append(x)
                seen.add(x)
        schema["required"] = new_req
        
    with open(filepath, 'w') as f:
        json.dump(schema, f, indent=2)
print("Deduplicated required arrays.")
