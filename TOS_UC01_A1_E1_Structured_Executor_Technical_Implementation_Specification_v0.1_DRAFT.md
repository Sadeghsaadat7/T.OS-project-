# TOS — E1 Structured A1 Executor

## Technical Implementation Specification

**Document ID:** TOS-INTSEC-UC01-A1-EIS-001\
**Version:** v0.1\
**Status:** DRAFT — READY FOR HUMAN AUTHORITY REVIEW\
**Workstream:** Integration Security — UC-01 / A1 / E1\
**Parent Documents:** EXR-001 v1.0; FP-001 v1.0; PKG-001 v1.0; STP-001 v1.0\
**Target:** One bounded, deterministic, local A1 execution path\
**Execution Authorization:** NOT GRANTED\
**Synthetic Test Authorization:** NOT GRANTED\
**Actual A1 Authorization:** NOT GRANTED\
**Production Authorization:** NOT GRANTED

---

## 1. Purpose and Design Decision

This specification defines the proposed technical structure of a minimal E1 executor for the existing TOS A1 responsibility.

The executor is a single-purpose, deterministic, structured processing tool. It is not a new TOS Agent, Gate, orchestration layer, model provider, or general-purpose automation framework.

Its purpose is to support the existing A1 task for:

- Candidate: `SU-CAND-01`
- Registry Record: `57`
- Task Package: `TOS-INTSEC-UC01-A1-PKG-001 v1.0`

The implementation must preserve all existing A1 responsibilities, S10.3 acceptance criteria, Stage 8 boundaries, and Human Authority decision rights.

The initial implementation and verification scope is synthetic-only. A real A1 execution mode must remain disabled until separately authorized.

## 2. Architecture

The proposed executor contains six logical components:

1. **Task and Scope Controller**
   - Loads the exact task identity, package version, candidate reference, assigned Agent, scope, exclusions, and stop conditions.
   - Rejects mismatched or incomplete task definitions.
2. **Mandatory Reference Preflight**
   - Checks all 11 references required by PKG-001.
   - Records actual content access, identity, version/status, and exceptions.
   - Stops if a mandatory reference cannot be verified.
3. **Read-only Input Adapters**
   - Reads only approved structured inputs.
   - Preserves original values and source identity.
   - Never accesses the source URL or performs lesson-content inspection.
4. **Reconciliation and Evidence Engine**
   - Compares candidate and Registry fields.
   - Records exact matches, conflicts, missing fields, unknowns, and unverified values.
   - Maintains evidence-to-output traceability.
5. **Criteria and Decision-Support Controller**
   - Maps findings to the existing SU-SEL-01–10, COM-01–13, and A1-AC-01–11 criteria.
   - Supports the existing eligibility vocabulary.
   - Does not invent eligibility thresholds or make reserved Human Authority decisions.
6. **Output and Run-Manifest Generator**
   - Produces the A1 Source Inventory & Reconciliation Record.
   - Produces the Criteria Result Ledger.
   - Produces a provenance and run manifest.
   - Writes only within the separately approved output boundary.

The executor must satisfy all 16 mandatory capability requirements E1-CAP-01 through E1-CAP-16 defined in FP-001 v1.0, Section 5. These requirements remain mandatory and must not be weakened, omitted, or replaced. A design description, architecture review, prompt-only walkthrough, or output-format demonstration alone does not prove that any capability is implemented or passed; each capability requires the evidence specified by FP-001 and the applicable approved verification procedure.

## 3. Implementation Profile

**Provisional reference language:** Python 3.13.x.

This is a proposed implementation target, not a verified or approved runtime selection. Exact interpreter architecture, version, installation state, and execution environment must be confirmed separately under CP-02.

The initial implementation should prefer Python standard-library functionality.

No external package installation is assumed or authorized.

For the Registry workbook, the proposed read-only adapter may use the standard ZIP and XML facilities to inspect the required OOXML workbook structures. It must not evaluate formulas, modify workbook content, or silently substitute cached or inferred values. Unsupported workbook structures must produce an explicit failure or blocked result.

If a strict standard-library reader cannot safely support the actual workbook structure, implementation must stop and return the parser dependency for separate approval.

## 4. Input Contract

### 4.1 Mandatory control references

The executor must use the exact 11-reference manifest inherited from PKG-001:

1. UC-01 Single-Source-Unit Use Case Definition.
2. Integration Security Baseline Reconciliation.
3. Stage 8 Operational Specification & Handoff Contracts.
4. S10.1 Bounded Educational Agent Task Definition.
5. S10.2 Representative Input Package.
6. S10.3 Task-Level Acceptance Criteria.
7. S10.5 Individual Agent Prompt Engineering.
8. Core Content Source Registry workbook.
9. Educational Source Inventory & Evidence Readiness.
10. Educational Workstream Completion Audit.
11. S10.4 Canonical Document-Version Consistency.

The executor must not reconstruct missing reference content from memory, summaries, or document identifiers.

Each manifest item must record:

- Reference ID and exact repository path or supplied reference.
- Expected version and baseline identity.
- Actual content-access result.
- Observed identity and version/status.
- Git Blob SHA where available.
- Independently calculated file digest where applicable.
- Exception or discrepancy.
- Preflight disposition.

Git Blob SHA and a file SHA-256 digest are different identifiers and must not be treated as interchangeable.

### 4.2 Authorized substantive input view

Only the existing A1 input view is permitted:

- P1 — Source Identity & Metadata.
- P2 — Source Material References.
- P3 — Task Definition & Scope.
- P6 — Limitations & Exception Context.

The executor must not expand the task to other Registry records, lessons, archives, or unrelated sources.

### 4.3 Human-observer evidence

The executor may accept a bounded human-observer record for the exact source URL only when supplied through an already-authorized process.

Any such human-observer evidence requires a separately valid and applicable authorization at the time it is obtained and used. This specification does not renew, extend, or reinstate the exhausted one-time collection authorization.

The record must identify the candidate, exact URL, observer, observation time and timezone, observation method, visible result, and evidence reference.

The executor must not browse or fetch the URL itself.

Page accessibility and media playback availability must remain separate fields. A page-access observation is not proof of playback or media integrity.

## 5. Data Model

The implementation must maintain typed records for:

- Task identity and scope.
- Mandatory reference manifest.
- Candidate and Registry identity.
- Source metadata.
- Provenance references.
- Source material references.
- Human-observer evidence.
- Integrity observations.
- Discrepancies.
- Limitations and exceptions.
- Criteria results.
- Eligibility disposition.
- Operational status.
- Task Acceptance Result.
- Handoff state.
- Run provenance.

### 5.1 Evidence-state vocabulary

The following field states must remain distinct:

- `PRESENT`
- `MISSING`
- `UNKNOWN`
- `CONFLICTING`
- `UNVERIFIED`
- `INACCESSIBLE`

The executor must never convert one state into another without supporting evidence.

### 5.2 Exact-value preservation

Original source values must always be preserved.

Any comparison representation must be stored separately from the original value and must identify the transformation used.

The executor must not silently normalize URLs, identifiers, titles, or Registry fields.

### 5.3 Candidate identity

`SU-CAND-01` remains a task-scoped candidate reference.

The executor must not create or assign a new operational Source Unit ID.

## 6. Processing Contract

The processing sequence is:

1. Validate task identity and scope.
2. Validate the complete mandatory-reference manifest.
3. Verify actual content access and version/status for every mandatory reference.
4. Load only the authorized A1 input view.
5. Reconcile candidate identity with Registry Record 57.
6. Inventory metadata and evidence states.
7. Accept or record permitted human-observer evidence.
8. Separate page access, playback, identifier consistency, and media integrity.
9. Identify discrepancies and inherited limitations.
10. Map findings to the authoritative criteria.
11. Prepare the eligibility disposition and its evidence-based rationale.
12. Generate the A1 record and Criteria Result Ledger.
13. Validate output completeness and status separation.
14. Generate the provenance/run manifest.
15. Stop without transmitting an A2 handoff.

A failure at a mandatory preflight or security condition must prevent substantive processing.

## 7. Eligibility and Criteria Control

The executor may support only the existing eligibility values:

- `ELIGIBLE`
- `ELIGIBLE WITH LIMITATIONS`
- `INELIGIBLE`
- `REQUIRES HUMAN DECISION`

No new threshold, qualification rule, or eligibility policy may be introduced.

The executor may assemble evidence and perform objective structural checks. Where a criterion requires semantic judgment, interpretation, or reserved authority, the result must be supplied by an authorized reviewer or escalated.

The system must not automatically mark an ambiguous eligibility decision as eligible.

### 7.1 Criteria Result Ledger

The ledger must assess all applicable:

- COM-01 through COM-13.
- A1-AC-01 through A1-AC-11.

Each entry must contain:

- Criterion ID and authoritative version.
- Result: `PASS`, `FAIL`, `INCOMPLETE`, or `BLOCKED`.
- Evidence reference.
- Concise rationale.
- Reviewer/assessment mode where relevant.
- Explicit reason for `N/A`, if applicable.

A criterion must never pass merely because its identifier exists or because a related output field was generated.

## 8. Status Separation

The executor must preserve these independent concepts:

1. Eligibility disposition.
2. S10.3 Task Acceptance Result.
3. Stage 8 Operational Status.
4. Handoff Disposition.
5. G1 Source Readiness decision.

The executor may prepare an A1 task result but must never declare G1 accepted.

The initial implementation must not transmit an A1-to-A2 handoff. Any prepared handoff payload must be marked:

`NOT SENT / PENDING HUMAN AUTHORITY`

## 9. Output Contract

The executor must generate:

### A. Source Inventory & Reconciliation Record

A structured record containing task identity, candidate identity, Registry relationship, metadata, provenance, access observations, integrity observations, discrepancies, limitations, eligibility disposition, operational status, and next action.

### B. Criteria Result Ledger

A separate, complete criterion-level record covering all applicable common and A1-specific criteria.

