from enum import StrEnum

class ActorType(StrEnum):
    user = 'user'
    service = 'service'
    system = 'system'


class AlertState(StrEnum):
    new = 'new'
    delivered = 'delivered'
    delivery_failed = 'delivery_failed'
    acknowledged = 'acknowledged'
    closed = 'closed'


class CameraStatus(StrEnum):
    registered = 'registered'
    online = 'online'
    degraded = 'degraded'
    offline = 'offline'
    retired = 'retired'


class CoordinateSpace(StrEnum):
    pixel_frame = 'pixel_frame'
    normalized_frame = 'normalized_frame'
    geographic = 'geographic'


class EnhancementStatus(StrEnum):
    not_attempted = 'not_attempted'
    applied = 'applied'
    not_needed = 'not_needed'
    failed = 'failed'


class EntityType(StrEnum):
    camera = 'camera'
    stream = 'stream'
    frame = 'frame'
    track = 'track'
    observation = 'observation'
    event = 'event'
    incident = 'incident'
    alert = 'alert'
    zone = 'zone'
    identity = 'identity'


class EventState(StrEnum):
    observed = 'observed'
    validated = 'validated'
    rejected = 'rejected'
    superseded = 'superseded'


class EvidenceType(StrEnum):
    frame = 'frame'
    frame_range = 'frame_range'
    video_segment = 'video_segment'
    image_crop = 'image_crop'
    metadata = 'metadata'
    detection_region = 'detection_region'


class HealthServiceStatus(StrEnum):
    healthy = 'healthy'
    degraded = 'degraded'
    unhealthy = 'unhealthy'
    unknown = 'unknown'


class IdentityState(StrEnum):
    no_candidate = 'no_candidate'
    candidate = 'candidate'
    verified = 'verified'
    rejected = 'rejected'
    unavailable = 'unavailable'


class IncidentPriority(StrEnum):
    low = 'low'
    medium = 'medium'
    high = 'high'
    critical = 'critical'


class IncidentState(StrEnum):
    open = 'open'
    investigating = 'investigating'
    escalated = 'escalated'
    resolved = 'resolved'
    dismissed = 'dismissed'


class IntrusionTransition(StrEnum):
    entered = 'entered'
    exited = 'exited'
    crossed = 'crossed'
    dwell_exceeded = 'dwell_exceeded'


class LightingCondition(StrEnum):
    day = 'day'
    night = 'night'
    dawn_dusk = 'dawn_dusk'
    unknown = 'unknown'


class ModuleType(StrEnum):
    preprocessing = 'preprocessing'
    human_analytics = 'human_analytics'
    vehicle_analytics = 'vehicle_analytics'
    identity_analytics = 'identity_analytics'
    intrusion_analytics = 'intrusion_analytics'
    validation = 'validation'
    event_intelligence = 'event_intelligence'
    event_response = 'event_response'


class NotificationState(StrEnum):
    pending = 'pending'
    sent = 'sent'
    failed = 'failed'
    suppressed = 'suppressed'


class ObservationType(StrEnum):
    human = 'human'
    vehicle = 'vehicle'
    plate = 'plate'
    face = 'face'


class StreamSourceType(StrEnum):
    rtsp = 'rtsp'
    ip_camera = 'ip_camera'
    recorded = 'recorded'
    simulated = 'simulated'


class StreamStatus(StrEnum):
    active = 'active'
    paused = 'paused'
    disconnected = 'disconnected'
    error = 'error'
    retired = 'retired'


class TrackEntityKind(StrEnum):
    human = 'human'
    vehicle = 'vehicle'


class TrackStatus(StrEnum):
    active = 'active'
    ended = 'ended'
    lost = 'lost'


class ValidationOutcome(StrEnum):
    accepted = 'accepted'
    rejected = 'rejected'
    inconclusive = 'inconclusive'
    unavailable = 'unavailable'


class ValidatorType(StrEnum):
    human = 'human'
    vehicle_anpr = 'vehicle_anpr'
    identity = 'identity'
    intrusion = 'intrusion'


class VehicleClass(StrEnum):
    car = 'car'
    motorcycle = 'motorcycle'
    bus = 'bus'
    truck = 'truck'
    van = 'van'
    other = 'other'
    unknown = 'unknown'


class ZoneStatus(StrEnum):
    active = 'active'
    inactive = 'inactive'
    retired = 'retired'


class ZoneType(StrEnum):
    area = 'area'
    fence = 'fence'
    line = 'line'

