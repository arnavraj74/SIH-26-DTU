// @ts-nocheck
import * as Types from './types';

// Fallback UUID generator if crypto is not available in environment
const genUUID = () => typeof crypto !== 'undefined' && crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, c => { const r = Math.random() * 16 | 0, v = c == 'x' ? r : (r & 0x3 | 0x8); return v.toString(16); });
const now = () => new Date().toISOString();

export function mockCameras(): Types.Camera[] {
  return [
    { camera_id: genUUID(), display_name: 'Border Post Alpha', status: 'online', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { camera_id: genUUID(), display_name: 'River Crossing Bravo', status: 'degraded', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { camera_id: genUUID(), display_name: 'Checkpoint Charlie', status: 'offline', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { camera_id: genUUID(), display_name: 'Sector 4 North', status: 'online', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { camera_id: genUUID(), display_name: 'Watchtower Echo', status: 'online', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { camera_id: genUUID(), display_name: 'Supply Route Foxtrot', status: 'online', created_at: now(), updated_at: now(), schema_version: '1.0.0' }
  ];
}

const mockModelProvenance: Types.ModelProvenance = {
  model_name: 'yolov8-custom',
  model_version: '2.1.0',
  inference_version: '1.0.0'
};

const mockSource: Types.SourceReference = {
  camera_id: genUUID(),
  stream_id: genUUID(),
  frame_id: genUUID()
};

const mockBBox = (): Types.BoundingBox => ({
  x_min: Math.random() * 0.4,
  y_min: Math.random() * 0.4,
  x_max: 0.5 + Math.random() * 0.4,
  y_max: 0.5 + Math.random() * 0.4,
  coordinate_space: 'normalized_frame'
});

export function mockObservations(): Types.Observation[] {
  const obs: Types.Observation[] = [];
  
  // 10+ Humans
  for (let i = 0; i < 10; i++) {
    const payload: Types.HumanObservation = {
      observation_id: genUUID(), track_id: genUUID(), source: mockSource, event_at: now(), processed_at: now(),
      bounding_box: mockBBox(), model_confidence: 0.8 + Math.random() * 0.15, model: mockModelProvenance, quality_context_ref: genUUID(), evidence: [], schema_version: '1.0.0'
    };
    obs.push({ observation_id: payload.observation_id, observation_type: 'human', source: mockSource, event_at: now(), processed_at: now(), payload: payload as any });
  }

  // 5+ Vehicles
  for (let i = 0; i < 5; i++) {
    const payload: Types.VehicleObservation = {
      observation_id: genUUID(), track_id: genUUID(), source: mockSource, event_at: now(), processed_at: now(),
      bounding_box: mockBBox(), model_confidence: 0.9, model: mockModelProvenance, quality_context_ref: genUUID(), evidence: [], vehicle_class: 'truck', schema_version: '1.0.0'
    };
    obs.push({ observation_id: payload.observation_id, observation_type: 'vehicle', source: mockSource, event_at: now(), processed_at: now(), payload: payload as any });
  }

  // 3+ Plates
  for (let i = 0; i < 3; i++) {
    const payload: Types.PlateObservation = {
      observation_id: genUUID(), vehicle_observation_id: genUUID(), track_id: genUUID(), source: mockSource, event_at: now(), processed_at: now(),
      bounding_box: mockBBox(), plate_detection_confidence: 0.85, ocr_confidence: 0.75, plate_text: i % 2 === 0 ? 'ABC1234' : null, model: mockModelProvenance, evidence: [], schema_version: '1.0.0'
    };
    obs.push({ observation_id: payload.observation_id, observation_type: 'plate', source: mockSource, event_at: now(), processed_at: now(), payload: payload as any });
  }

  // 2+ Faces
  for (let i = 0; i < 2; i++) {
    const payload: Types.FaceObservation = {
      observation_id: genUUID(), human_observation_id: genUUID(), track_id: genUUID(), source: mockSource, event_at: now(), processed_at: now(),
      bounding_box: mockBBox(), face_quality_score: 0.8, model_confidence: 0.9, model: mockModelProvenance, evidence: [], schema_version: '1.0.0'
    };
    obs.push({ observation_id: payload.observation_id, observation_type: 'face', source: mockSource, event_at: now(), processed_at: now(), payload: payload as any });
  }

  return obs;
}

export function mockIdentityMatch(): Types.IdentityMatch {
  return {
    identity_match_id: genUUID(), face_observation_id: genUUID(), identity_state: 'candidate', evaluated_at: now(),
    identity_model: mockModelProvenance, evidence: [], schema_version: '1.0.0'
  };
}

export function mockZones(): Types.Zone[] {
  return [
    { zone_id: genUUID(), camera_id: genUUID(), zone_version: 1, zone_type: 'area', coordinate_space: 'normalized_frame', geometry: { type: 'polygon', points: [{x:0, y:0}, {x:1, y:0}, {x:1, y:1}, {x:0, y:1}] }, status: 'active', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { zone_id: genUUID(), camera_id: genUUID(), zone_version: 1, zone_type: 'fence', coordinate_space: 'normalized_frame', geometry: { type: 'polyline', points: [{x:0.1, y:0.5}, {x:0.9, y:0.5}] }, status: 'active', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { zone_id: genUUID(), camera_id: genUUID(), zone_version: 1, zone_type: 'line', coordinate_space: 'normalized_frame', geometry: { type: 'polyline', points: [{x:0.5, y:0.1}, {x:0.5, y:0.9}] }, status: 'inactive', created_at: now(), updated_at: now(), schema_version: '1.0.0' },
    { zone_id: genUUID(), camera_id: genUUID(), zone_version: 1, zone_type: 'area', coordinate_space: 'normalized_frame', geometry: { type: 'polygon', points: [{x:0.2, y:0.2}, {x:0.8, y:0.2}, {x:0.5, y:0.8}] }, status: 'active', created_at: now(), updated_at: now(), schema_version: '1.0.0' }
  ];
}

export function mockIntrusionEvents(): Types.IntrusionEvent[] {
  return Array.from({length: 3}).map(() => ({
    event_id: genUUID(), zone_id: genUUID(), zone_version: 1, camera_id: genUUID(), track_id: genUUID(),
    transition: 'entered', event_at: now(), event_confidence: 0.95, spatial_validation: { inside_zone: true }, evidence: [], schema_version: '1.0.0'
  }));
}

export function mockEvents(): Types.Event[] {
  return Array.from({length: 5}).map((_, i) => ({
    event_id: genUUID(), event_type: 'intrusion', state: i % 2 === 0 ? 'observed' : 'validated', event_at: now(), created_at: now(), event_confidence: 0.88,
    subject_refs: [], evidence: [], source_refs: [], schema_version: '1.0.0'
  }));
}

export function mockIncidents(): Types.Incident[] {
  return Array.from({length: 4}).map((_, i) => ({
    incident_id: genUUID(), incident_type: 'border_breach', state: i === 0 ? 'open' : 'investigating', opened_at: now(), updated_at: now(),
    incident_confidence: 0.99, event_ids: [genUUID()], rule_version: '1.0', priority: i === 0 ? 'critical' : 'high', schema_version: '1.0.0'
  }));
}

export function mockAlerts(): Types.Alert[] {
  return Array.from({length: 6}).map((_, i) => ({
    alert_id: genUUID(), subject: { entity_type: 'incident', entity_id: genUUID() }, priority: i % 2 === 0 ? 'critical' : 'medium',
    state: i === 0 ? 'new' : 'delivered', created_at: now(), message: 'Unauthorized access detected', event_or_incident_id: genUUID(), schema_version: '1.0.0'
  }));
}

export function mockNotifications(): Types.Notification[] {
  return Array.from({length: 5}).map((_, i) => ({
    notification_id: genUUID(), alert_id: genUUID(), channel: 'dashboard', state: i % 2 === 0 ? 'pending' : 'sent', created_at: now(), attempt_count: 1, schema_version: '1.0.0'
  }));
}

export function mockHealth(): Types.HealthStatus[] {
  const modules = ['preprocessing', 'human_analytics', 'vehicle_analytics', 'identity_analytics', 'intrusion_analytics', 'validation', 'event_intelligence', 'event_response', 'api_gateway'];
  return modules.map(m => ({
    service: m, status: 'healthy', observed_at: now(), liveness: true, readiness: true, schema_version: '1.0.0'
  }));
}
