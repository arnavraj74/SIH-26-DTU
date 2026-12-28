// @ts-nocheck
/**
 * Canonical types defining the boundary between Frontend and Backend.
 * Derived 1:1 from canonical JSON Schemas.
 */

// --- Enums ---
export type ActorType = 'user' | 'service' | 'system';
export type AlertState = 'new' | 'delivered' | 'delivery_failed' | 'acknowledged' | 'closed';
export type CameraStatus = 'registered' | 'online' | 'degraded' | 'offline' | 'retired';
export type CoordinateSpace = 'pixel_frame' | 'normalized_frame' | 'geographic';
export type EnhancementStatus = 'not_attempted' | 'applied' | 'not_needed' | 'failed';
export type EntityType = 'camera' | 'stream' | 'frame' | 'track' | 'observation' | 'event' | 'incident' | 'alert' | 'zone' | 'identity';
export type EventState = 'observed' | 'validated' | 'rejected' | 'superseded';
export type EvidenceType = 'frame' | 'frame_range' | 'video_segment' | 'image_crop' | 'metadata' | 'detection_region';
export type HealthServiceStatus = 'healthy' | 'degraded' | 'unhealthy' | 'unknown';
export type IdentityState = 'no_candidate' | 'candidate' | 'verified' | 'rejected' | 'unavailable';
export type IncidentPriority = 'low' | 'medium' | 'high' | 'critical';
export type IncidentState = 'open' | 'investigating' | 'escalated' | 'resolved' | 'dismissed';
export type IntrusionTransition = 'entered' | 'exited' | 'crossed' | 'dwell_exceeded';
export type LightingCondition = 'day' | 'night' | 'dawn_dusk' | 'unknown';
export type ModuleType = 'preprocessing' | 'human_analytics' | 'vehicle_analytics' | 'identity_analytics' | 'intrusion_analytics' | 'validation' | 'event_intelligence' | 'event_response';
export type NotificationState = 'pending' | 'sent' | 'failed' | 'suppressed';
export type ObservationType = 'human' | 'vehicle' | 'plate' | 'face';
export type StreamSourceType = 'rtsp' | 'ip_camera' | 'recorded' | 'simulated';
export type StreamStatus = 'active' | 'paused' | 'disconnected' | 'error' | 'retired';
export type TrackEntityKind = 'human' | 'vehicle';
export type TrackStatus = 'active' | 'ended' | 'lost';
export type ValidationOutcome = 'accepted' | 'rejected' | 'inconclusive' | 'unavailable';
export type ValidatorType = 'human' | 'vehicle_anpr' | 'identity' | 'intrusion';
export type VehicleClass = 'car' | 'motorcycle' | 'bus' | 'truck' | 'van' | 'other' | 'unknown';
export type ZoneStatus = 'active' | 'inactive' | 'retired';
export type ZoneType = 'area' | 'fence' | 'line';

// --- Reusable Structures ---
export interface BoundingBox {
  x_min: number;
  y_min: number;
  x_max: number;
  y_max: number;
  coordinate_space: CoordinateSpace;
}

export interface EvidenceReference {
  evidence_id: string;
  evidence_type: EvidenceType;
  uri: string;
  captured_at: string;
  access_scope: string;
  checksum?: string;
  start_time?: string;
  end_time?: string;
  region?: BoundingBox;
}

export interface SourceReference {
  camera_id: string;
  stream_id: string;
  frame_id: string;
}

export interface EntityReference {
  entity_type: EntityType;
  entity_id: string;
}

export interface ModelProvenance {
  model_name: string;
  model_version: string;
  inference_version: string;
  configuration_version?: string;
}

export interface ErrorResponse {
  error_code: string;
  message: string;
  details: Record<string, unknown>;
  request_id: string;
  timestamp: string;
  service: string;
  schema_version: string;
  retryable: boolean;
}

export interface Point {
  x: number;
  y: number;
}

