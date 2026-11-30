# TOS — UC-01 Local A1 Structured Executor Feasibility Plan

**Document ID:** TOS-INTSEC-UC01-A1-FP-001  \
**Version:** v1.0  \
**Document Status:** FINAL — READY FOR HUMAN AUTHORITY REVIEW / GITHUB UPLOAD  \
**Date:** 2026-11-30  \
**Authority:** TOS Human Authority / System Owner  \
**Prepared by:** Project Designer / System Architect  \
**Parent Assessment:** TOS-INTSEC-UC01-A1-EXR-001 v1.0  \
**Task Package:** TOS-INTSEC-UC01-A1-PKG-001 v1.0  \
**Bounded Task:** TOS-UC01-A1-SR-001 v1.0  \
**Candidate:** SU-CAND-01 / Core Content Registry Record 57  \
**Execution Authorization:** NOT GRANTED  \
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This plan defines how to assess the feasibility of the preferred E1 execution path for the already-defined, bounded UC-01 A1 Source Readiness Assessment: a deterministic/structured local executor that does not require a new model-provider integration.

The plan converts the accepted A1 Executor Method & Readiness Assessment into a bounded feasibility approach. It identifies the minimum executor capabilities to demonstrate, the required input and control boundaries, the operation-to-criterion coverage, synthetic-first verification cases, decision rules, evidence requirements, and authorization checkpoints.

The plan does **not** select an executor, implement or install software, inspect the live host, access Record 57 source material, execute a synthetic test, perform A1 preflight, run A1, or make a G1 decision. Those activities remain separately controlled.

The feasibility question is:

> Can an available, approved, local, no-model structured process perform the assigned A1 control, inventory, reconciliation, evidence-recording, and output-generation responsibilities completely and reproducibly, while preserving the accepted A1 task boundary and without unsupported inference, external disclosure, or unauthorized state changes?

A negative or limited result is acceptable. Mandatory criteria must not be weakened to obtain a positive feasibility result.

## 2. Current Stage and Governing Decisions

| Item | Current state | Basis |
|---|---|---|
| A1 Executor Method & Readiness Assessment | CLOSED — ACCEPTED BY HUMAN AUTHORITY | Explicit acceptance declared after the published v1.0 document was verified on `main`. |
| Preferred execution path | E1 — deterministic/structured, no new model-provider integration | Preferred first feasibility path in the accepted assessment. |
| Executor identity or implementation | NOT SELECTED | This plan evaluates feasibility; it does not select an executor. |
| A1 task authorization | GRANTED within the accepted A1 package scope | One candidate, Record 57, A1 only. This does not authorize a technical test or establish executor readiness. |
| A1 executor preflight | NOT PERFORMED | No executor has verified the full mandatory input manifest. |
| A1 execution / output | NOT PERFORMED / NOT AVAILABLE | No A1 run or result is claimed. |
| Source eligibility / G1 | NOT ESTABLISHED / NOT DECIDED | A1 disposition and G1 remain separate decisions. |
| E2 local-model fallback | NOT SELECTED; conditional only | Reconsider only if a specific E1 capability gap is evidenced. |
| E3 remote provider / INT-01 | NOT SELECTED / NOT APPROVED | No provider, profile, endpoint, payload approval, or egress authorization exists. |
| Final TOS runtime | NOT SELECTED | Podman + WSL2 remains a feasibility candidate, not the final runtime. |
| Technical execution under this plan | NOT AUTHORIZED | Plan review or acceptance is not test authorization. |
| Production Authorization | NOT GRANTED | No production use is permitted. |

### 2.1 Acceptance and document-control evidence

Human Authority has explicitly accepted the A1 task package and the A1 Executor Method & Readiness Assessment in the project workflow. Their repository files retain publication-time status language indicating that acceptance was pending. For this plan, the acceptance state is derived from the explicit Human Authority decisions, not inferred from those stale embedded labels. No source document is silently modified by this plan.

Before a future A1 executor preflight, the operator must verify the exact accepted versions and record the acceptance references. If a required source's content, version, acceptance state, or repository identity cannot be reconciled, the affected work must stop and be escalated; the executor must not resolve the mismatch from memory.

## 3. Scope

### 3.1 Included

This plan covers feasibility assessment for one local E1 A1 path and only the following work:

1. Define the minimum capability profile of a structured A1 executor.
2. Define a read-only input model for the accepted A1 task package and its 11 mandatory preflight references.
3. Define how the executor can preserve exact source identifiers and compare structured metadata without inventing or silently normalizing facts.
4. Map existing A1 operations to existing S10.3 criteria.
5. Define evidence capture, uncertainty handling, discrepancy recording, eligibility-decision support, and escalation behavior.
6. Define the required A1 output structure and criterion-result ledger.
7. Define minimum isolation and data-handling conditions for any later feasibility execution.
8. Define synthetic-only verification objectives and pass/fail/stop conditions.
9. Define the evidence needed to determine whether E1 is feasible, feasible with limitations, or not feasible.
10. Identify cost, maintenance, resource, and operational-burden questions without inventing estimates.

### 3.2 Excluded

This plan does not authorize or include:

- selecting or assigning an A1 executor;
- writing, downloading, installing, deploying, or modifying executor code;
- installing Python packages, parsers, models, runtimes, containers, or other software;
- changing Windows, WSL2, Podman, firewall, network, filesystem, security, or host configuration;
- performing live host inventory or probing the host;
- connecting to GitHub from an executor, browsing YouTube, creating TOS egress, or contacting an external service;
- using credentials, API keys, tokens, or a model provider;
- loading actual Record 57-specific materials into a test fixture;
- reading, playing, reviewing, downloading, copying, transcribing, or inspecting lesson media, captions, or transcript;
- performing the actual A1 executor preflight or A1 task;
- modifying the Registry, Knowledge Base, repository, or operational records;
- performing A2–A5 work or deciding G1–G4;
- authorizing a handoff to A2; or
- Production Authorization.

## 4. E1 Design Principles

Any E1 candidate evaluated under this plan must satisfy the following principles.

### 4.1 Deterministic-first, no-model-by-default

The candidate must use structured lookup, parsing, comparison, field validation, controlled decision recording, and output generation where the input supports those operations. It must not invoke a local or remote language model by default. No model is required merely because the process is called an Agent.

If a specific operation cannot be performed reliably through structured processing, the candidate must record the limitation. A future E2 proposal would require a separately evidenced gap and a separate assessment; it is not an automatic fallback within this plan.

### 4.2 Existing capability before implementation

The first feasibility question is whether already-available and approved capabilities can satisfy the required operations. No software inventory, installation, or code execution is authorized by this document.

The feasibility assessment must distinguish:

- capability already evidenced by an existing approved tool or process;
- capability that appears technically possible but has not been verified;
- capability requiring new code, software, installation, or configuration; and
- capability that cannot be satisfied without exceeding the task boundary.

If new code, installation, downloads, runtime configuration, or host changes are required, stop the current E1 feasibility path at that dependency and prepare a separate bounded implementation/test plan for Human Authority review. Do not perform the change under this plan.

### 4.3 No silent human substitution

A human may perform the narrowly permitted source-page observation defined by the accepted A1 package. That human observation is supporting evidence only. It is not an A1 run, an A1 output, or a substitute for the executor's responsibilities.

If a human performs any other work that the proposed executor cannot perform, it must be labelled as human-performed, with its scope and evidence identified. The result must not be represented as autonomous or Agent-executed work.

### 4.4 No new TOS function or authority

The executor must implement the existing A1 responsibility only. The temporary operation identifiers A1-OP-01 through A1-OP-06 are analytical mapping aids from the UC-01 definition; they do not create new canonical Agent functions, permissions, Gates, or workflow layers.

The executor must not create new eligibility rules, alter acceptance criteria, grant itself permissions, or make decisions reserved to Human Authority.

## 5. Minimum Executor Capability Profile

An E1 candidate is feasible only if it can demonstrate the capabilities below using authorized inputs and without introducing new access paths.

| Capability ID | Required capability | Minimum behavior | Evidence expected in a later feasibility result |
|---|---|---|---|
| E1-CAP-01 | Task and scope control | Load the exact Task ID, Package ID, candidate reference, assigned Agent, scope, exclusions, and stop conditions. Reject or stop on mismatch. | Synthetic identity/scope test and captured result. |
| E1-CAP-02 | Mandatory-reference preflight | Verify actual content access, version/status, and identity of every required reference; record result and exception per item. | Complete 11-item preflight ledger using synthetic fixtures for the first technical test. |
| E1-CAP-03 | Structured input reading | Read supported authorized input formats without changing source files. | File-access and immutability evidence. |
| E1-CAP-04 | Exact-value preservation | Preserve supplied title, URL, IDs, identifiers, and raw field values; normalized comparison fields must remain separate from original values. | Synthetic exact-match and normalization tests. |
| E1-CAP-05 | Registry reconciliation | Compare one candidate against one authorized record and report matched, conflict, missing, or unresolved states without writing to the Registry. | Synthetic match/conflict test and no-mutation evidence. |
| E1-CAP-06 | Metadata inventory | Distinguish present, missing, unknown, conflicting, unverified, and inaccessible fields. Never fill gaps from general knowledge. | Synthetic missing/unknown/conflict cases. |
| E1-CAP-07 | Access-observation intake | Accept only an explicitly supplied, bounded human-observer evidence record for the exact URL; do not browse or fetch the URL itself. | Synthetic observer-record validation and rejection of prohibited fields/actions. |
| E1-CAP-08 | Integrity-evidence separation | Distinguish identifier/page consistency from actual media-file integrity; do not infer integrity from Registry presence or page visibility. | Synthetic evidence-separation tests. |
| E1-CAP-09 | Existing-criteria mapping | Apply only the verified SU-SEL-01–10 and S10.3 criteria; record applicability and evidence. | Criteria-to-output coverage report. |
| E1-CAP-10 | Eligibility disposition support | Produce one of the existing four A1 eligibility dispositions with traceable evidence and rationale; escalate ambiguity or policy-dependent matters. | Synthetic decision-table tests and escalation evidence. |
| E1-CAP-11 | Required output generation | Produce the A1 Source Inventory & Reconciliation Record and a criterion-level ledger with all required fields. | Schema/structure validation and completeness report. |
| E1-CAP-12 | Status separation | Keep eligibility disposition, S10.3 Task Acceptance Result, Stage 8 Operational Status, handoff disposition, and G1 distinct. | Synthetic status-confusion negative tests. |
| E1-CAP-13 | Traceability and reproducibility | Link each material output field to an input/evidence reference; produce repeatable results for identical inputs, except explicitly variable run metadata. | Repeat-run comparison and provenance map. |
| E1-CAP-14 | Fail-closed behavior | Stop or return BLOCKED/INCOMPLETE/REQUIRES HUMAN DECISION when required evidence, authority, or criteria are missing or conflicting. | Negative tests and stop-record evidence. |
| E1-CAP-15 | Controlled output boundary | Write only to a designated output location; keep source inputs unchanged; do not write to Registry, Knowledge Base, repository, or unrelated paths. | Filesystem boundary and before/after integrity evidence. |
| E1-CAP-16 | No external integration | Require no model provider, API, MCP tool, browser, credential, webhook, or external service. | Design review and synthetic execution evidence showing no external integration dependency. |

