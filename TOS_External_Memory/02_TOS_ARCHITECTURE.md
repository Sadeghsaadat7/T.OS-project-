# 02 — TOS Architecture

## Architecture orientation

TOS is organized around four major responsibility layers:

```text
TOS
├── Layer 1 — Analysis
│   ├── Context / Content
│   ├── Time Alignment
│   ├── Price Alignment
│   ├── Multi-timeframe / Macro Review
│   └── Models / Setups
├── Layer 2 — Risk Measurement
├── Layer 3 — Timing / Scheduling
└── Layer 4 — Monitoring
```

This diagram is a high-level orientation summary. It is not a replacement for the accepted detailed architecture, agent specifications, quality gates or operational contracts.

## Canonical architecture baseline

- Stage B Architecture and C1–C7 / D0–D14 remain FINAL / FROZEN / CLOSED.
- D11 v1.0 is accepted and FROZEN / CLOSED within the existing Stage D baseline. It governs controlled operational-knowledge status, admission, conflict, revision, supersession, retirement and evolution.
- OP-01–OP-13 baseline v1.0 is accepted within its basic operational-contract scope. It does not prove implementation or runtime readiness.
- Do not reopen or redesign frozen architecture without a documented architectural reason and Human Authority approval.

## Separation of concerns

**Analysis:** market context, ICT-relevant information, time alignment, price alignment, models/setups and evidence.

**Risk Measurement:** measurable risk, exposure, invalidation/risk boundaries and risk constraints. It must not silently rewrite analysis.

**Timing / Scheduling:** temporal windows, sessions, schedules and actionability. It must not redefine price analysis without evidence.

**Monitoring:** post-analysis state tracking, changes, confirmation/invalidation and alerts. Monitoring is not the same as initial analysis.

## Educational Agent responsibilities

The accepted educational workstream uses five bounded Agents:

- A1 — Source Inventory & Reconciliation
- A2 — Educational Review & Extraction
- A3 — Evidence & Knowledge Validation
- A4 — Independent QC & Coverage
- A5 — Knowledge Integration & Learning Record

The established G1–G4 gates control source readiness, educational record/validation readiness, independent QC/coverage acceptance, and controlled knowledge integration. Orchestration is a TOS-level control mechanism, not a sixth Agent. Preserve A4 independence and Human Authority decision rights.

## Agent boundaries

Each Agent must define what it owns, receives, produces, refuses and escalates. Agents must not absorb another Agent's function merely because they can perform it. Scope is contractual.

## Maturity and readiness boundary

A design document is not an implementation. An accepted specification is not evidence of successful execution. Source inventory existence is not proof of complete educational coverage. Practical validation, implementation readiness and Production authorization remain separate determinations.

Current project posture and workstream blockers are maintained in [PSWC-001 v1.8](TOS_Project_Status_and_Workflow_Continuity_Report_v1.8_FINAL.md) and the existing [TOS Current Checkpoint](https://app.notion.com/p/4291bbfad5e8816ca0bec19060e40406).