export interface Geometry {
  type: 'polygon' | 'polyline';
  points: Point[];
}

// --- Domain Entities ---
export interface Camera {
  camera_id: string;
  display_name: string;
  status: CameraStatus;
  created_at: string;
  updated_at: string;
  schema_version?: string;
  location?: { type?: string; coordinates?: number[] };
  capabilities?: string[];
  active_stream_id?: string;
}

export interface Stream {
  stream_id: string;
  camera_id: string;
  source_type: StreamSourceType;
  status: StreamStatus;
  created_at: string;
  updated_at: string;
  schema_version?: string;
  sampling_config_version?: string;
}

export interface FrameContext {
  frame_id: string;
  camera_id: string;
  stream_id: string;
  event_at: string;
  ingested_at: string;
  frame_width: number;
  frame_height: number;
  orientation_degrees: 0 | 90 | 180 | 270;
  evidence: EvidenceReference[];
  schema_version?: string;
  frame_sequence?: number;
  sampling_config_version?: string;
}

export interface QualityContext {
  frame_id: string;
  quality_score: number;
  lighting_condition: LightingCondition;
  enhancement_status: EnhancementStatus;
  assessed_at: string;
  schema_version?: string;
  brightness?: number;
  contrast?: number;
  blur?: number;
  noise?: number;
  visibility?: number;
  fog_haze?: number;
  weather_classification?: string;
  resolution_adequate?: boolean;
  reasons?: string[];
}

export interface Track {
  track_id: string;
  camera_id: string;
  stream_id: string;
  entity_kind: TrackEntityKind;
  started_at: string;
  last_seen_at: string;
  status: TrackStatus;
  schema_version?: string;
  termination_reason?: string;
}

export interface HumanObservation {
  observation_id: string;
  track_id: string;
  source: SourceReference;
  event_at: string;
  processed_at: string;
  bounding_box: BoundingBox;
  model_confidence: number;
  model: ModelProvenance;
  quality_context_ref: string;
  evidence: EvidenceReference[];
  schema_version?: string;
  attributes?: Record<string, unknown>;
}

export interface VehicleObservation {
  observation_id: string;
  track_id: string;
  source: SourceReference;
  event_at: string;
  processed_at: string;
  bounding_box: BoundingBox;
  model_confidence: number;
  model: ModelProvenance;
  quality_context_ref: string;
  evidence: EvidenceReference[];
  vehicle_class: VehicleClass;
  color?: string;
  schema_version?: string;
}

export interface PlateObservation {
  observation_id: string;
  vehicle_observation_id: string;
  track_id: string;
  source: SourceReference;
  event_at: string;
  processed_at: string;
  bounding_box: BoundingBox;
  plate_detection_confidence: number;
  ocr_confidence: number;
  plate_text: string | null;
  model: ModelProvenance;
  evidence: EvidenceReference[];
  schema_version?: string;
}

export interface FaceObservation {
  observation_id: string;
  human_observation_id: string;
  track_id: string;
  source: SourceReference;
  event_at: string;
  processed_at: string;
  bounding_box: BoundingBox;
  face_quality_score: number;
  model_confidence: number;
  model: ModelProvenance;
  evidence: EvidenceReference[];
  schema_version: string;
}

export interface IdentityMatch {
  identity_match_id: string;
  face_observation_id: string;
  identity_state: IdentityState;
  evaluated_at: string;
  identity_model: ModelProvenance;
  evidence: EvidenceReference[];
  identity_id?: string;
  identity_confidence?: number;
  verification_method?: string;
  verified_at?: string;
  verified_by?: string;
  schema_version: string;
}

export interface Zone {
  zone_id: string;
  camera_id: string;
  zone_version: number;
  zone_type: ZoneType;
  coordinate_space: CoordinateSpace;
  geometry: Geometry;
  status: ZoneStatus;
  created_at: string;
  updated_at: string;
  display_name?: string;
  description?: string;
  dwell_threshold_seconds?: number;
  schema_version: string;
}

