import re
with open('src/components/OverlayCanvas.tsx', 'r') as f:
    content = f.read()

# Just remove all export interfaces before interface OverlayCanvasProps
content = re.sub(r'(?s)export interface BoundingBox.*?interface OverlayCanvasProps', 'interface OverlayCanvasProps', content)
content = re.sub(r'import \{ useOverlayStore \}', 'import { useOverlayStore } from \'../stores/overlayStore\';\\nimport { HumanObservation, VehicleObservation, Zone } from \'../api/types\';', content)
content = re.sub(r'(?s)export \[\];.*?interface OverlayCanvasProps', 'interface OverlayCanvasProps', content)

with open('src/components/OverlayCanvas.tsx', 'w') as f:
    f.write(content)
