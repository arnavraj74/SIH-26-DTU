# SIH26187 Frontend Command Console

This is the React/TypeScript/Vite frontend for the Intelligent Video Analytics for Border Surveillance platform.

## Important Rule
> **The frontend is a consumer of canonical backend contracts and does not define backend semantics.**

The frontend communicates with the backend via the strictly governed `/contracts`. Do not bypass these contracts, and do not expect the frontend to invent intelligence that the backend does not provide.

## Features

### Available Now
* Command Console interface
* Alerts, Incidents, Events, Notifications, Zones, and Health pages
* Mock data layer based on canonical schemas
* API client
* Analytics-layer controls
* Video-player state model (isolated from intelligence)
* `VIDEO FEED NOT FOUND` fallback state
* Dark/light mode

### Not Yet Available
* Real CCTV streams
* Real AI observations
* Real model-generated alerts
* Operator feedback (👍/👎)
* Production event transport

## Media / Intelligence Separation
The Video Player is structurally and logically independent from Surveillance Intelligence. Pausing the video player changes ONLY the media playback state; it does not pause the backend intelligence stream, and backend events will continue to appear in real-time.

## Development

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Run integration tests
npm run test

# Build for production
npm run build
```
