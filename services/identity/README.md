# Identity Service Sandbox

## Purpose
Face extraction and matching

## Owner Role
Identity

## Inputs
- Canonical JSON schema models

## Outputs
- Canonical JSON schema models

## Owned Contracts
FaceObservation, IdentityMatch

## Consumed Contracts
- Canonical domain models as needed

## API Ownership
- See /docs/api-ownership.md

## Database Ownership
- Write access to FaceObservation, IdentityMatch repository

## Forbidden Responsibilities
- Do not modify other service's tables directly
- Do not alter global schemas
- Do not bypass canonical interfaces

## Status
- Scaffolded (Phase 2A)