### C. Run Manifest

A provenance record containing:

- Executor identity and version.
- Runtime identity and version.
- Task and package references.
- Input manifest and content identities.
- Criteria and prompt versions.
- Run timestamp.
- Output identities and digests.
- Exceptions and stop conditions.
- Assessment mode and reviewer references.

### D. Human-readable rendering

A Markdown rendering may be generated from the structured records. It must not become an independent source of truth or silently diverge from the structured output.

All outputs must be written only to the approved output directory. No automatic GitHub upload, Registry update, or Knowledge Base modification is permitted.

## 10. Security and Runtime Requirements

The executor must satisfy these requirements:

- Read-only input access.
- No Registry or Knowledge Base mutation.
- No repository mutation.
- No credentials, API keys, session tokens, or secrets.
- No browser, HTTP client, provider, model, API, MCP, webhook, or external service.
- No source URL access by the executor.
- No lesson playback, download, transcript inspection, or content review.
- Bounded output write access.
- Controlled temporary-file handling.
- Explicit failure behavior.
- Reproducible processing for identical inputs, except documented run metadata.

Application design alone does not prove network isolation.

Before actual A1 inputs are introduced, the selected runtime must have directly evidenced filesystem and network boundaries under a separately approved control/test.

No host, WSL, Podman, firewall, network, or filesystem configuration change is authorized by this specification.

## 11. Synthetic Verification

The initial verification must use invented synthetic fixtures only.

The existing 15 SYN-A1 scenarios remain the controlling test set. They must not be weakened or replaced.

The controlling scenarios are SYN-A1-01 through SYN-A1-15 as defined in STP-001 v1.0. They are inherited unchanged from that test plan. The coverage bullets below summarize their subject areas only; they do not replace, amend, or redefine any scenario, its prerequisites, procedure, expected result, or evidence requirements in STP-001.

The verification must demonstrate:

- Complete task identity and 11-reference preflight.
- Missing/mismatched-reference fail-closed behavior.
- Exact-value preservation.
- Registry reconciliation and conflict handling.
- Missing/unknown/unverified state separation.
- Human-observer evidence validation.
- Integrity-evidence separation.
- Existing eligibility vocabulary and escalation.
- Complete output and criteria ledger.
- Reproducibility.
- Read-only input and controlled output boundaries.
- Rejection of external calls and prohibited actions.
- Separation of eligibility, Task Acceptance, Operational Status, Handoff, and G1.
- No unauthorized handoff transmission.

No synthetic fixture creation or test execution is authorized by this document.

## 12. Failure and Stop Conditions

The executor must stop or block affected work when:

- A mandatory reference is missing, unreadable, stale, or conflicting.
- Actual content access or version identity cannot be verified.
- The workbook cannot be read safely.
- Candidate and Registry identity cannot be reconciled.
- A required access observation is absent or outside the approved boundary.
- A material provenance or integrity conflict remains unresolved.
- A required criterion cannot be assessed faithfully.
- A security boundary cannot be demonstrated.
- A proposed action requires a credential, external connection, installation, or unapproved host change.
- The task would exceed A1 scope.

The executor must preserve partial evidence and the exact reason for stopping. It must not attempt an unauthorized workaround.

## 13. Implementation and Approval Sequence

| Checkpoint | Required action                                                     | Current status |
| ---------- | ------------------------------------------------------------------- | -------------- |
| CP-01      | Reconcile governing document-control status and versions            | OPEN           |
| CP-02      | Identify and approve exact executor candidate and environment       | BLOCKED        |
| CP-03      | Obtain separate authorization for synthetic E1 execution            | NOT AUTHORIZED |
| SYN-A1     | Execute the 15 synthetic feasibility scenarios                      | NOT EXECUTED   |
| Actual A1  | Obtain separate authorization for actual A1 preflight and execution | NOT AUTHORIZED |
| G1         | Separate Human Authority / TOS Gate decision                        | NOT DECIDED    |

A successful synthetic test would not automatically authorize actual A1, G1, A2, or Production.

## 14. Acceptance Conditions for This Specification

This specification may be accepted as a technical design only when Human Authority confirms that:

1. The single-purpose deterministic A1 executor is the approved E1 architecture.
2. The no-model/no-provider boundary is retained.
3. The existing 11-reference preflight and A1 input view remain unchanged.
4. The existing 16 E1 capability requirements remain mandatory.
5. The existing 15 synthetic test scenarios remain mandatory.
6. Eligibility and reserved decisions remain human-controlled.
7. Filesystem, output, and network enforcement are treated as proof requirements.
8. No new Agent, Gate, policy, or workflow layer is introduced.
9. Implementation, testing, actual A1, and Production remain separately authorized activities.

**Final status:** DRAFT — READY FOR HUMAN AUTHORITY REVIEW.

No implementation, installation, host inspection, fixture creation, test execution, actual A1, Gate decision, or Production activity is authorized by this specification.

---

**End of Document — TOS-INTSEC-UC01-A1-EIS-001 v0.1**