export interface IntrusionEvent {
  event_id: string;
  zone_id: string;
  zone_version: number;
  camera_id: string;
  track_id: string;
  transition: IntrusionTransition;
  event_at: string;
  event_confidence: number;
  spatial_validation: { inside_zone?: boolean; distance_to_boundary?: number };
  evidence: EvidenceReference[];
  linked_observation_ids?: string[];
  schema_version: string;
}

export interface ValidationResult {
  validation_id: string;
  subject: EntityReference;
  validator_type: ValidatorType;
  outcome: ValidationOutcome;
  validated_at: string;
  validation_confidence: number;
  reasons: string[];
  validator_version: string;
  evidence?: EvidenceReference[];
  schema_version: string;
}

export interface Observation {
  observation_id: string;
  observation_type: ObservationType;
  source: SourceReference;
  event_at: string;
  processed_at: string;
  payload: Record<string, unknown>;
}

export interface Event {
  event_id: string;
  event_type: string;
  state: EventState;
  event_at: string;
  created_at: string;
  event_confidence: number;
  subject_refs: EntityReference[];
  evidence: EvidenceReference[];
  source_refs: SourceReference[];
  schema_version: string;
}

export interface Incident {
  incident_id: string;
  incident_type: string;
  state: IncidentState;
  opened_at: string;
  updated_at: string;
  incident_confidence: number;
  event_ids: string[];
  rule_version: string;
  priority: IncidentPriority;
  correlation_rationale?: string;
  evidence?: EvidenceReference[];
  schema_version: string;
}

export interface Alert {
  alert_id: string;
  subject: EntityReference;
  priority: IncidentPriority;
  state: AlertState;
  created_at: string;
  message: string;
  event_or_incident_id: string;
  acknowledgement?: { acknowledged_by?: string; acknowledged_at?: string; reason?: string };
  schema_version: string;
}

export interface Notification {
  notification_id: string;
  alert_id: string;
  channel: string;
  state: NotificationState;
  created_at: string;
  attempt_count: number;
  receipt_confirmation?: Record<string, unknown>;
  error_details?: string;
  schema_version: string;
}

export interface HealthStatus {
  service: string;
  status: HealthServiceStatus;
  observed_at: string;
  liveness: boolean;
  readiness: boolean;
  schema_version: string;
  model_status?: string;
  model_version?: string;
  queue_backlog?: number;
  processing_latency_ms?: number;
  last_successful_inference?: string;
  stream_status?: string;
}

export interface MessageEnvelope {
  schema_version: string;
  message_id: string;
  request_id: string;
  producer: string;
  published_at: string;
  payload: unknown;
}

export interface AuditRecord {
  audit_id: string;
  occurred_at: string;
  actor_type: ActorType;
  actor_id: string;
  action: string;
  target: EntityReference;
  outcome: string;
  request_id: string;
  before_summary?: string;
  after_summary?: string;
  schema_version: string;
}

export interface ModuleRegistration {
  module_id: string;
  module_type: ModuleType;
  version: string;
  capabilities: string[];
  input_contracts: string[];
  output_contracts: string[];
  health_endpoint: string;
  status: HealthServiceStatus;
  configuration_schema?: Record<string, unknown>;
  supported_modes?: string[];
  display_name?: string;
  schema_version: string;
}

// --- VideoPlayerState (frontend-local, NOT a backend entity) ---
/**
 * State representing video playback. Completely separate from surveillance intelligence state.
 */
export interface VideoPlayerState {
  source: string | null;
  availability: 'available' | 'unavailable' | 'connecting' | 'error';
  playbackState: 'playing' | 'paused' | 'buffering' | 'stopped';
  currentPosition: number | null; // seconds from stream start, null if unavailable
  liveEdgePosition: number | null; // seconds, null if unavailable
  behindLiveOffset: number | null; // seconds behind live, null if unavailable (NEVER fabricated)
  bufferedPosition: number | null;
  error: string | null;
}
