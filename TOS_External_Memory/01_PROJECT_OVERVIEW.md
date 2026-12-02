# 01 — TOS Project Overview

## Identity

**TOS = Trading Operations System.** A controlled, testable and extendable multi-agent system for organizing financial-market analysis and trading operations, using accumulated market/algorithmic knowledge and ICT (Inner Circle Trading) as a major knowledge foundation.

## Why TOS exists

The problem is not simply lack of knowledge. A human may know many concepts and relationships while struggling to process many inputs simultaneously, maintain attention during real-time work, synthesize large amounts of information consistently, and execute a repeatable workflow. TOS addresses this by decomposing work into specialized, bounded responsibilities with explicit evidence, authority, validation and handoff controls.

## Human role

- Engineer and system owner.
- Architect and final decision/approval authority.
- Overall monitor and controller of scope, exceptions and execution authorization.

## Core architecture orientation

TOS has four major responsibility layers: Analysis, Risk Measurement, Timing / Scheduling and Monitoring. This is a high-level orientation only. The detailed accepted architecture and operational contracts are in the versioned Stage B, C1–C7, D0–D14, D11 and OP-01–OP-13 artifacts. Their accepted/frozen boundaries must not be redesigned without a demonstrated architectural reason and Human Authority approval.

## Analysis dimensions

- Context / Content
- Time Alignment
- Price Alignment
- Multi-timeframe / Macro Review
- Models / Setups

Time Alignment and Price Alignment are deliberately distinct analytical responsibilities.

## Educational Agent system

The accepted educational system design defines five bounded Agents:

1. A1 — Source Inventory & Reconciliation
2. A2 — Educational Review & Extraction
3. A3 — Evidence & Knowledge Validation
4. A4 — Independent QC & Coverage
5. A5 — Knowledge Integration & Learning Record

Orchestration remains a TOS-level control mechanism, not a sixth Agent. Acceptance of this design does not establish complete source coverage, implementation, practical validation or production readiness.

## Current project state — 2026-12-03

The External Memory entry-point refresh was published to GitHub `main` on 2026-12-03. This overview is a summary, not a pinned commit snapshot; verify the live main HEAD before action.

- Current continuity report: [PSWC-001 v1.9](TOS_Project_Status_and_Workflow_Continuity_Report_v1.9_FINAL.md), FINAL / PUBLISHED; acceptance of this revision is not claimed. The live status and next action are maintained in the existing [TOS Current Checkpoint](https://app.notion.com/p/4291bbfad5e8816ca0bec19060e40406).
- D11 v1.0 is accepted and FROZEN / CLOSED; OP-01–OP-13 baseline v1.0 is accepted within its basic operational-contract scope.
- Educational Agent System Design v1.0 is accepted. Source inventory/evidence readiness is PARTIAL; comprehensive source coverage is NOT ESTABLISHED. Educational Agent implementation readiness is NOT ESTABLISHED.
- S10.5 prompt design is approved; S10.6 practical-validation design and test-package preparation are complete. Practical prompt execution remains NOT AUTHORIZED.
- UC-01 / A1 / E1 CP-02 remains BLOCKED. E1 v0.3 is on a separate branch, not merged or accepted. Exactly 19 component unit tests are authorized but NOT RUN; a bounded Claude handoff is prepared and raw evidence is pending independent review. Work remains unavailable.
- Actual A1 has NOT been performed; G1 is NOT DECIDED; Production is NOT GRANTED.
- ID-15 document control is CLOSED; technical runtime readiness remains OPEN.

## Strategic boundary

Do not add new Agents, Gates, layers or architecture stages without an evidenced need. Do not infer source coverage, implementation readiness or execution permission from accepted design documents. Continue only the next action authorized in the current Notion checkpoint.