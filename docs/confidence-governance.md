# Confidence Governance Specification

> Authority: [canonical-contracts.md](canonical-contracts.md) §2, [SRS](srs.md) §27.4, [ai-coding-agent-rules.md](ai-coding-agent-rules.md) Rule 6
> Status: Phase 0 — Canonical Contract Decision Package
> Decision: DR-030

## 1. Core Rule

A generic, unnamed `confidence` field is **FORBIDDEN** in the canonical domain model.

Every confidence value has a specific name, source, and semantic meaning. Confidence values are **not interchangeable** and must never appear as a bare `confidence` without qualification.

Status: LOCKED (DR-030)

## 2. Canonical Confidence Fields

| Field name | Range | Source | Meaning | Calibrated? | Higher = better? | Used in |
|---|---|---|---|---|---|---|
| `model_confidence` | `[0.0, 1.0]` | Producing analytics model | The model's confidence in its detection or classification output | Raw model output unless documented otherwise | Yes — higher means more confident detection | `HumanObservation`, `FaceObservation`, `VehicleObservation` |
| `plate_detection_confidence` | `[0.0, 1.0]` | Plate detection model | Confidence that a license plate region was correctly detected | Raw model output | Yes | `PlateObservation` |
| `ocr_confidence` | `[0.0, 1.0]` | OCR engine | Confidence in the text recognition result | Raw model output | Yes — higher means more confident text reading | `PlateObservation` |
| `face_quality_score` | `[0.0, 1.0]` | Face quality assessor | Suitability of the face image for recognition (sharpness, angle, illumination) | Assessment-specific | Yes — higher means better face image quality | `FaceObservation` |
| `identity_confidence` | `[0.0, 1.0]` | Face matching / identity model | Similarity or calibrated probability that the face matches a registered identity | Model-specific (calibration status documented in `ModelProvenance`) | Yes — higher means stronger match | `IdentityMatch` |
| `validation_confidence` | `[0.0, 1.0]` | Validator service | Validator's assessment of the validity/reliability of the subject observation or event | Deterministic rule-based or evidence-weighted | Yes — higher means greater confidence in validation outcome | `ValidationResult` |
| `event_confidence` | `[0.0, 1.0]` | Event producer (Intrusion, Event Intelligence) | Confidence in the asserted event occurrence or state transition | Rule/evidence-based | Yes — higher means stronger event assertion | `IntrusionEvent`, `Event` |
| `incident_confidence` | `[0.0, 1.0]` | Event Intelligence (correlation) | Confidence in the incident hypothesis — the correlation of events | Rule/evidence-based | Yes — higher means stronger correlated incident | `Incident` |
| `quality_score` | `[0.0, 1.0]` | Preprocessing | Overall frame quality assessment considering all quality factors | Assessment-specific | Yes — higher means better overall frame quality | `QualityContext` |

## 3. Semantic Rules

1. **Named semantics**: Each confidence field has a unique name that identifies its source domain. The name alone must be sufficient to determine what the score represents.

2. **No cross-assignment**: `model_confidence` from a human detector cannot be stored in the `validation_confidence` field or any other confidence field. Each field accepts only values from its designated source.

3. **No aggregation without documentation**: Combining multiple confidence values into a single derived score requires explicit documentation of the aggregation method, input fields, and output field name. The result must use a distinct, named field — never overwrite a source confidence.

4. **Range enforcement**: All confidence values are decimal numbers in the inclusive range `[0.0, 1.0]`. Values outside this range are contract violations.

5. **Absence semantics**: If a confidence value cannot be computed (e.g., model failure), the field should be omitted or the observation should not be published — never set to 0.0 as a sentinel for "unavailable."

6. **Model provenance linkage**: Every `model_confidence` value must be accompanied by a `ModelProvenance` structure (or `model` reference field) that identifies the exact model/version that produced it.

## 4. Calibration Expectations

| Confidence type | Calibration expectation |
|---|---|
| `model_confidence` | Raw model output. Calibration status documented in `ModelProvenance.configuration_version` if applicable |
| `identity_confidence` | Model-specific. Calibration method and threshold policy are documented by the identity service |
| `validation_confidence` | Rule-based. The validator documents its scoring methodology in its configuration |
| `event_confidence` | Rule-based or evidence-weighted. The event producer documents its methodology |
| `incident_confidence` | Rule-based. The correlation engine documents its rule version |
| `quality_score` | Assessment-specific. The preprocessing module documents its quality assessment method |

Calibration method, if applicable, is documented per model/service — not per individual score value.

## 5. Forbidden Practices

- ❌ Using a bare `confidence` field without a qualifying prefix/name
- ❌ Storing one type of confidence in another type's field
- ❌ Making a model score appear as validation, identity, event, or incident confidence (SRS §28.7)
- ❌ Treating `model_confidence` as equivalent to `identity_confidence`
- ❌ Using 0.0 as a sentinel for "unavailable" or "not computed"
- ❌ Comparing confidence values across different semantic types (e.g., detection vs. identity)
- ❌ Inventing unnamed confidence fields in module-specific outputs that cross module boundaries
