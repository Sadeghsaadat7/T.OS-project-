# TOS — UC-01 A1 Source Readiness Assessment
## Task Authorization & Agent Input Package

**Document ID:** TOS-INTSEC-UC01-A1-PKG-001  
**Version:** v1.0  
**Document Status:** FINAL — PENDING HUMAN AUTHORITY ACCEPTANCE AND GITHUB UPLOAD  
**Date:** 2026-11-30  
**Authority:** TOS Human Authority / System Owner  
**Prepared by:** Project Designer / System Architect  
**Parent Use Case:** TOS-INTSEC-UC01-DEF-001 v1.0  
**Related Gate:** G1 — Source Readiness (separate decision; not decided by this package)

---

## 1. Purpose

This package assigns one bounded A1 Source Inventory & Reconciliation task for the provisional candidate `SU-CAND-01`, linked to Core Content Registry Record 57. It supplies the A1-specific input view (P1, P2, P3, P6), task boundaries, preflight references, and expected evidence/output requirements.

The purpose is to determine what is established, unknown, missing, conflicting, accessible, inaccessible, or unverified about this one candidate as a source for the defined UC-01 task. A1 must provide a task-specific eligibility disposition and rationale based on observable evidence.

This package does not perform the A1 assessment and is not an A1 output. Actual A1 execution must be carried out by an authorized A1 executor using the complete S10.5 Common Prompt-Control Baseline plus the A1-specific prompt.

## 2. Human Authority Authorization and Scope

The Human Authority's approval in the current project conversation authorizes the bounded start of the A1 Source Readiness Assessment for `SU-CAND-01 / Registry Record 57` only.

The authorization is limited to:

- A1 — Source Inventory & Reconciliation;
- one provisional candidate and one Registry record;
- the source identity, provenance, metadata, access observations, integrity observations, discrepancies, and task-specific eligibility needed for this A1 task;
- production of one A1 Source Inventory & Reconciliation Record and its criterion-level assessment.

This approval does **not** authorize A2, A3, A4, or A5 execution; lesson review or extraction; educational-claim validation; a G1 decision; Registry or Knowledge Base modification; provider/model selection; new TOS network routes; source download or copying; external data disclosure; or Production use.

The assessment may not expand to another Registry row, another lesson, a secondary archive search, or corpus-wide source verification.

## 3. Task Identity

| Field | Assigned value |
|---|---|
| Task ID | `TOS-UC01-A1-SR-001` |
| Task version | `v1.0` |
| Package ID | `TOS-UC01-A1-PKG-001` |
| Package version | `v1.0` |
| Candidate ID | `SU-CAND-01` |
| Task-scoped Source Unit / Candidate reference | `SU-CAND-01` — provisional candidate reference only; not an operational Source Unit selection |
| Registry reference | Core Content Registry, Record `57` |
| Assigned Agent | `A1 — Source Inventory & Reconciliation` |
| A1 System ID | `TOS-A1-SOURCE-INVENTORY-v1.0` |
| Prompt baseline | S10.5 Common Prompt-Control Baseline + S10.5 §5.1 A1 prompt |
| Intended output | One Source Inventory & Reconciliation Record with a Criteria Result Ledger |
| Receiving authority | TOS Human Authority / System Owner |
| A2 handoff | No transfer authorized; an untransferred draft payload may be included if warranted, marked `NOT SENT / PENDING HUMAN AUTHORITY` |

`SU-CAND-01` satisfies the task identity requirement as a stable task-scoped candidate reference only. It is not a declaration that Record 57 has been selected as the operational Source Unit, and no operational Source Unit ID is being created by this package. A formal operational Source Unit selection, if appropriate, remains a separate decision.

## 4. Required Preflight Manifest

Before substantive work, the A1 executor must verify actual access to the current authoritative content of the following references. The listed SHA values are Git Blob SHAs from the reviewed `main` baseline, not SHA-256 file digests.

