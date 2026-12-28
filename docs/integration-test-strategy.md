# Integration and Contract Test Strategy

The integration test suite is considered **protected shared infrastructure**. Future changes to it require a genuine reason (e.g., documented architecture change). A failing integration test normally means:

> **the module is wrong**

not:

> **the integration test should be weakened.**

## Mandatory Testing Sequence

Before handoff/merge, every module owner MUST run exactly these four suites:

1. **module unit tests** (testing internal module logic).
2. **module contract tests** (testing that the module obeys local boundaries).
3. **repository-wide contract tests** (testing the global schema/pydantic/openapi definitions).
4. **repository-wide integration tests** (testing the end-to-end event/payload flow across mock sandboxes).

## Readiness Definitions

- **module-ready**: The module's internal tests and unit tests pass. It can perform its basic function.
- **integration-ready**: The module passes all repository-wide contract tests, correctly conforming to JSON schemas, enums, and OpenAPI requirements without fabricating payloads.
- **system-ready**: The module successfully substitutes its corresponding mock in the repository-wide integration tests (e.g. `tests/integration/test_integration.py`) and passes the full end-to-end pipeline verification without breaking downstream correlation or persistence.

## Delivery sequence

`contract → schema → mock → contract test → module implementation → integration test`. Contract artifacts are approved before parallel coding.

## Integration scenarios

* Human path: frame/quality → tracked human → validation → event/incident/alert/query.
* Vehicle path: vehicle + plate with unreadable OCR → appropriate observation/validation without fabricated text.
* Identity path: face linked to human track → candidate match visible as unverified.
* Zone path: versioned zone → boundary crossing → spatial validation → incident correlation.
* Correlation: co-located/time-related human, vehicle and intrusion canonical messages produce one explainable incident with source IDs.
* Resilience: disconnect camera, stop an analytics module, send corrupt/duplicate/stale/out-of-order payloads.

## System demonstration test

Use recorded/simulated live input and collect a time-stamped evidence trail proving: video, frame context, quality context, analytics, validation, correlation, persisted event, incident, alert, notification attempt and operator acknowledgement. Run one injected fault without losing unrelated stream operation. Preserve test media and expected fixtures for reproducibility.
