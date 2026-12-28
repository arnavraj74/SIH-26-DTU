# Event-Response Service Sandbox

## Purpose
Alerting and notification dispatch

## Owner Role
Event Response

## Inputs
- Canonical JSON schema models

## Outputs
- Canonical JSON schema models

## Owned Contracts
Observation (Event/Response), Alert, Notification

## Consumed Contracts
- Canonical domain models as needed

## API Ownership
- See /docs/api-ownership.md

## Database Ownership
- Write access to Observation (Event/Response), Alert, Notification repository

## Forbidden Responsibilities
- Do not modify other service's tables directly
- Do not alter global schemas
- Do not bypass canonical interfaces

## Status
- Scaffolded (Phase 2A)