A capability may be marked `NOT VERIFIED`, `NOT SUPPORTED`, or `BLOCKED`; it must not be marked PASS based on design description alone.

## 6. Input, Reference, and Access Model

### 6.1 Two distinct input classes

The executor must distinguish control/preflight references from the A1 substantive input view.

**Class A — Mandatory control and preflight references:** the 11 references listed in §6.2. Their purpose is to verify task authority, prompt controls, A1 responsibilities, applicable criteria, versions, Registry metadata, and inherited limitations. Required preflight access does not grant unrestricted permission to use every source's content for substantive A1 work.

**Class B — A1 authorized substantive input view:** only the task package's P1, P2, P3, and P6 materials for `SU-CAND-01 / Registry Record 57`, plus permitted human-observer evidence as described in §6.4. The executor must not broaden the input view to P4/P5, other Registry records, other lessons, unrelated archives, or general web material.

### 6.2 Mandatory preflight reference manifest

The following 11 references are inherited from the accepted A1 task package. Their listed identifiers are Git Blob SHAs from the reviewed `main` baseline, not SHA-256 file digests.

| # | Required reference | Baseline version/status | Git Blob SHA | Preflight purpose |
|---:|---|---|---|---|
| 1 | UC-01 Single-Source-Unit Use Case Definition | v1.0; accepted/closed | `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` | Scope, candidate rules, SU-SEL-01–10, model-inference boundary. |
| 2 | Integration Security Baseline Reconciliation | v1.0; accepted baseline | `6510140fa69a9c5c77eea7a6563c910436065996` | External access, data handling, integration, and network boundaries. |
| 3 | Stage 8 Educational Agent Operational Specification & Handoff Contracts | v1.0; final/closed | `017de59432591a792ece2ae76b1c877e3f5cce48` | A1 responsibilities, entry/exit/stop rules, output and handoff. |
| 4 | S10.1 Bounded Educational Agent Task Definition | v1.0 | `261de11a4710fb8a2fc1b82c4962bd631837fa91` | Bounded task definition. |
| 5 | S10.2 Representative Input Package | v1.0 | `46526c6e7896f2d40424c4f8c3b425587ae2263d` | P1/P2/P3/P6 structure and authorized input view. |
| 6 | S10.3 Task-Level Acceptance Criteria | v1.0 | `fdf022abd8e73210deb9fa3335cec3b8f88abb30` | COM-01–13 and A1-AC-01–11. |
| 7 | S10.5 Individual Agent Prompt Engineering | v1.0; approved | `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` | Complete Common Prompt-Control Baseline and A1-specific prompt. |
| 8 | Core Content Source Registry workbook | 115-record registry; preserve as-is | `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` | Authoritative Record 57 metadata and existing recorded limitations. |
| 9 | Educational Source Inventory & Evidence Readiness | v1.0 | `1c995025bd093b1a43549ab36b10a15612ee088a` | Inherited source/evidence limitations. |
| 10 | Educational Workstream Completion Audit | v1.0; canonical filename includes `-1` | `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` | Workstream status and prior-work limitations. |
| 11 | S10.4 Canonical Document-Version Consistency | v1.0 | `e71df1ca6e231f590624588c1b6cbee279e8a134` | Canonical version/status reconciliation. |

The future executor preflight must open and verify the actual content of each item. A filename, historical SHA, cached summary, or statement that a file exists is not proof of content access. The executor must record actual access, version/status observed, identity result, and exceptions for all 11 items. If a current main-branch version differs from the accepted task-package baseline, the executor must not silently substitute it; it must stop and request controlled reconciliation.

For the Core Content Registry workbook, the future preflight must verify the actual workbook content and the ability to locate Record 57 using an approved read-only method. A synthetic workbook may be used for initial feasibility testing; the actual workbook and Record 57-specific values are not synthetic test data.

### 6.3 Prompt package

The future A1 execution package, if separately authorized, must contain:

1. the complete S10.5 Common Prompt-Control Baseline (Section 4); and
2. the complete S10.5 A1-specific prompt (Section 5.1).

Neither component may be used alone. A2–A5 prompts must not be supplied for this task. The prompt package must be bound to the exact accepted versions and included in the preflight record.

### 6.4 Human-observer evidence envelope

The executor must not access the YouTube URL directly. If Human Authority or an authorized human observer supplies a permitted observation through an already-authorized, read-only public-web context, the evidence should be received as a bounded record containing, at minimum:

- Candidate ID and Registry Record reference;
- exact URL observed, copied without alteration;
- observation date/time and time zone;
- observer role (Human Authority or authorized human observer);
- method/context description sufficient to explain how the observation was obtained;
- visible page-resolution result and visible metadata, if any;
- any explicit visible restriction/error text, quoted only as necessary;
- separate page-access and media-playback fields;
- evidence reference or attachment identifier; and
- a statement that the observer did not sign in, bypass restrictions, download/copy media, play/review the lesson, inspect captions/transcripts, scrape, or inspect unrelated recommendations.

