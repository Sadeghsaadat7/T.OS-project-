# TOS — External AI Memory / Trading Operations System

**Document ID:** TOS-EM-README  
**Version:** External Memory package v1.12  
**Lifecycle status:** CURRENT — GOVERNING / REFERENCE ARTIFACT  
**Updated:** 2026-12-19


## Purpose

Portable external memory for TOS (Trading Operations System), designed so different AI systems can reconstruct the project's identity, accepted architecture, operating rules, current workstreams and authorized next action without relying on one chat history.

## Repository map

- `01_PROJECT_OVERVIEW.md` — project identity, purpose and current status.
- `02_TOS_ARCHITECTURE.md` — architecture orientation and accepted boundaries.
- `03_ANALYSIS_LAYER.md` — analysis architecture and Time/Price separation.
- `04_ICT_KNOWLEDGE_ACQUISITION.md` — ICT research source discipline and workflow.
- `05_PROMPT_ENGINEERING_STANDARD.md` — prompt-engineering standard.
- `06_MASTER_PROMPT_TEMPLATE.md` — canonical prompt template.
- `07_AGENT_SPECIFICATION.md` — Agent specification standard.
- `08_OUTPUT_AND_HANDOFF_SCHEMA.md` — output, evidence and handoff protocol.
- `09_RESEARCH_WORKFLOW.md` — ICT-to-TOS research workflow.
- `10_RULES_AND_DECISIONS.md` — non-negotiable rules and decisions.
- `11_ROADMAP.md` — current stage map and historical roadmap context.
- `12_AI_BOOTSTRAP_CONTEXT.md` — authoritative compact AI entry context.
- `MANIFEST.yaml` — machine-readable project metadata.
- `CHANGELOG.md` — External Memory package change history.

## Current project direction

TOS is in a controlled design, readiness and document-governance posture. The accepted architecture and educational Agent design are established, but comprehensive educational-source coverage, Agent implementation, practical prompt validation and production readiness are not established.

The accepted educational Agent system contains A1–A5. D11 is accepted and frozen/closed; OP-01–OP-13 is accepted within its basic operational-contract scope. S10.5 prompt design is approved, and S10.6 validation design plus test-package preparation are complete; practical prompt execution remains unauthorized.

## Current technical blockers

- UC-01 / A1 / E1: CP-02 remains BLOCKED. E1 v0.3 is an unmerged, unaccepted branch candidate. The authorized 19-test component suite was run once; one Error was reported with exit code 1. Captured output contains 17 PASS lines and one ERROR line, leaving one outcome unaccounted for. The cause is not established. No retry or D-01 diagnostic is authorized. Work mode remains unavailable.
- Actual A1 has not been performed; G1 is not decided; Production is not granted.
- ID-15 document control is closed; technical runtime readiness remains open.

## Mandatory document preservation and registration

Every coherent document version produced in TOS must be saved in full immediately to an authorized durable repository, including notes, drafts, review copies, rejected versions and unapproved candidates. No document may remain only in chat, Writing Blocks, model memory or temporary workspace. Record its ID, title, version, lifecycle status, project/workstream, date and direct location; read back and verify it; and link it from the Registry and Checkpoint before review, handoff or dependent work. If GitHub publication is not authorized, preserve the complete text in Notion Agent Documents. This requirement is self-contained and applies even when DPCS-001 cannot be accessed. See [DPCS-001 v1.2 — accepted/current (Notion record)](https://app.notion.com/p/4391bbfad5e88183a51fde63da63bc2f); [canonical GitHub file](https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/Cross_Project_Governance/DPCS-001_v1.2.md) for the detailed procedure.

## Current workstream checkpoints — 2026-12-19

- [TOS Current Checkpoint](https://app.notion.com/p/4291bbfad5e8816ca0bec19060e40406) is the current cross-workstream status and next-action index.
- [ID-15 Technical Runtime Readiness Checkpoint](https://app.notion.com/p/4291bbfad5e88149868deaf92694fc5d) carries the separate Gate 12 / RT-10 workstream.
- S10.6 WP-01 Supplement v1.3 is a registered Draft awaiting Human Authority disposition; WP-02 has not started.
- Core Control Prompt v1.2 is approved/published, but its embedded validation remains NOT YET TESTED / NOT VALIDATED; the separate seven-test validation track remains 0/7, T1 evidence pending.
- Historical 2026-12-03 / 2026-12-07 reports remain historical and must not replace these live checkpoints.

## Source of truth

For the current project status, branch state, exact blockers and one next authorized action, use the existing [TOS Current Checkpoint in Notion](https://app.notion.com/p/4291bbfad5e8816ca0bec19060e40406). PSWC-001 v2.0 is a published historical closeout for the 2026-12-07 reporting cutoff, not the current live checkpoint. Use the current Notion checkpoint above for later decisions and workstream status.

GitHub is canonical for code, versioned specifications, final reports and acceptance records. Notion is the continuity layer for project memory, registry, decisions, checkpoints, blockers and handoffs. The latest user direction and approvals govern authority and scope.

## Core architecture orientation

1. Analysis
2. Risk Measurement
3. Timing / Scheduling
4. Monitoring

Within Analysis, preserve Context / Content, Time Alignment, Price Alignment, Multi-timeframe / Macro Review and Models / Setups as distinct responsibilities unless an accepted architecture decision changes them.

## ICT source hierarchy

1. Direct original teaching by Michael Huddleston / ICT.
2. Official ICT publications and channels.
3. Archived copies of original ICT teaching.
4. Third-party transcripts/archives for discovery or verification.
5. Third-party explanations only as secondary references.

Third-party interpretations must never be presented as ICT doctrine.

## Evidence labels

`PRIMARY-VERIFIED`, `SECONDARY-VERIFIED`, `UNVERIFIED`, `INTERPRETATION`, `CONFLICT`, `UNKNOWN`.

## Human role

The user remains the engineer, project owner, architect and final authority. Agents are specialized components with bounded responsibilities; none gains independent authority to change system policy or grant execution permission.