import os, glob, re
for f in glob.glob('src/**/*.tsx', recursive=True) + glob.glob('src/**/*.ts', recursive=True):
    with open(f, 'r') as file:
        content = file.read()
    # fix default exports to named exports
    content = re.sub(r'export default function (\w+)', r'export function \1', content)
    content = re.sub(r'export default (\w+);?', '', content)
    # fix imports to use named imports for components
    content = re.sub(r'import\s+([A-Z]\w+)\s+from\s+[\'"]([.\/]+(components|pages|ui)[^\'"]*)[\'"]', r'import { \1 } from \'\2\'', content)
    # fix property ids
    content = re.sub(r'\balert\.id\b', 'alert.alert_id', content)
    content = re.sub(r'\bcamera\.id\b', 'camera.camera_id', content)
    content = re.sub(r'\bincident\.id\b', 'incident.incident_id', content)
    content = re.sub(r'\bnotification\.id\b', 'notification.notification_id', content)
    content = re.sub(r'\bzone\.id\b', 'zone.zone_id', content)
    content = re.sub(r'\bo\.id\b', 'o.observation_id', content)
    content = re.sub(r'\bevent\.id\b', 'event.event_id', content)
    content = re.sub(r'\ba\.id\b', 'a.alert_id', content)
    content = re.sub(r'\bn\.id\b', 'n.notification_id', content)
    content = content.replace('last_inference_at', 'last_successful_inference')
    content = content.replace('api.get(\'/api/v1/health\')', 'api.getHealth()')
    content = content.replace('api.get(\'/api/v1/notifications\')', 'api.getNotifications()')
    content = content.replace('api.get(\'/api/v1/zones\')', 'api.getZones()')
    content = content.replace('addNotifications(newAlerts)', 'addAlerts(newAlerts)')
    content = content.replace('a.state === \'active\'', 'a.state === \'new\'')
    content = content.replace('AnalyticsEvent', 'Event')
    with open(f, 'w') as file:
        file.write(content)