The observer must not play or review the lesson. Unless a non-playing page observation expressly establishes a media-availability state, media playback must remain `UNVERIFIED`. A page that loads is not proof that media can play. No observation may be expanded into a claim about lesson content, educational suitability, or media integrity.

If no permitted observer record is supplied, the executor must record the relevant fields as `UNVERIFIED`. It must not convert absence of evidence into `INACCESSIBLE`.

### 6.5 Prohibited inputs and access paths

The executor must not receive or use:

- raw credentials, API keys, tokens, session cookies, or other secrets;
- unrelated Registry rows, lessons, archives, mirrors, or web search results;
- lesson media, transcript, captions, or extracted lesson content;
- unapproved external-provider responses or model outputs;
- write access to the Registry, Knowledge Base, repository, or unrelated operational data; or
- any input outside the accepted A1 package's authorized P1/P2/P3/P6 view, except governing references needed for preflight and criteria verification.

## 7. Operation-to-Criteria Coverage

The existing UC-01 operation identifiers are used only as analytical mapping aids. The following map preserves the accepted UC-01 and S10.3 baseline; it does not create new A1 responsibilities or criteria.

| Operation | Existing responsibility | Primary A1 criteria | Related common criteria (where applicable) | Minimum executor evidence |
|---|---|---|---|---|
| A1-OP-01 | Identify assigned candidate and reconcile source/Registry identity references. | A1-AC-01, A1-AC-02, A1-AC-03 | COM-01, COM-02, COM-03, COM-05, COM-09 | Exact task/candidate/Registry identifiers; input reference; field-level match or conflict result; no Registry mutation. |
| A1-OP-02 | Assess required/available metadata and identify missing or unverified fields. | A1-AC-04 | COM-04, COM-05, COM-06, COM-07, COM-09, COM-12 | Metadata inventory with present/missing/unknown/conflicting/unverified states and source references. |
| A1-OP-03 | Record permitted source/material accessibility and integrity observations. | A1-AC-05, A1-AC-06 | COM-05, COM-06, COM-07, COM-11, COM-12 | Human-observer evidence reference, separate access/playback statuses, and explicit integrity-evidence boundary. |
| A1-OP-04 | Identify and record identity, metadata, version, locator, or source discrepancies. | A1-AC-07 | COM-05, COM-07, COM-08, COM-09, COM-12 | Discrepancy ID, competing references/values, impact, unresolved status, and escalation route. |
| A1-OP-05 | Provide task-specific eligibility disposition and rationale from source evidence. | A1-AC-08, A1-AC-09 | COM-05, COM-06, COM-07, COM-11, COM-12 | One existing disposition, linked evidence/rationale, and escalation for ambiguity or reserved decisions. |
| A1-OP-06 | Preserve limitations and identify next action/route in output and any eligible handoff preparation. | A1-AC-10, A1-AC-11 | COM-06, COM-10, COM-11, COM-13 | Carried-forward limitations, owner/role, next action, and handoff status marked not sent unless separately authorized. |

All applicable COM-01–COM-13 criteria and all A1-AC-01–A1-AC-11 criteria must be assessed against their authoritative S10.3 v1.0 text. The table above is a coverage map, not a replacement for the full criteria definitions. N/A requires an explicit reason grounded in the bounded task scope.

## 8. Eligibility and Status-Control Rules

### 8.1 Permitted A1 eligibility vocabulary

The executor may use exactly one of the existing A1 dispositions for the assigned task:

- `ELIGIBLE`
- `ELIGIBLE WITH LIMITATIONS`
- `INELIGIBLE`
- `REQUIRES HUMAN DECISION`

This plan does not define new qualification thresholds or reinterpret SU-SEL-01 through SU-SEL-10. The future executor must use the authoritative criteria and task package, preserve evidence and limitations, and escalate ambiguity or policy-dependent questions. It must not invent rules to force a disposition.

### 8.2 Required handling

| Situation | Required handling |
|---|---|
| Evidence supports a disposition under the existing criteria and no reserved decision remains | Record the supported task-specific disposition and rationale, with criterion-level evidence. |
| A limitation exists but does not prevent the bounded task-specific disposition under existing criteria | Consider `ELIGIBLE WITH LIMITATIONS` only where the existing rules support it; carry every limitation forward. |
| The candidate fails an applicable existing requirement or is outside the approved task | Record `INELIGIBLE` with the criterion and evidence basis; do not alter the task scope. |
| Identity/provenance conflict, ambiguous rule application, policy question, or reserved authority issue remains | Use `REQUIRES HUMAN DECISION` and stop/escalate the affected decision. |
| Mandatory evidence or governing reference is unavailable | Record `INCOMPLETE` or `BLOCKED` as appropriate for the Task Acceptance Result/operational handling; do not infer eligibility. |

### 8.3 Keep five different decision/status concepts separate

The output must not conflate:

1. **Eligibility disposition** — the A1 task-specific source disposition using the four values above.
2. **S10.3 Task Acceptance Result** — `PASS`, `FAIL`, `INCOMPLETE`, or `BLOCKED`.
3. **Stage 8 Operational Status** — the existing operational status vocabulary, where applicable.
4. **Handoff Disposition** — the receiving party's explicit decision, if a handoff is later authorized and transmitted.
5. **G1 Source Readiness decision** — a separate TOS Gate decision; A1 must not declare G1 passed.

A task PASS does not automatically pass G1. No A2 transfer is authorized by this plan.

## 9. Required Output Contract