| Required artifact | Version / status basis | Git Blob SHA | Use in this task |
|---|---|---|---|
| UC-01 Single-Source-Unit Definition | v1.0; accepted and closed by Human Authority | `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` | Candidate scope, SU-SEL criteria, non-authorization boundaries |
| Integration Security Baseline Reconciliation | v1.0; accepted baseline | `6510140fa69a9c5c77eea7a6563c910436065996` | External access, data handling, integration and network boundaries |
| Stage 8 Operational Specification & Handoff Contracts | v1.0; canonical status reconciled by S10.4 as final/closed | `017de59432591a792ece2ae76b1c877e3f5cce48` | A1 responsibilities, entry/exit/stop and handoff requirements |
| S10.1 Bounded Educational Agent Task Definition | v1.0 | `261de11a4710fb8a2fc1b82c4962bd631837fa91` | Bounded task definition |
| S10.2 Representative Input Package | v1.0 | `46526c6e7896f2d40424c4f8c3b425587ae2263d` | P1/P2/P3/P6 and A1 input view |
| S10.3 Task-Level Acceptance Criteria | v1.0 | `fdf022abd8e73210deb9fa3335cec3b8f88abb30` | COM-01–13 and A1-AC-01–11 |
| S10.5 Individual Agent Prompt Engineering | v1.0; approved prompt baseline | `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` | Complete Common Prompt-Control Baseline and A1-specific prompt |
| Core Content Source Registry workbook | 115-record registry; preserve existing artifact | `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` | Authoritative Record 57 metadata and recorded limitations |
| Educational Source Inventory & Evidence Readiness | v1.0 | `1c995025bd093b1a43549ab36b10a15612ee088a` | Inherited source/evidence limitations |
| Educational Workstream Completion Audit | v1.0; canonical filename includes `-1` | `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` | Workstream status and prior-work limitations |
| S10.4 Canonical Document-Version Consistency | v1.0 | `e71df1ca6e231f590624588c1b6cbee279e8a134` | Canonical version/status reconciliation |

The A1 executor must record a concise preflight manifest showing each required reference, version/status, actual content access result, and any exception. A filename, SHA, or prior statement that a document exists is not a substitute for opening and checking the required content. If a mandatory prerequisite is inaccessible or conflicting, follow S10.5 §4.3 and stop or bound the affected work.

## 5. P1 — Source Identity & Metadata

### 5.1 Registry anchor

| Field | Supplied value / current evidence status |
|---|---|
| Candidate ID | `SU-CAND-01` |
| Registry Record | `57` |
| Registry artifact | `TOS_ICT_Premium_Mentorship_Source_Registry_FINAL_v1.0-1.xlsx` |
| Registry Git Blob SHA | `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` |
| Month / grouping | `Month 6` |
| Recorded title | `Month 6 - Ideal Swings Conditions For Any Market` |
| Source type | YouTube video (recorded source type) |
| Direct locator | `https://www.youtube.com/watch?v=0juYnbKays0` |
| Video ID | `0juYnbKays0` (11 characters) |
| Recorded channel-result evidence | The Registry records a result on “The Inner Circle Trader” verified channel for this specific record. This is inherited evidence from the prior registry work, not a fresh verification in this task. |
| Correction provenance | The direct URL was supplied by the Human Authority and normalized into the Registry after a secondary archive reference omitted the trailing `0` from the video ID. |
| Current official-source identity | Not freshly re-established by this package; A1 must report the evidence actually observed and preserve any uncertainty. |
| Current publication date / duration / page metadata | Not established in the supplied candidate record; mark unknown unless directly observed through an authorized method. |
| Formal Source ID / operational Source Unit ID | Not assigned. Do not invent one. |

### 5.2 Registry-wide context that must not be overgeneralized

The reviewed Registry contains 115 records. Its current-availability field is `NOT VERIFIED` for all 115 rows. Official-source identity is recorded as `NOT VERIFIED — ARCHIVE IS SECONDARY` for 114 rows; Record 57 alone has a record-specific verified-channel-result entry. This makes Record 57 a stronger metadata lead for this limited assessment, but does not itself establish current availability, playback, integrity, full provenance, or educational eligibility.

The Registry must be preserved as-is. A1 may identify a discrepancy but may not correct, rename, delete, or otherwise modify it.

## 6. P2 — Source Material References

| Item | Supplied reference / status |
|---|---|
| Primary material reference | The exact YouTube URL in §5.1 |
| Associated local media | No separate local media asset is established by the screened Registry record |
| Transcript / captions | Availability and suitability are not established; do not assume a transcript exists or inspect lesson text under this A1 task |
| Current page accessibility | `NOT VERIFIED` in the prior Registry evidence |
| Current media playback availability | `NOT VERIFIED`; no independent playback test is recorded |
| Media asset hash / bitstream integrity | Not available; no media-file hash or independent bitstream integrity check is established |
| Known access restrictions | Unknown unless directly observed through an authorized, non-bypass method |
| Required locators | Exact URL and video ID; duration/time locators remain unknown unless observed without reviewing lesson content |

