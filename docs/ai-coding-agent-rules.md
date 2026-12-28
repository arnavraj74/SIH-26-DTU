# AI Coding Agent Governance Rules

These rules are mandatory instructions for every coding agent and developer.

## Mandatory Reading
Before writing ANY code, you MUST read and understand:
- SRS
- system architecture
- canonical contracts
- API governance
- ownership
- CONTRIBUTING.md
- sandbox README
- integration-test strategy

## The AI agent MUST:
* remain within its assigned sandbox,
* obey canonical contracts,
* use approved APIs,
* use canonical IDs,
* preserve timestamp semantics,
* preserve event semantics,
* run module tests,
* run contract tests,
* run repository integration tests.

## Prohibited Actions (The AI agent MUST NOT):
* MUST NOT change shared schemas for convenience,
* MUST NOT change APIs for convenience,
* MUST NOT alter database ownership,
* MUST NOT bypass contract tests,
* MUST NOT weaken integration tests,
* MUST NOT directly modify another module,
* MUST NOT invent undocumented backend behavior.

If a contract is insufficient:

STOP and report:

```text
CONTRACT VIOLATION
```

