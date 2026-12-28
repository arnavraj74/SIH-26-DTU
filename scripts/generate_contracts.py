import json
import os
import glob
import re

enums_dir = 'contracts/enums'
models_dir = 'shared/src/sih/shared/models'
enums_out = 'shared/src/sih/shared/enums.py'

enum_files = glob.glob(f'{enums_dir}/*.json')
enum_code = ["from enum import StrEnum\n"]

enum_names = []
for f in enum_files:
    with open(f, 'r') as file:
        data = json.load(file)
        name = data.get('title')
        if not name:
            name = os.path.basename(f).replace('.json', '').title().replace('_', '')
        enum_names.append(name)
        enum_code.append(f"class {name}(StrEnum):")
        for val in data.get('enum', []):
            enum_code.append(f"    {val} = '{val}'")
        enum_code.append("\n")

with open(enums_out, 'w') as f:
    f.write("\n".join(enum_code))

print("Created enums.py with:", enum_names)

# Now fix models
model_files = glob.glob(f'{models_dir}/*.py')
for mf in model_files:
    if os.path.basename(mf) == '__init__.py': continue
    with open(mf, 'r') as file:
        content = file.read()
    
    # Remove inline StrEnum definitions
    content = re.sub(r'class \w+\(StrEnum\):\n(?:    \w+ = \'.*?\'\n)+\n?', '', content)
    
    # Add import from enums
    import_stmt = f"from sih.shared.enums import {', '.join(enum_names)}"
    if "from enum import StrEnum" in content:
        content = content.replace("from enum import StrEnum", import_stmt)
    else:
        # insert it after imports
        content = content.replace("from __future__ import annotations", f"from __future__ import annotations\n{import_stmt}")
    
    # Replace references like `alert.IncidentPriority` with just `IncidentPriority`
    for name in enum_names:
        content = re.sub(r'\w+\.' + name + r'\b', name, content)

    with open(mf, 'w') as file:
        file.write(content)
print("Fixed models to use shared enums.")