### 6.1 Access-observation boundary

This task does not create or authorize a new TOS network route, external integration, provider call, credential use, or source disclosure. A1 must not access the URL from a TOS runtime or isolated Agent environment unless a separate approved egress path and its applicable controls already exist.

A current access observation may be supplied by the Human Authority or an authorized human observer using their own already-authorized, read-only public-web context. It must be limited to the exact supplied URL and observable access/page metadata. The A1 executor must not browse the URL directly or create a new TOS egress path. Do not sign in, bypass restrictions, use personal credentials, search for mirrors, download or copy media, play or review the lesson, open/read captions or transcript, scrape content, or inspect unrelated recommendations or videos.

If no authorized human observation is supplied, record page accessibility and media playback availability as `UNVERIFIED`, identify the missing evidence, and stop/escalate as required. Do not convert this limitation into a claim that the source is inaccessible.

A landing page that opens does not, by itself, prove that the video can play. Record page resolution and media playback availability as separate observations. Do not claim media integrity from a page-access result.

## 7. P3 — Task Definition & Scope

### 7.1 Objective

Produce one evidence-based A1 Source Inventory & Reconciliation Record for candidate `SU-CAND-01 / Registry Record 57`, sufficient to show the current state of source identity, provenance, Registry relationship, metadata, material references, access observations, integrity observations, discrepancies, and task-specific source eligibility.

### 7.2 Authorized actions

A1 may:

1. Verify the task identity, candidate reference, Registry reference, scope, exclusions, governing versions, and criteria during preflight.
2. Reconcile the supplied candidate identity against Registry Record 57 using the supplied authoritative workbook reference and its recorded fields.
3. Preserve the exact title, URL, and video ID as recorded; do not silently normalize or replace them.
4. Inventory fields that are present, missing, unknown, conflicting, or unverified.
5. Assess source-page access only from the user-supplied or authorized human-observer evidence permitted by §6.1; the A1 executor must not directly browse the URL.
6. Record integrity observations and their basis, distinguishing URL/identifier consistency from media-file integrity.
7. Record provenance evidence and its freshness/limitations, distinguishing inherited Registry evidence from fresh observations.
8. Assess the source against UC-01 SU-SEL-01 through SU-SEL-10 where applicable and provide a task-specific eligibility disposition under the existing S10.5 vocabulary.
9. Produce the A1 output and criterion-level evidence ledger; identify unresolved issues, responsible next action, and any required Human Authority decision.

### 7.3 Explicit exclusions

A1 must not:

- watch, listen to, transcribe, summarize, extract, interpret, or analyze lesson content;
- validate ICT/Michael Huddleston teachings, educational claims, trading concepts, or market assertions;
- use unrelated general knowledge to fill missing source facts;
- conduct broad web research or secondary-archive searches;
- compare multiple Registry records or expand the task beyond Record 57;
- modify the Registry, Knowledge Base, repository, or any operational record;
- select an execution provider/model or create a new network connection;
- start A2 or transmit/accept an A2 handoff; an untransmitted draft handoff payload may be included only when warranted and must be marked `NOT SENT / PENDING HUMAN AUTHORITY`;
- claim G1 acceptance or Production Authorization.

### 7.4 Scope accounting

The only candidate in scope is `SU-CAND-01`, anchored to Registry Record 57 and its exact direct URL. No other Registry row or secondary archive item is in scope for inspection. Any other source/reference encountered incidentally must not be used to expand or resolve the task; record it only if it creates a material conflict that must be escalated.

## 8. P6 — Limitations & Exception Context

The following limitations are inherited and must remain visible in the A1 output:

1. The source Registry is structurally established as a 115-record registry; this does not establish the authenticity, current availability, or educational coverage of all records.
2. For Record 57, the Registry contains a record-specific verified-channel-result entry, but the current playback/availability was not independently tested in the metadata screen.
3. The prior correction from the secondary archive's malformed video ID is traceable to the Human Authority-supplied direct URL; that correction does not by itself establish current source availability or media integrity.
4. No separate local media asset, transcript, verified duration, media hash, or complete provenance chain is established for this candidate in the supplied evidence.
5. No lesson content was reviewed during the metadata screen. Lesson review and extraction remain outside A1 scope.
6. The broader educational workstream remains `INCOMPLETE / COVERAGE NOT ESTABLISHED`. This one-candidate assessment cannot change that workstream-level determination.
7. The Registry's unrelated record-level issues (including Record 85 and Records 112–115) are not in scope for this task and must not be silently repaired or treated as resolved.

