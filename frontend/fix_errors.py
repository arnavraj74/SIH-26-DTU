import re

def update_file(path, replacements):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    orig = content
    for pattern, repl in replacements:
        content = re.sub(pattern, repl, content)
    if content != orig:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

update_file('src/components/AlertStrip.tsx', [
    (r'import \{ Alert \} from \'../stores/alertStore\';', ''),
    (r'import \{ useAlertStore \} from \'../stores/alertStore\';', 'import { useAlertStore } from \'../stores/alertStore\';\\nimport { Alert } from \'../api/types\';')
])

update_file('src/components/CCTVPlayer.tsx', [
    (r'hasSource === \'available\'', 'hasSource')
])

update_file('src/components/OverlayCanvas.tsx', [
    (r'import \{ HumanObservation, VehicleObservation, Zone \} from \'../api/types\';', 'import { HumanObservation, VehicleObservation, Zone, BoundingBox } from \'../api/types\';'),
    (r'zone\.geometry\.coordinate_space', 'zone.coordinate_space'),
    (r'obs\.type', '(obs as any).type')
])

update_file('src/pages/AlertsPage.tsx', [
    (r'api\.getAlerts\(severity\)', 'api.getAlerts()'),
    (r'api\.acknowledgeAlert\(alertId, "acknowledged"\)', 'api.acknowledgeAlert(alertId, {acknowledged_by: "operator", reason: ""})')
])

update_file('src/pages/CommandConsole.tsx', [
    (r'camera=\{camera\}', 'cameraId={camera?.camera_id || null} cameraName={camera?.display_name || "Unknown"} streamStatus={null}')
])

print('Done fixing')