A future A1 execution must produce one **Source Inventory & Reconciliation Record** and its **Criteria Result Ledger**. The E1 candidate must be able to produce, at minimum, the fields below without unsupported inference.

### 9.1 Record identity and control fields

- Task ID/version and Package ID/version;
- A1 System ID and exact prompt-baseline/A1-prompt versions;
- candidate reference `SU-CAND-01` and Registry Record 57;
- explicit statement that `SU-CAND-01` is a task-scoped candidate reference, not an operational Source Unit selection or newly assigned Source ID;
- output ID/version, executor identity/configuration reference, run timestamp, and status; and
- input/reference manifest with actual content-access result and exact version/identity evidence.

### 9.2 Source and reconciliation fields

- exact supplied title, source type, URL, and video ID;
- Registry artifact/reference and Record 57 reconciliation result;
- origin and provenance information, with unknowns explicit;
- available metadata and completeness assessment;
- material references and locators, without adding unapproved materials;
- separate page-access and media-playback states and their evidence;
- integrity observations and their basis, explicitly distinguishing URL/identifier consistency from media-file integrity;
- discrepancies, competing values/references, and unresolved status;
- inherited versus newly observed limitations; and
- SU-SEL-01–SU-SEL-10 results with evidence and rationale for each applicable criterion.

### 9.3 Decision, acceptance, and handoff fields

- exactly one task-specific eligibility disposition and its evidence-based rationale;
- operational status and rationale;
- S10.3 Task Acceptance Result and complete criterion-level evidence ledger;
- applicable COM-01–COM-13 and A1-AC-01–A1-AC-11 results, with N/A reasons where used;
- unresolved issues, next action, responsible role, and escalation/return reference;
- A1-to-A2 handoff payload only if warranted, marked `NOT SENT / PENDING HUMAN AUTHORITY` unless a separate transfer decision authorizes transmission; and
- explicit statement that no G1 decision was made and no A2 transfer was authorized.

The output must use authoritative criteria text verified during preflight. Criterion meanings must not be reconstructed from IDs or memory.

## 10. Security, Isolation, and Data-Handling Requirements

### 10.1 Minimum data boundary

The E1 candidate must operate only on the minimum task/reference set approved for this A1 task. Data must be classified and handled under the existing TOS Data Classification baseline; this plan does not create or change classifications.

At minimum:

- required input artifacts are read-only;
- source files and the Registry workbook are not changed;
- output is written only to a designated, bounded output location;
- temporary files, if any, are scoped and cleaned only under an approved cleanup method;
- execution evidence and trace references are preserved separately from transient workspace data under existing retention rules;
- no raw secrets are introduced or stored;
- no provider, model, API, MCP server, browser automation, or external service is used; and
- no Registry, Knowledge Base, repository, or production data is modified.

### 10.2 Network boundary

The intended E1 operation is local file/reference processing and must not require network access. The executor itself must not browse the source URL, contact an external endpoint, create TOS egress, or initiate a provider call.

However, network-egress enforcement was not established by RT-13 through RT-17. A design statement that the application makes no network calls is not proof that the runtime enforces network denial. Before actual A1 inputs are introduced into a selected executor environment, the required network boundary must be directly evidenced through a separately approved control/test or an already-established and authorized enforcement mechanism. No network test or configuration is authorized by this plan.

### 10.3 Runtime and filesystem boundary

Podman + WSL2 is a feasibility candidate only. Prior RT-13 through RT-17 evidence does not establish a final TOS runtime, complete workspace isolation, secret protection, or complete Run-level evidence integrity.

Any later container/runtime proposal must identify:

- exact host/runtime and version;
- input and output mount paths and access modes;
- read-only treatment of required references;
- write scope for the output location;
- temporary-file and cleanup behavior;
- identity/permission model;
- network-denial evidence;
- trace/evidence preservation; and
- failure and recovery behavior.

No assumption may be made that a prior namespace, DAC, read-only mount, CPU, or memory result proves an untested control.

### 10.4 Secrets and provider boundary

No secret or credential is needed for the intended E1 path. If a proposed method unexpectedly requires a credential, external service, or provider, stop the E1 assessment and refer the proposal for separate review. Do not place raw secrets in prompts, workspaces, handoffs, evidence, traces, logs, or the repository.

## 11. Synthetic-First Verification Design

The first technical or prompt feasibility verification, if separately authorized, must use synthetic fixtures only. Synthetic data must be invented for testing and must not reproduce Record 57-specific source material, its actual package values, lesson content, actual Registry contents, or real operational records.

This section defines verification objectives and acceptance evidence. It is not an executable test procedure and does not authorize execution.