A1 must distinguish inherited limitations from newly observed findings and must preserve any unknown or conflicting state without inference.

## 9. Required A1 Output

Produce one **Source Inventory & Reconciliation Record** containing, at minimum:

- Task ID/version, Package ID/version, A1 System ID/prompt version, and candidate reference;
- task-scoped reference `SU-CAND-01`, with an explicit note that it is not an operational Source Unit selection or ID;
- Registry artifact, Git Blob SHA, Record 57 reference, and reconciliation relationship;
- exact title, URL, video ID, source type, origin, provenance references, and metadata completeness;
- separate status for source-page accessibility and media playback availability;
- access observation method, date/time, visible result, and evidence reference, if an authorized observation was available;
- integrity observations and their basis, explicitly distinguishing identifier/page consistency from media-file integrity;
- missing, unknown, unverified, conflicting, and inaccessible fields;
- inherited versus newly observed limitations;
- UC-01 SU-SEL-01–SU-SEL-10 assessment, with evidence and rationale for each applicable criterion;
- task-specific eligibility disposition and rationale using exactly one of: `ELIGIBLE`, `ELIGIBLE WITH LIMITATIONS`, `INELIGIBLE`, or `REQUIRES HUMAN DECISION`;
- operational status and separate S10.3 Task Acceptance Result (`PASS`, `FAIL`, `INCOMPLETE`, or `BLOCKED`);
- a Criteria Result Ledger for every applicable COM-01–COM-13 and A1-AC-01–A1-AC-11 criterion, with result, evidence reference, and concise rationale; N/A requires an explicit scope-based reason;
- unresolved issues, next action, responsible role, and any required escalation;
- A1-to-A2 handoff payload only if warranted, marked `NOT SENT / PENDING HUMAN AUTHORITY`; and
- explicit statement that no G1 decision was made and no A2 transfer was authorized.

The A1 output must use only the authoritative criteria text/version verified during preflight. It must not reconstruct criterion meanings from IDs.

## 10. Stop, Escalation, and Decision Boundaries

Stop the affected work and report `BLOCKED`, `INCOMPLETE`, or `REQUIRES HUMAN DECISION` as appropriate if:

- a mandatory governing artifact or criterion cannot be accessed or its version is uncertain;
- the candidate/Registry identity cannot be reconciled;
- the exact URL or material reference conflicts with the authorized Registry record;
- required source access cannot be observed within the approved access boundary;
- a material provenance, identity, restriction, or integrity issue prevents a defensible eligibility disposition;
- the task would require new TOS network egress, credentials, a provider, content download, media playback, or lesson review;
- any action would exceed A1's assigned responsibility or this task's scope.

Do not force an `ELIGIBLE` result to advance the workflow. An `A1` task result is not a G1 decision. G1 remains a separate, explicit Gate decision under the existing TOS controls. Even an `ELIGIBLE` or `ELIGIBLE WITH LIMITATIONS` A1 disposition does not authorize A2; a separate Human Authority decision is required before any subsequent Agent task.

## 11. Documented Stage State

| Item | State |
|---|---|
| Human Authority approval to start the bounded A1 assessment | GRANTED in the current project conversation |
| A1 task scope and input package | Defined by this document |
| A1 executor preflight | NOT PERFORMED |
| A1 execution | NOT PERFORMED |
| A1 output / task acceptance | NOT AVAILABLE |
| Source eligibility | NOT ESTABLISHED |
| G1 — Source Readiness | NOT DECIDED |
| A2 or later Agent execution | NOT AUTHORIZED |
| Model/provider/network integration | NOT SELECTED OR AUTHORIZED |
| Registry / Knowledge Base modification | NOT AUTHORIZED |
| Production Authorization | NOT GRANTED |

This package is ready for Human Authority document acceptance and repository publication. After acceptance, it may be supplied to an authorized A1 executor together with the complete S10.5 Common Prompt-Control Baseline and A1-specific prompt. It does not claim the A1 assessment has run or passed.

## 12. Version Record

| Version | Date | Change | Status |
|---|---|---|---|
| v1.0 | 2026-11-30 | Initial bounded A1 task authorization and P1/P2/P3/P6 input package for SU-CAND-01 / Registry Record 57. | Final — pending Human Authority acceptance and GitHub upload |
