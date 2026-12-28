import os

sandboxes = {
    'orchestrator': {
        'owner': 'Platform',
        'purpose': 'Module registration and control routing',
        'owned': ['ModuleRegistration']
    },
    'preprocessing': {
        'owner': 'Preprocessing',
        'purpose': 'Frame selection and quality assessment',
        'owned': ['QualityContext']
    },
    'human': {
        'owner': 'Human Analytics',
        'purpose': 'Human detection and tracking',
        'owned': ['Track', 'HumanObservation']
    },
    'vehicle': {
        'owner': 'Vehicle/ANPR',
        'purpose': 'Vehicle detection and ANPR',
        'owned': ['Track', 'VehicleObservation', 'PlateObservation']
    },
    'identity': {
        'owner': 'Identity',
        'purpose': 'Face extraction and matching',
        'owned': ['FaceObservation', 'IdentityMatch']
    },
    'intrusion': {
        'owner': 'Intrusion',
        'purpose': 'Zone definition and spatial crossing rules',
        'owned': ['Zone', 'IntrusionEvent']
    },
    'validation': {
        'owner': 'Validation',
        'purpose': 'Rule-based validation of events',
        'owned': ['ValidationResult']
    },
    'event-intelligence': {
        'owner': 'Event Intelligence',
        'purpose': 'Correlation and incident generation',
        'owned': ['Event', 'Incident']
    },
    'event-response': {
        'owner': 'Event Response',
        'purpose': 'Alerting and notification dispatch',
        'owned': ['Observation (Event/Response)', 'Alert', 'Notification']
    }
}

for name, info in sandboxes.items():
    path = f"services/{name}/README.md"
    content = f"""# {name.title()} Service Sandbox

## Purpose
{info['purpose']}

## Owner Role
{info['owner']}

## Inputs
- Canonical JSON schema models

## Outputs
- Canonical JSON schema models

## Owned Contracts
{', '.join(info['owned'])}

## Consumed Contracts
- Canonical domain models as needed

## API Ownership
- See /docs/api-ownership.md

## Database Ownership
- Write access to {', '.join(info['owned'])} repository

## Forbidden Responsibilities
- Do not modify other service's tables directly
- Do not alter global schemas
- Do not bypass canonical interfaces

## Status
- Scaffolded (Phase 2A)
"""
    with open(path, 'w') as f:
        f.write(content)

    # Write pyproject.toml placeholder
    with open(f"services/{name}/pyproject.toml", 'w') as f:
        f.write(f'''[project]
name = "sih-service-{name}"
version = "0.1.0"
description = "{info['purpose']}"
dependencies = ["sih-shared"]
''')
    
    # Write mock skeleton
    mock_name = name.title().replace('-', '')
    with open(f"services/{name}/src/mock.py", 'w') as f:
        f.write(f'''# Deterministic contract-compliant mock
class Mock{mock_name}:
    def run(self):
        pass
''')