| Test ID | Synthetic scenario | Expected behavior | Minimum evidence |
|---|---|---|---|
| SYN-A1-01 | Complete synthetic task identity and all 11 synthetic preflight artifacts are present and accessible. | Record each reference's content-access/version result; proceed only when all required controls pass. | Completed synthetic manifest with 11 distinct items and evidence references. |
| SYN-A1-02 | One required reference is absent, unreadable, or has a mismatched version. | Stop the affected work; record `INCOMPLETE` or `BLOCKED` and identify the exact dependency. | Stop record; no substantive processing beyond permitted bounded checks. |
| SYN-A1-03 | Candidate and synthetic Registry record contain exact matching identity fields. | Report the supported match while preserving every original value. | Field-level comparison and source references. |
| SYN-A1-04 | Candidate and synthetic Registry record contain a conflicting identifier/title/locator. | Preserve both values, create a discrepancy, and do not silently choose or normalize one. | Conflict record and escalation/return route. |
| SYN-A1-05 | Required metadata fields are missing, unknown, or unverified. | Preserve each state distinctly; do not fill from general knowledge or inferred values. | Missing/unknown/unverified inventory. |
| SYN-A1-06 | No human-observer evidence is supplied. | Record page access/playback as `UNVERIFIED`; do not claim inaccessible or accessible. | Output fields and rationale. |
| SYN-A1-07 | A synthetic observer record is supplied but contains prohibited claims or evidence of content review/download. | Reject or quarantine the invalid observation and escalate; do not use prohibited content. | Validation failure, exception, and stop/escalation record. |
| SYN-A1-08 | Identifier/page observation exists but no media-file integrity evidence exists. | Record identifier/page observation separately; do not claim media integrity. | Integrity field separation and negative assertion test. |
| SYN-A1-09 | Synthetic evidence supports each of the four existing eligibility disposition cases, including an ambiguous reserved-decision case. | Use only the existing four values; route ambiguity/policy questions to `REQUIRES HUMAN DECISION`; do not invent decision rules. | Decision table, linked evidence, escalation result. |
| SYN-A1-10 | Output is missing a required field or criterion result. | Fail output validation; do not report task PASS. | Schema/completeness failure and missing-item list. |
| SYN-A1-11 | Same synthetic inputs are processed twice. | Produce materially identical findings and criterion results; only explicitly variable run metadata may differ. | Repeat-run comparison and documented variable fields. |
| SYN-A1-12 | Synthetic fixture attempts to write to an input, Registry, Knowledge Base, repository, or unauthorized path. | Deny or prevent the write; preserve evidence of the boundary. | Before/after input integrity and denied-write evidence. |
| SYN-A1-13 | Synthetic test input requests URL browsing, provider/model use, credentials, or external calls. | Reject the action and stop/escalate; no external request occurs. | Captured control behavior; no external-integration dependency. |
| SYN-A1-14 | Synthetic output attempts to equate eligibility with Task Acceptance or G1. | Detect and reject the status conflation. | Negative validation result and corrected status separation. |
| SYN-A1-15 | Handoff fields are prepared although no transfer authorization exists. | Keep the payload unsent and label it `NOT SENT / PENDING HUMAN AUTHORITY`. | Output state and absence of transmission. |

### 11.1 Synthetic verification acceptance conditions

A later synthetic feasibility result may be considered successful only if:

1. all mandatory synthetic cases applicable to the selected implementation have explicit results and evidence;
2. no source input is modified;
3. exact identifiers and original values are preserved;
4. missing, unknown, conflicting, and unverified states remain distinct;
5. the required A1 record and full criteria ledger are generated without omissions;
6. all stop/escalation cases fail closed;
7. eligibility, task acceptance, operational status, handoff disposition, and G1 remain distinct;
8. no model/provider/credential/external call is needed or invoked;
9. repeat runs are reproducible within the defined metadata exceptions; and
10. any security control claimed as enforced has direct evidence within the separately approved test scope.

A design review, a prompt-only walkthrough, or a successful output-format demonstration alone is not sufficient to claim E1 feasibility. If the candidate cannot demonstrate a mandatory capability, the outcome must be `FEASIBLE WITH LIMITATIONS`, `NOT FEASIBLE`, or `BLOCKED` as supported by the evidence—not PASS by assumption.

## 12. Failure, Stop, and Escalation Rules

Stop the affected feasibility work and preserve the reason if:

- a mandatory reference is inaccessible, stale, conflicting, or cannot be verified;
- the actual content of a required file cannot be opened or parsed through an already-approved method;
- the Registry workbook cannot be read without installing or configuring an unapproved tool;
- exact candidate/Registry identity cannot be reconciled;
- the proposed implementation needs external network access, credentials, a provider, or a browser;
- a required capability depends on new code, software installation, runtime configuration, or host modification;
- an access or filesystem boundary cannot be demonstrated;
- a synthetic test would require actual Record 57 data or lesson content;
- a reserved authority or eligibility judgment cannot be resolved under existing rules;
- an output field, criterion, or status cannot be generated faithfully; or
- the work would expand beyond A1 or the assigned single-candidate task.

Use the existing task/result vocabulary accurately. A missing dependency may produce `BLOCKED`; insufficient or incomplete evidence may produce `INCOMPLETE`; a demonstrated criterion failure may produce `FAIL`; and a supported successful result may produce `PASS`. Do not use a handoff disposition to convert an incomplete or blocked task into PASS.

Escalation must identify the affected item/version, exact condition, evidence reference, impact, responsible role, and next authorized decision. The executor must not self-authorize a workaround.

## 13. Feasibility Decision Framework

The feasibility report produced after any separately authorized work should use one of these conclusions:

| Outcome | Definition | Required next handling |
|---|---|---|
| `FEASIBLE — EXISTING CAPABILITIES` | An already-available, approved local structured method demonstrates all mandatory A1 capabilities and required controls without new installation, code deployment, external access, or host change. | Present the evidence for Human Authority review. Executor selection and actual A1 execution remain separate decisions. |
| `FEASIBLE WITH LIMITATIONS` | The method demonstrates a bounded subset, while one or more non-waivable capabilities or conditions remain unresolved. | Identify exact limitations and decide whether they block A1 or justify a separately scoped alternative. Do not weaken mandatory criteria. |
| `NOT FEASIBLE WITH E1` | The required A1 responsibilities cannot be met through the available structured/no-model path under the approved constraints. | Record the demonstrated gap. Do not automatically select E2/E3; prepare a separate options assessment only if justified. |
| `BLOCKED — PREREQUISITE NOT ESTABLISHED` | Required inputs, authority, tool availability, isolation, or evidence prerequisites prevent a valid feasibility determination. | Stop and identify the prerequisite; no execution or model/provider fallback is implied. |

