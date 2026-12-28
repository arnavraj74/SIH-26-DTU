from datetime import datetime
from typing import Any, Optional
from sqlalchemy import JSON as SQLAlchemyJSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Camera(Base):
    __tablename__ = 'cameras'
    camera_id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    location_id: Mapped[str]
    status: Mapped[str]
    resolution: Mapped[dict[str, Any]] = mapped_column(type_=SQLAlchemyJSON)
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]

class Stream(Base):
    __tablename__ = 'streams'
    stream_id: Mapped[str] = mapped_column(primary_key=True)
    camera_id: Mapped[str]
    source_type: Mapped[str]
    source_uri: Mapped[str]
    status: Mapped[str]
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]

class Track(Base):
    __tablename__ = 'tracks'
    track_id: Mapped[str] = mapped_column(primary_key=True)
    camera_id: Mapped[str]
    entity_kind: Mapped[str]
    status: Mapped[str]
    first_seen: Mapped[datetime]
    last_seen: Mapped[datetime]

class Observation(Base):
    __tablename__ = 'observations'
    observation_id: Mapped[str] = mapped_column(primary_key=True)
    observation_type: Mapped[str]
    camera_id: Mapped[str]
    stream_id: Mapped[str]
    frame_id: Mapped[str]
    track_id: Mapped[Optional[str]]
    observed_at: Mapped[datetime]
    confidence: Mapped[float]
    evidence: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(type_=SQLAlchemyJSON)
    specific_data: Mapped[Optional[dict[str, Any]]] = mapped_column(type_=SQLAlchemyJSON)

class Event(Base):
    __tablename__ = 'events'
    event_id: Mapped[str] = mapped_column(primary_key=True)
    event_type: Mapped[str]
    state: Mapped[str]
    event_at: Mapped[datetime]
    published_at: Mapped[datetime]
    source: Mapped[dict[str, Any]] = mapped_column(type_=SQLAlchemyJSON)
    spatial_context: Mapped[Optional[dict[str, Any]]] = mapped_column(type_=SQLAlchemyJSON)
    evidence: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(type_=SQLAlchemyJSON)

class Incident(Base):
    __tablename__ = 'incidents'
    incident_id: Mapped[str] = mapped_column(primary_key=True)
    incident_type: Mapped[str]
    state: Mapped[str]
    priority: Mapped[str]
    incident_confidence: Mapped[float]
    opened_at: Mapped[datetime]
    updated_at: Mapped[datetime]
    event_ids: Mapped[list[str]] = mapped_column(type_=SQLAlchemyJSON)
    evidence: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(type_=SQLAlchemyJSON)
    correlation_rationale: Mapped[Optional[str]]

class Alert(Base):
    __tablename__ = 'alerts'
    alert_id: Mapped[str] = mapped_column(primary_key=True)
    state: Mapped[str]
    priority: Mapped[str]
    event_or_incident_id: Mapped[str]
    created_at: Mapped[datetime]
    message: Mapped[str]
    acknowledgement: Mapped[Optional[dict[str, Any]]] = mapped_column(type_=SQLAlchemyJSON)

class Notification(Base):
    __tablename__ = 'notifications'
    notification_id: Mapped[str] = mapped_column(primary_key=True)
    alert_id: Mapped[str]
    target: Mapped[str]
    channel: Mapped[str]
    state: Mapped[str]
    created_at: Mapped[datetime]
    delivery: Mapped[dict[str, Any]] = mapped_column(type_=SQLAlchemyJSON)

class Zone(Base):
    __tablename__ = 'zones'
    zone_id: Mapped[str] = mapped_column(primary_key=True)
    zone_version: Mapped[int]
    camera_id: Mapped[str]
    name: Mapped[str]
    zone_type: Mapped[str]
    status: Mapped[str]
    geometry: Mapped[dict[str, Any]] = mapped_column(type_=SQLAlchemyJSON)
    created_at: Mapped[datetime]
    updated_at: Mapped[datetime]

class AuditRecord(Base):
    __tablename__ = 'audit_records'
    audit_id: Mapped[str] = mapped_column(primary_key=True)
    actor_type: Mapped[str]
    actor_id: Mapped[str]
    action: Mapped[str]
    target_entity: Mapped[str]
    target_id: Mapped[str]
    timestamp: Mapped[datetime]
    changes: Mapped[Optional[dict[str, Any]]] = mapped_column(type_=SQLAlchemyJSON)
    reason: Mapped[Optional[str]]

class ModuleRegistration(Base):
    __tablename__ = 'module_registrations'
    module_id: Mapped[str] = mapped_column(primary_key=True)
    module_type: Mapped[str]
    name: Mapped[str]
    version: Mapped[str]
    registered_at: Mapped[datetime]
    capabilities: Mapped[dict[str, Any]] = mapped_column(type_=SQLAlchemyJSON)
