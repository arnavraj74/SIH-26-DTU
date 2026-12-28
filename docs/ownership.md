# Module Ownership Matrix

The named owner is a role, intentionally assignable to any of the six teammates later. “Authority” means the Architecture / Contract Authority (ACA), initially the system architecture lead. Exactly one owner owns each shared provider/domain.

| Domain / contract / API | Owner | Consumers | Change authority |
|---|---|---|---|
| Canonical schemas, identifiers, event taxonomy, OpenAPI | ACA | all | ACA |
| Orchestration/control routing | Platform owner | ingestion, analytics | ACA + Platform owner |
| Camera/Stream/FrameContext | Platform/Ingestion owner | all analytics, UI | ACA + Platform/Ingestion |
| QualityContext/preprocessing | Environment/Vision owner | analytics, validation, correlation | ACA + Environment/Vision |
| Track/HumanObservation | Human analytics owner | identity, validation, correlation, response | ACA + Human owner |
| VehicleObservation/PlateObservation | Vehicle/ANPR owner | validation, correlation, response | ACA + Vehicle owner |
| FaceObservation/IdentityMatch | Human identification owner | validation, correlation, response | ACA + Identity owner |
| Zone/IntrusionEvent/zone API | Intrusion owner | validation, correlation, UI | ACA + Intrusion owner |
| ValidationResult | Corresponding validator owner | correlation, response | ACA + validator owner |
| Correlation rules/Incident | Event intelligence owner | response, UI | ACA + Event Intelligence |
| Event lifecycle/Alert/Notification/audit/query APIs | Event/Response owner | UI, notification adapters | ACA + Event/Response |
| Shared domain database and migrations | Platform authority | all providers | ACA |
| Frontend presentation | Frontend owner | operators | Frontend owner; contracts only ACA |
| Health/Error contract | ACA | all | ACA |

Provider owners document, implement, test, version and preserve compatibility for their contracts. Consumers may propose changes but may not modify a provider’s contract/ownership. A module owner may use private types/storage inside its boundary.

## Protected repository rule

```text
/contracts/{schemas,openapi,events,enums,examples}  source of truth; ACA approval required
/docs/{architecture,srs,api-governance,ownership}    controlled specifications
/services/{orchestrator,human,vehicle,identity,intrusion,validation,event-intelligence,event-response}
/frontend
/tests/{contract,integration,system}
```

The six-person implementation plan may combine logical roles temporarily, but no combined assignment changes ownership semantics.