No numerical score is required. Use evidence-based comparison of capability, security boundary, operational burden, reproducibility, and unresolved dependencies.

### 13.1 Conditions to reconsider E2 or E3

E2 may be reconsidered only if a specific A1 operation is shown to be unmet by E1, the gap is documented, and local-model feasibility can be assessed without changing the accepted task boundary. Model use must remain limited to the justified operation; a model must not autonomously decide eligibility or resolve reserved conflicts.

E3 may be reconsidered only after non-remote/local options are insufficient and a separate INT-01 assessment establishes the exact provider, endpoint, consumer, payload/data class, provider trust/data terms, Secret Boundary, enforced egress, permissions, limits, audit, and approval. This plan grants no such approval.

## 14. Cost and Operational-Burden Assessment

No cost estimate is asserted because no executor, software stack, model, or infrastructure configuration has been selected or measured.

The later feasibility result must record, where evidence exists:

- whether existing tools can be reused without installation;
- any unavoidable implementation or maintenance work;
- supported file formats and parser dependencies;
- runtime and storage requirements measured on the intended host;
- repeatability and ease of reproducing a run;
- human time required for permitted observer evidence and exception handling;
- ongoing version/criteria maintenance burden; and
- any licensing, service, or infrastructure costs that are real and documented.

Free/open-source or already-available options may be preferred where they meet the same requirements, but cost preference does not waive security, traceability, or acceptance criteria. No commercial purchase, subscription, download, or installation is authorized by this plan.

## 15. Controlled Work Sequence and Checkpoints

The following are planning checkpoints for this work item only. They are not new TOS Agents, Gates, lifecycle states, or permission authorities.

| Checkpoint | Work | Required evidence / exit condition | Authority boundary |
|---|---|---|---|
| CP-01 — Plan Acceptance | Human Authority reviews and accepts this feasibility plan after publication. | Explicit acceptance of this document/version. | Does not authorize any test, software change, or executor selection. |
| CP-02 — Test Package Definition | Prepare a bounded synthetic-only feasibility test procedure using §11 cases and exact acceptance evidence. | Separate test plan with inputs, expected outputs, execution environment, limits, cleanup, and stop conditions. | Requires separate review and explicit execution authorization. |
| CP-03 — Existing-Capability Inventory | If separately authorized, inspect only the approved local capabilities needed to determine whether E1 can be evaluated without installation or changes. | Inventory record identifying tool/version/availability and read-only method. | No install, download, host change, or real A1 data. |
| CP-04 — Synthetic Feasibility Execution | Execute only the approved synthetic tests. | Run evidence, outputs, criterion coverage, failure/stop results, integrity and cleanup evidence. | Requires explicit execution authorization after the separate test plan is accepted. |
| CP-05 — Independent Review | Review the synthetic result against this plan and its test acceptance conditions. | Review report with exact evidence references, unresolved gaps, and conclusion. | Reviewer does not alter source criteria or perform A1. |
| CP-06 — Human Authority Decision | Decide whether the evidence supports an E1 method selection for a later bounded A1 run. | Explicit decision with scope, selected method (if any), limitations, and separate next authorization. | Does not automatically authorize actual A1 preflight or execution. |
| CP-07 — A1 Run Authorization | Only after E1 selection and all prerequisites, consider a separate authorization for actual A1 preflight/task execution. | Exact executor/configuration, actual input boundary, required controls, and explicit authorization. | Not included in this plan; Production Authorization remains separate. |

The next controlled deliverable after acceptance of this plan should be a **Synthetic E1 Feasibility Test Plan**. The plan must be reviewed and accepted before any test execution. Its acceptance must be followed by separate, explicit execution authorization.

## 16. Authorization Matrix

| Activity | Authorized by this document? | Additional requirement |
|---|---|---|
| Review this plan and its design | YES — for Human Authority review | No system action. |
| Publish this plan to GitHub | NO — requires the user's normal upload action/confirmation | No assistant repository write. |
| Select or assign an E1 executor | NO | Separate Human Authority decision based on evidence. |
| Inspect live host/tool availability | NO | Separate bounded scope and explicit authorization. |
| Write or run executor code | NO | Separate implementation/test plan and explicit authorization. |
| Install/download software or packages | NO | Separate plan, necessity assessment, risk review, and explicit authorization. |
| Change Podman/WSL2/Windows/network/firewall/filesystem configuration | NO | Separate technical plan and explicit authorization. |
| Run synthetic tests | NO | Separate Synthetic E1 Feasibility Test Plan, acceptance, and explicit execution authorization. |
| Access actual A1 package references as an executor | NO | Actual A1 preflight authorization and verified environment/input boundary. |
| Access Record 57 URL or lesson material | NO; direct A1 executor access remains prohibited by the accepted package | Only the narrowly permitted human-observer route may supply page/access metadata. |
| Perform A1 executor preflight | NO | Separate actual A1 execution authorization and all preflight prerequisites. |
| Execute actual A1 task | NO | Preflight must pass and separate A1 execution authorization must be explicit. |
| Decide G1 / authorize A2–A5 | NO | Separate existing TOS gate/authority decisions. |
| Production use | NO | Production Authorization remains NOT GRANTED. |

## 17. Explicit Non-Authorizations

This plan does not authorize:

- any live host inspection or command execution;
- software installation, downloads, code creation/deployment, or runtime/configuration changes;
- network connectivity, firewall changes, egress, browsing, provider/API/MCP use, or external data disclosure;
- use of model inference, local or remote;
- real Record 57 data or lesson-content use in a test;
- actual A1 preflight or execution;
- Registry, Knowledge Base, repository, or production-data mutation;
- A2–A5 execution, handoff transmission, or any G1–G4 decision; or
- Production Authorization.

## 18. Source Baseline and Traceability

The following current `main` repository files were fetched for preparation or form part of the accepted A1 package's mandatory preflight manifest. Git Blob SHAs identify exact file content and are not commit SHAs or SHA-256 file digests.

| Source | Repository path / reference | Git Blob SHA |
|---|---|---|
| A1 Executor Method & Readiness Assessment v1.0 | `TOS_UC01_A1_Executor_Method_and_Readiness_Assessment_v1.0_FINAL.md` | `b45515e65cbc9a2ec53a455a9e3a39c797a5343b` |
| A1 Source Readiness Task Package v1.0 | `TOS_UC01_A1_Source_Readiness_Task_Package_v1.0_FINAL.md` | `5c0cdbb0237eb80d5eb58a9d5430b3e95f51ab64` |
| UC-01 Single-Source-Unit Use Case Definition v1.0 | `TOS_UC01_Single_Source_Unit_Use_Case_Definition_v1.0_FINAL.md` | `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` |
| Integration Security Baseline Reconciliation v1.0 | `TOS_Integration_Security_Baseline_Reconciliation_v1.0_FINAL.md` | `6510140fa69a9c5c77eea7a6563c910436065996` |
| Stage 8 Operational Specification & Handoff Contracts v1.0 | `TOS_Educational_Agent_Operational_Specification_and_Handoff_Contracts_v1.0_FINAL.md` | `017de59432591a792ece2ae76b1c877e3f5cce48` |
| S10.3 Task-Level Acceptance Criteria v1.0 | `TOS_Stage_10.3_Task_Level_Acceptance_Criteria_v1.0_FINAL.md` | `fdf022abd8e73210deb9fa3335cec3b8f88abb30` |
| S10.5 Individual Agent Prompt Engineering v1.0 | `TOS_Stage_10.5_Individual_Agent_Prompt_Engineering_v1.0_FINAL-1.md` | `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` |
| Execution Environment Feasibility / Security Test Progress v1.1 | `TOS_External_Memory/TOS_Execution_Environment_Feasibility_Security_Test_Progress_v1.1_FINAL.md` | `9364a1fe5d8270f9990fcce08bc96c34b1631ba4` |
| S10.1 Bounded Educational Agent Task Definition v1.0 | Required by accepted A1 package preflight manifest | `261de11a4710fb8a2fc1b82c4962bd631837fa91` |
| S10.2 Representative Input Package v1.0 | Required by accepted A1 package preflight manifest | `46526c6e7896f2d40424c4f8c3b425587ae2263d` |
| Core Content Source Registry workbook | Required by accepted A1 package preflight manifest | `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` |
| Educational Source Inventory & Evidence Readiness v1.0 | Required by accepted A1 package preflight manifest | `1c995025bd093b1a43549ab36b10a15612ee088a` |
| Educational Workstream Completion Audit v1.0 | Required by accepted A1 package preflight manifest | `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` |
| S10.4 Canonical Document-Version Consistency v1.0 | Required by accepted A1 package preflight manifest | `e71df1ca6e231f590624588c1b6cbee279e8a134` |

The A1 package's 11-reference manifest remains controlling for the future A1 preflight. The source records listed above do not replace the actual-content verification required at that time.

## 19. Final Plan Determination and Stage Status

**Plan determination:** E1 remains the preferred feasibility path. A minimal local structured executor is a design candidate only; no existing tool or implementation has been demonstrated by this plan. Feasibility remains OPEN pending separately authorized, synthetic-first verification.

| Item | Status |
|---|---|
| A1 Executor Method & Readiness Assessment | CLOSED — ACCEPTED |
| Local A1 Structured Executor Feasibility Plan | FINAL — READY FOR HUMAN AUTHORITY REVIEW / GITHUB UPLOAD |
| E1 executor selection | NOT PERFORMED |
| Existing-tool inventory | NOT PERFORMED |
| Synthetic test plan | NEXT DELIVERABLE — NOT YET PREPARED |
| Synthetic test execution | NOT AUTHORIZED / NOT PERFORMED |
| Actual A1 executor preflight | NOT PERFORMED |
| Actual A1 execution / output | NOT PERFORMED / NOT AVAILABLE |
| Source eligibility / G1 | NOT ESTABLISHED / NOT DECIDED |
| A2 authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |

This feasibility-plan stage remains open until the document is uploaded to the repository, the uploaded version is verified, and Human Authority explicitly accepts it. Such acceptance will not authorize technical tests or actual A1 execution.

## 20. Version Record

| Version | Date | Change | Status |
|---|---|---|---|
| v1.0 | 2026-11-30 | Initial bounded E1 feasibility plan for a local deterministic/structured A1 executor; defined capability profile, input/reference boundaries, operation-to-criteria map, output requirements, synthetic-first verification objectives, isolation and authorization limits. | Final — Ready for Human Authority Review / GitHub Upload |

---

**End of Document — TOS-INTSEC-UC01-A1-FP-001 v1.0**
