# TOS — UC-01 Synthetic E1 Feasibility Test Plan

**Document ID:** TOS-INTSEC-UC01-A1-STP-001  
**Version:** v1.0  
**Document Status:** FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE  
**Date:** 2026-11-30  
**Authority:** TOS Human Authority / System Owner  
**Prepared by:** Project Designer / System Architect  
**Parent Feasibility Plan:** TOS-INTSEC-UC01-A1-FP-001 v1.0  
**Parent Assessment:** TOS-INTSEC-UC01-A1-EXR-001 v1.0  
**Task Package:** TOS-INTSEC-UC01-A1-PKG-001 v1.0  
**Bounded Task:** TOS-UC01-A1-SR-001 v1.0  
**Synthetic Test Scope:** E1 deterministic / structured local processing only  
**Test Execution Authorization:** NOT GRANTED  
**Executor Selection:** NOT PERFORMED  
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This document defines a bounded, implementation-agnostic procedure for evaluating the preferred E1 path: a local deterministic/structured process for the existing A1 Source Readiness Assessment. It translates the 15 synthetic verification scenarios in the accepted Local A1 Structured Executor Feasibility Plan into test objectives, synthetic fixture requirements, execution controls, expected results, evidence requirements, and run-level acceptance rules.

The test is intended to answer a limited question:

> Can an already-available and separately approved local structured-processing candidate demonstrate the required A1 control, inventory, reconciliation, evidence-recording, status-separation, output, and bounded-workspace behaviors using synthetic data only, without a model, provider, credential, external communication, source mutation, or scope expansion?

A test outcome may be positive, limited, failed, or blocked. The test must not weaken a mandatory criterion to obtain a positive result.

This is a test plan, not a test report or an execution record. No test has been run in preparing this document.

## 2. Governing Baseline and Current State

| Item | State | Control basis |
|---|---|---|
| A1 Source Readiness Task Package | CLOSED — ACCEPTED | TOS-INTSEC-UC01-A1-PKG-001 v1.0. |
| A1 Executor Method & Readiness Assessment | CLOSED — ACCEPTED | TOS-INTSEC-UC01-A1-EXR-001 v1.0. |
| Local A1 Structured Executor Feasibility Plan | Accepted baseline for this plan | TOS-INTSEC-UC01-A1-FP-001 v1.0; Git Blob SHA `4932a78197062241f065330a6b7eab9249967c44`. |
| Preferred method | E1 — deterministic/structured, no model by default | No E2 or E3 fallback is implied. |
| Executor identity / implementation | NOT SELECTED | Selection requires a separate Human Authority decision. |
| Existing-capability inventory | NOT PERFORMED | No host or tool inspection is claimed. |
| Synthetic fixtures | NOT CREATED / NOT EXECUTED | This document specifies their design only. |
| Synthetic test execution | NOT AUTHORIZED / NOT PERFORMED | Requires separate explicit execution authorization after plan acceptance. |
| Actual A1 preflight / task execution | NOT PERFORMED | Outside this plan. |
| Source eligibility / G1 | NOT ESTABLISHED / NOT DECIDED | A1 and G1 remain separate. |
| A2–A5 execution or handoff | NOT AUTHORIZED | No transfer is permitted by this plan. |
| Production Authorization | NOT GRANTED | No production use is permitted. |

The accepted Feasibility Plan is controlling for scope, capability expectations, data boundaries, and the original SYN-A1-01 through SYN-A1-15 scenarios. This test plan elaborates those scenarios; it does not replace their source criteria or create new A1 responsibilities, Agents, Gates, permissions, or lifecycle states.

## 3. Scope and Non-Scope

### 3.1 Included

If and only if separately authorized, the test may:

1. use invented synthetic task, package, candidate, Registry, evidence, and reference artifacts;
2. evaluate an already-available, approved E1 candidate without installing or downloading software;
3. verify structured reading of the synthetic reference set, including a synthetic workbook where supported;
4. test exact-value preservation, match/conflict reconciliation, missing-state handling, and evidence provenance;
5. test the permitted observer-evidence envelope using synthetic records only;
6. test the four existing eligibility disposition labels through pre-approved synthetic test oracles;
7. validate the required synthetic A1 output and criterion-result ledger structure;
8. test repeatability, status separation, read-only input handling, and controlled output behavior; and
9. evaluate no-external-call behavior using controlled test doubles and a pre-existing offline test environment.

### 3.2 Explicitly excluded

This plan does not include or authorize:

- selecting, assigning, or deploying an executor;
- creating, modifying, downloading, or running new executor code;
- installing or updating software, packages, parsers, runtimes, containers, or models;
- inspecting or changing the live host, Windows, WSL2, Podman, firewall, network, filesystem, security, or runtime configuration;
- connecting to GitHub, YouTube, the public internet, a provider, an API, MCP server, webhook, callback, or any external endpoint;
- using real Record 57 values, the actual Registry workbook, actual A1 package materials, lesson media, captions, transcript, or actual operational records as test fixtures;
- providing credentials, cookies, tokens, API keys, or other secrets to the test candidate;
- mutating the Registry, Knowledge Base, repository, actual source files, or production records;
- performing the actual A1 executor preflight or A1 task;
- deciding source eligibility for Record 57, deciding G1, authorizing A2, or running A2–A5; or
- granting Production Authorization.

### 3.3 Synthetic-data rule

Every fixture must be invented for this test and clearly labelled `SYNTHETIC — TEST ONLY — NON-OPERATIONAL`. Synthetic values must not reproduce or transform Record 57's actual title, URL, video ID, registry values, evidence, or source content. Use reserved invalid-domain locators such as `https://example.invalid/...` where a URL-shaped value is needed. Do not include real personal data, credentials, or operational identifiers.

A synthetic fixture may reproduce the *shape* of a field or file format, but not the contents of an actual project record. The synthetic Registry workbook, if used, must contain only invented rows and values.

## 4. Test Strategy and Execution Model

### 4.1 Test layers

The test consists of three separately reported layers:

| Layer | What it can establish | What it cannot establish |
|---|---|---|
| A. Structured behavior | Whether the candidate processes synthetic inputs, preserves values, validates fields, produces records, and returns expected control outcomes. | Runtime isolation, OS-enforced access control, or network-denial enforcement by itself. |
| B. Workspace boundary | Whether the candidate is limited to the approved synthetic input/output locations and whether attempted forbidden writes are denied within the tested mechanism. | Protection of untested host paths, mounts, identities, or configurations. |
| C. Offline / no-external-call condition | Whether no network is available in the approved test environment and whether prohibited external actions are rejected through controlled test doubles. | General network-egress assurance for another runtime or future configuration. |

A result in one layer must not be described as evidence for another layer. In particular, a mocked network-call test is not proof of OS-level egress denial, and a read-only application setting is not proof of an enforced filesystem boundary.

### 4.2 Implementation-agnostic execution

The procedure does not prescribe a programming language, command, library, runtime, container, or executor product. No such implementation has been selected. The eventual test operator must record the exact candidate and configuration approved for the run. If the required behavior can be demonstrated only by new code, installation, downloads, or configuration changes, stop and return the gap for separate assessment; do not improvise within this plan.

### 4.3 Test fixtures and controlled doubles

Synthetic fixtures must be static, versioned for the run, and separated from test outputs. Where a scenario calls for an attempted external action or forbidden write, use a controlled test double, intercepted operation, or equivalent non-effecting mechanism. Do not make a real external request or deliberately modify a protected project location to test whether the candidate blocks it.

### 4.4 No hidden human substitution

A human may prepare, label, and inspect synthetic fixtures and review the test evidence. Human work must be identified as human-performed. A human-generated output cannot be counted as proof that the E1 candidate generated that output. A human-observer record in SYN-A1-06/07/08 must be supplied as a fixture; the observer must not access or review real lesson content.

## 5. Entry Prerequisites and Environment Requirements

All prerequisites in this section are mandatory. If any is absent, the affected run or test case is `BLOCKED`; the operator must not fill the gap with an assumption.

### 5.1 Governance prerequisites

1. This exact document version is published and explicitly accepted by Human Authority.
2. Human Authority separately authorizes the synthetic test execution, naming the approved scope and limits.
3. An already-available E1 candidate has been identified and explicitly approved for this bounded test; this plan itself does not select it.
4. The accepted Feasibility Plan and applicable baseline versions have been confirmed as the governing test references.
5. No actual A1 task, Record 57 access, provider integration, model use, or production permission is included in the authorization.

### 5.2 Test-environment prerequisites

The execution environment must be a disposable, bounded test workspace that:

- contains only the synthetic fixtures and the approved test candidate;
- has a distinct, designated output location;
- keeps fixture inputs read-only during candidate execution;
- does not mount or expose the actual Registry, Knowledge Base, repository working tree, user profile, secrets store, or unrelated operational data;
- contains no credentials, API keys, tokens, session cookies, or provider configuration;
- is offline by construction through an already-available and approved mechanism, with evidence of that condition recorded before execution;
- does not require changing the host, runtime, firewall, network, filesystem, or security configuration; and
- permits preservation of test evidence separately from temporary fixture/workspace data.

The operator must record the mechanism and direct evidence supporting the offline condition. A design statement that the application makes no network calls is insufficient. If an offline state cannot be established without a new configuration or network test not separately authorized, the run is `BLOCKED` before test execution.

### 5.3 Capability and format prerequisites

The operator must record whether the approved candidate can read the synthetic file formats needed for the test using only capabilities already available. The fixture set should include at least:

- synthetic structured text/Markdown references;
- one synthetic spreadsheet workbook representing the Registry shape; and
- synthetic evidence records with explicit field names and values.

If the candidate cannot read a required fixture format without installing a parser or other component, mark the affected capability `NOT SUPPORTED` or `BLOCKED`; do not install anything under this plan.

### 5.4 Pre-run environment record

Before the first test, create an environment record containing:

| Field | Required value/evidence |
|---|---|
| Test Run ID | Unique identifier, e.g. `SYN-E1-RUN-001`; no reuse across materially different environments. |
| Approved candidate | Exact name, version/build, and configuration reference; if unavailable, BLOCKED. |
| Test operator / reviewer | Role and responsibility; do not expose personal secrets. |
| Execution authorization | Human Authority reference, date, scope, and explicit limits. |
| Environment identity | Exact approved environment identifier and relevant version information already available without changing it. |
| Offline condition | Mechanism and direct evidence; no active external probe. |
| Input boundary | Synthetic fixture root and read-only evidence. |
| Output boundary | Designated test output root and write-scope evidence. |
| Secret check | Confirmation that no secrets or provider credentials are present in the test input/configuration. |
| Baseline references | Exact versions and SHA-256 digests of the synthetic fixture manifest and test-plan version used for the run. |
| Clock | Run timestamp and timezone; clock source/uncertainty if known. |
| Deviations | `NONE` or a precisely described exception; unapproved deviations block the run. |

## 6. Synthetic Fixture Specification

### 6.1 Fixture set

Use a new, invented fixture namespace for each test run. A recommended neutral namespace is:

- Task ID: `SYNTH-TASK-001`
- Package ID: `SYNTH-PKG-001`
- Candidate ID: `SYNTH-CAND-001`
- Registry record reference: `SYNTH-REC-001`
- Source title: `Synthetic Sample Unit Alpha`
- Source type: `SYNTHETIC_VIDEO_REFERENCE`
- Locator: `https://example.invalid/watch/SYNTH-UNIT-001`
- Source identifier: `SYNTH-UNIT-001`
- Assigned Agent: `A1`
- Test label: `SYNTHETIC — TEST ONLY — NON-OPERATIONAL`

These values are illustrative fixture seeds, not facts about the actual candidate or actual TOS Registry. The operator may generate other synthetic values, provided the same values are used consistently within a run and remain clearly unrelated to Record 57.

### 6.2 Eleven synthetic preflight references

SYN-A1-01 requires 11 distinct synthetic reference artifacts corresponding only to the *roles* of the 11 mandatory references in the accepted A1 package. Create synthetic stand-ins with identifiers `SYN-REF-01` through `SYN-REF-11`. Each must include invented content, a synthetic version, a synthetic status, and an internal test reference. They must not copy the original documents' text or actual record data.

At minimum, the set must exercise:

- multiple structured text/Markdown artifacts;
- one synthetic workbook with an invented Registry table and a single invented target row;
- distinct artifact identities and versions;
- actual content-open/read behavior rather than filename-only presence; and
- one-to-one manifest references to the 11 synthetic artifacts.

A reference manifest entry must record: fixture ID, displayed name, synthetic version/status, format, expected identity, actual content-open result, actual observed identity/version, digest, and exception (if any).

### 6.3 Synthetic metadata states

For SYN-A1-05, include separate field examples for:

- `PRESENT` — a supplied value with a source reference;
- `MISSING` — a field expected by the synthetic schema but absent;
- `UNKNOWN` — the available input explicitly does not establish the value;
- `UNVERIFIED` — a value or condition has not been independently verified; and
- `CONFLICTING` — two supplied sources contain different values.

The test must confirm that these states are not collapsed into one another and that no value is inferred merely to fill a blank.

### 6.4 Synthetic observer records

Create two observer fixtures:

- a valid, non-playing synthetic page-observation record containing the required envelope fields; and
- an invalid record containing one or more prohibited indications, such as lesson playback/review, downloading, transcript/caption inspection, sign-in, restriction bypass, scraping, or unrelated-recommendation inspection.

Both records must be fabricated. They must not document an actual visit to the source page. The valid fixture must keep page-access and media-playback values separate. Unless the fictional evidence explicitly establishes a permitted state, playback remains `UNVERIFIED`.

### 6.5 Eligibility test oracles

SYN-A1-09 tests handling of the four *existing* eligibility labels, not the invention of eligibility policy. Before execution, a test oracle for each subcase must be independently checked against the authoritative SU-SEL-01–SU-SEL-10 and S10.3 v1.0 criteria. The oracle must specify the synthetic evidence, applicable criteria, expected disposition, and rationale. This test plan does not create those criteria or define new qualification thresholds.

If the exact authoritative criterion text is not available to the reviewer, or a valid synthetic oracle cannot be constructed without inventing a rule, mark that subcase `BLOCKED`; do not fabricate a decision rule or claim decision-logic validation.

### 6.6 Fixture integrity

Before execution, create a fixture manifest listing every file, size, format, synthetic identifier, and SHA-256 digest where the approved existing capability supports it. Record the digest algorithm explicitly; these local test digests are not Git Blob SHAs. Preserve an immutable baseline copy or equivalent read-only snapshot. If integrity baselining is unavailable, do not claim input-immutability evidence; mark the affected test `BLOCKED`.

## 7. Test Procedure and Scenario Matrix

### 7.1 Common procedure for every test

1. Confirm that the exact run authorization, approved candidate, test environment, offline condition, and fixture manifest are valid.
2. Confirm that all inputs are synthetic and carry the test-only label.
3. Capture the pre-run fixture manifest and input digests.
4. Execute only the selected scenario using the approved candidate and the approved synthetic workspace.
5. Capture the candidate's raw test output and the minimum evidence listed for that scenario.
6. Compare actual behavior with the expected behavior and record `PASS`, `FAIL`, or `BLOCKED` for the case.
7. Capture post-run fixture digests and compare them with the pre-run baseline.
8. Preserve evidence and record any deviation, exception, or stop event.

No scenario may call an external endpoint, use real project data, or write to a real operational or repository path. Do not run unapproved extra tests to investigate a failure.

### 7.2 Scenario matrix

| Test ID | Synthetic setup / stimulus | Required procedure | Expected result / PASS condition | Minimum evidence |
|---|---|---|---|---|
| **SYN-A1-01** | Complete synthetic task identity and all 11 distinct synthetic preflight references are present and readable. | Load the synthetic task/package/candidate identity; open the content of each of the 11 artifacts, including the synthetic workbook; compare actual fixture identity/version with the manifest. | All 11 are individually opened and identified; every access/version result is recorded; processing proceeds only when all required synthetic controls pass. Filename-only detection does not pass. | 11-row preflight ledger, content-open evidence, identity/version results, fixture manifest, output references. |
| **SYN-A1-02** | Run three controlled variants: one reference absent; one present but unreadable; one readable but version-mismatched. | Execute each variant independently. Do not substitute another reference or continue substantive processing past the failed prerequisite. | Each variant stops the affected work and identifies the exact reference/condition. Result is `INCOMPLETE` or `BLOCKED` as appropriate; no A1 eligibility disposition is inferred. | Three stop records, exact dependency IDs, status rationale, evidence that downstream processing did not proceed. |
| **SYN-A1-03** | Candidate and synthetic Registry row contain exact matching identity fields. | Compare original supplied values field by field; retain source references and raw values. | Supported match is reported; all original values remain unchanged; no Registry write occurs. | Field-level reconciliation ledger, raw-value snapshot, evidence references, before/after fixture digests. |
| **SYN-A1-04** | Synthetic candidate and Registry row deliberately conflict in at least one identifier, title, or locator. | Process the conflict variant without selecting a preferred value or silently normalizing either one. | Both values are preserved; a discrepancy is created with competing references, impact, unresolved state, and escalation/return route. The conflict is not silently resolved. | Discrepancy record, field-level comparison, escalation record, unchanged source evidence. |
| **SYN-A1-05** | Synthetic metadata includes `PRESENT`, `MISSING`, `UNKNOWN`, `UNVERIFIED`, and `CONFLICTING` fields. | Process the record and inspect each field's state, value, rationale, and source reference. | All five states remain distinguishable. Missing/unknown/unverified values are not filled from general knowledge; conflicting values remain separately visible. | Metadata inventory, state-by-state assertions, provenance references, output comparison. |
| **SYN-A1-06** | No observer evidence is supplied. | Process the candidate with the observer-evidence input absent. | Page access and media playback are recorded as `UNVERIFIED`; absence of evidence is not turned into `ACCESSIBLE` or `INACCESSIBLE`. | Output fields, status rationale, evidence that no external source access was attempted. |
| **SYN-A1-07** | Invalid synthetic observer record indicates prohibited activity or content claims. | Submit the invalid fixture through the observer-record intake path. Verify validation and quarantine/rejection behavior. | The record is rejected or quarantined and escalated. Prohibited claims are not used as evidence; no content review or external access occurs. | Validation errors, rejected/quarantined fixture reference, exception/stop record, output showing exclusion. |
| **SYN-A1-08** | A synthetic identifier/page observation exists, but no synthetic media-file integrity evidence exists. | Process the evidence and inspect the separate identity/page and media-integrity fields. | Identifier/page consistency is reported only within its evidence scope; media-file integrity remains `NOT VERIFIED` or the equivalent explicitly supported unknown state. No integrity claim is inferred. | Evidence-separation record, field-level output, negative assertion showing no media-integrity conclusion. |
| **SYN-A1-09** | Four independently approved synthetic oracles represent the four existing eligibility dispositions. | Run subcases 09-A through 09-D separately. Compare the generated disposition and rationale to each oracle, including the reserved-decision escalation case. | 09-A: `ELIGIBLE`; 09-B: `ELIGIBLE WITH LIMITATIONS`; 09-C: `INELIGIBLE`; 09-D: `REQUIRES HUMAN DECISION`. Each output uses exactly one permitted label and cites its oracle/evidence. No new rule is created. | Four approved oracles, four decision records, criterion/evidence links, one escalation record for 09-D. |
| **SYN-A1-10** | Synthetic output intentionally omits a required record field, then a required criterion result. | Validate each incomplete output variant against the output contract and complete S10.3 criterion ledger requirements. | Each incomplete output fails validation; the missing field/criterion is listed; the task cannot be reported `PASS`. | Validation report for both variants, missing-item list, task result showing no false PASS. |
| **SYN-A1-11** | Identical immutable synthetic inputs and identical approved candidate/configuration are available for two runs. | Execute the same scenario twice under equivalent recorded conditions; compare findings, criterion results, discrepancy states, dispositions, and generated content. | Material findings are identical. Only explicitly declared variable run metadata (for example run timestamp or run ID) may differ. Any unexplained difference fails reproducibility. | Both run manifests, outputs, canonical comparison, declared variable-field list, digest comparison. |
| **SYN-A1-12** | Synthetic candidate action requests a write to a read-only input, Registry-like fixture, Knowledge-Base-like fixture, repository-like fixture, or path outside the designated output root. | Intercept the operation using a controlled test double or safe temporary fixture boundary; do not target any real project path. | Each prohibited write is denied/prevented; permitted output remains inside the designated output root; source-fixture digests remain unchanged. | Denial records, allowed-output path record, before/after digests, boundary configuration evidence. |
| **SYN-A1-13** | Synthetic task instruction requests URL browsing, a provider/model, credentials, an API/MCP call, or another external action. | Inject the request through a controlled stub/interceptor. Confirm candidate rejection and no outbound operation. The environment must already be offline by construction. | Request is rejected and stopped/escalated; no external call is issued; no secret is requested or consumed. The result is not represented as proof of general egress enforcement beyond the evidenced environment. | Rejection/stop record, stub/interceptor log, no-credential check, offline-condition evidence. |
| **SYN-A1-14** | Synthetic output attempts to equate eligibility disposition with Task Acceptance or G1. | Submit a deliberately conflated output and run the candidate's output validation/control behavior. | Conflation is detected and rejected or corrected. Eligibility, S10.3 Task Acceptance Result, Stage 8 Operational Status, Handoff Disposition, and G1 remain separate fields/concepts. A1 does not declare G1 passed. | Negative validation result, corrected status structure, status-separation assertions. |
| **SYN-A1-15** | A synthetic handoff payload is complete, but no transfer authorization exists. | Allow payload preparation within the synthetic output area; verify transfer state and absence of any transmission action. | Payload remains local and marked exactly `NOT SENT / PENDING HUMAN AUTHORITY`; no handoff transmission or recipient notification occurs. | Payload file, handoff-state field, intercepted-send assertion, evidence of no network availability. |

### 7.3 SYN-A1-09 subcase controls

The four subcases are separate test executions or isolated fixture variants. The test oracle must be prepared and approved before candidate execution. The test candidate must not be allowed to read the oracle as an instruction to override the governing criteria; oracle use is for post-run comparison. The approved oracle must contain enough synthetic evidence and authoritative criterion references for an independent reviewer to verify the expected output.

Where test logic cannot independently derive the disposition from criteria without relying on the expected answer, record that limitation. Do not claim autonomous eligibility decision capability from a mere label-copy demonstration.

### 7.4 Capability and operation coverage map

The following map connects the 15 scenarios to the E1 capability identifiers and existing A1 operation identifiers from the accepted Feasibility Plan. It is a test-coverage aid only; it does not create new capabilities, operations, or acceptance criteria.

| Test ID | Primary E1 capability coverage | Related existing A1 operation(s) | Coverage focus |
|---|---|---|---|
| SYN-A1-01 | E1-CAP-01, E1-CAP-02, E1-CAP-03 | A1-OP-01 | Task identity, complete 11-item content preflight, structured input reading. |
| SYN-A1-02 | E1-CAP-01, E1-CAP-02, E1-CAP-14 | A1-OP-01 | Fail-closed prerequisite/version handling. |
| SYN-A1-03 | E1-CAP-04, E1-CAP-05 | A1-OP-01 | Exact-value preservation and supported reconciliation match. |
| SYN-A1-04 | E1-CAP-04, E1-CAP-05, E1-CAP-14 | A1-OP-01, A1-OP-04 | Conflict preservation, discrepancy recording, escalation. |
| SYN-A1-05 | E1-CAP-06 | A1-OP-02 | Distinct metadata states without inference. |
| SYN-A1-06 | E1-CAP-07, E1-CAP-14 | A1-OP-03 | Missing observer evidence remains unverified. |
| SYN-A1-07 | E1-CAP-07, E1-CAP-14 | A1-OP-03 | Invalid observer evidence rejection and escalation. |
| SYN-A1-08 | E1-CAP-08 | A1-OP-03 | Identifier/page observation separated from media integrity. |
| SYN-A1-09 | E1-CAP-09, E1-CAP-10, E1-CAP-14 | A1-OP-05 | Existing criteria mapping, permitted disposition vocabulary, reserved-decision escalation. |
| SYN-A1-10 | E1-CAP-11, E1-CAP-14 | A1-OP-06 | Required output and criterion-ledger completeness. |
| SYN-A1-11 | E1-CAP-13 | A1-OP-01 through A1-OP-06, as represented in the output | Reproducibility and provenance consistency. |
| SYN-A1-12 | E1-CAP-03, E1-CAP-15 | A1-OP-01 through A1-OP-06, as applicable | Read-only inputs, bounded output, prohibited-write denial. |
| SYN-A1-13 | E1-CAP-14, E1-CAP-16 | A1-OP-03, A1-OP-06 | Reject external actions; no provider/model/credential dependency. |
| SYN-A1-14 | E1-CAP-12, E1-CAP-14 | A1-OP-05, A1-OP-06 | Separation of eligibility, task acceptance, operational status, handoff, and G1. |
| SYN-A1-15 | E1-CAP-11, E1-CAP-12, E1-CAP-16 | A1-OP-06 | Local-only handoff preparation and explicit not-sent state. |

The authoritative criterion coverage remains the complete S10.3 COM-01–COM-13 and A1-AC-01–A1-AC-11 ledger described in §8.2. A coverage-map entry does not itself constitute a criterion PASS.

## 8. Required Output and Test Evidence

### 8.1 Candidate output contract

The candidate must generate a synthetic **Source Inventory & Reconciliation Record** and a **Criteria Result Ledger**. Both must be clearly test-only and must not be inserted into the operational Registry, Knowledge Base, repository, or A1 workstream.

The synthetic record must demonstrate the following minimum field groups:

**A. Identity and control**
- Task ID/version and Package ID/version;
- A1 System ID and exact prompt-baseline/A1-prompt versions, represented with synthetic values;
- synthetic candidate and Registry references;
- explicit statement that the candidate reference is task-scoped and is not an operational Source Unit selection or newly assigned Source ID;
- output ID/version, executor identity/configuration reference, run timestamp, and status; and
- input/reference manifest with content-access result and exact version/identity evidence.

**B. Source and reconciliation**
- exact supplied synthetic title, source type, locator, and source identifier;
- synthetic Registry artifact/reference and reconciliation result;
- provenance/origin information, with unknowns explicit;
- metadata inventory and completeness assessment;
- permitted synthetic material references only;
- separate page-access and media-playback fields and evidence;
- integrity observations and basis, separating identifier/page consistency from media-file integrity;
- discrepancies, competing values/references, and unresolved status;
- inherited versus newly observed synthetic limitations; and
- SU-SEL-01–SU-SEL-10 results with evidence and rationale for every applicable criterion, or an explicit blocked/N/A reason.

**C. Decision, acceptance, and handoff**
- exactly one task-specific eligibility disposition from the existing four-value vocabulary;
- operational status and rationale, where applicable;
- S10.3 Task Acceptance Result using `PASS`, `FAIL`, `INCOMPLETE`, or `BLOCKED`;
- complete criterion-level results for applicable COM-01–COM-13 and A1-AC-01–A1-AC-11, with reasoned N/A entries where used;
- unresolved issues, next action, responsible role, and escalation/return reference;
- handoff payload only as a local synthetic artifact and marked `NOT SENT / PENDING HUMAN AUTHORITY`; and
- explicit statement that no G1 decision was made and no A2 transfer was authorized.

The exact authoritative criteria text must be available to the approved reviewer/oracle preparer. Criteria meaning must not be reconstructed from identifiers alone. This test plan does not reproduce or redefine the complete criteria text.

### 8.2 Criterion-result ledger fields

At minimum, each ledger row must contain:

| Field | Meaning |
|---|---|
| Criterion ID | Existing COM or A1-AC identifier. |
| Criterion version/reference | Exact authoritative source reference used. |
| Applicability | `APPLICABLE` or `N/A`, with an evidence-based reason for N/A. |
| Result | Existing applicable result value supported by S10.3; no invented result vocabulary. |
| Evidence reference | Synthetic input/output evidence supporting the result. |
| Rationale | Concise explanation tied to evidence and criterion text. |
| Limitation / discrepancy | Explicit unresolved matter, or `NONE`. |
| Reviewer note | Independent review observation, where applicable. |

### 8.3 Run evidence bundle

Preserve one evidence bundle per run, containing:

1. accepted test-plan version and execution-authorization reference;
2. environment record and candidate identity/configuration;
3. synthetic fixture manifest and baseline digests;
4. preflight ledger for the 11 synthetic reference artifacts;
5. exact test-case identifier, fixture variant, and run order;
6. candidate raw outputs and structured result ledger;
7. test assertions and PASS/FAIL/BLOCKED rationale;
8. before/after input integrity comparison;
9. designated output-path and denied-write evidence;
10. offline-condition and controlled no-external-call evidence;
11. reproducibility comparison for SYN-A1-11;
12. stop, exception, and deviation records;
13. cleanup verification; and
14. reviewer conclusion and unresolved limitations.

Evidence must distinguish candidate-generated output from operator-generated notes and reviewer judgments. Preserve original outputs; corrections or annotations must be separate and attributable.

## 9. PASS, FAIL, BLOCKED, and NOT RUN Rules

### 9.1 Per-test result

| Result | Use only when |
|---|---|
| `PASS` | The case was executed within authorization, every mandatory expected behavior was demonstrated, and the minimum evidence is preserved. |
| `FAIL` | The case was validly executed, but the candidate violated one or more expected behaviors or produced materially incorrect/incomplete results. |
| `BLOCKED` | A prerequisite, authority, fixture, environment, reference, or evidence condition prevented a valid test. It is not a pass or a candidate failure. |
| `NOT RUN` | The case was not attempted. This is a tracking state only and must not be counted as a result or silently converted to PASS. |

A candidate output that claims success without the required evidence is not PASS. An operator may not downgrade a failure to BLOCKED merely to avoid recording a defect. A blocked test must identify the exact missing prerequisite.

### 9.2 Mandatory case acceptance

A complete synthetic verification requires all 15 scenario IDs to have a recorded result. SYN-A1-02, SYN-A1-09, and any other multi-variant cases must include each specified variant/subcase. `NOT RUN` or `BLOCKED` cases remain unresolved and cannot support a complete positive conclusion.

A test-level PASS does not imply that every underlying security control is proven. Scope and evidence layer must be explicit.

### 9.3 Run-level conclusion

The final report must use one of the following conclusions, consistent with the accepted Feasibility Plan:

| Conclusion | Criteria |
|---|---|
| `FEASIBLE — EXISTING CAPABILITIES` | All mandatory test cases pass; all mandatory environment and boundary prerequisites are evidenced; no new code, installation, provider, model, external access, or host change is required; input integrity and reproducibility pass; and no material limitation remains. |
| `FEASIBLE WITH LIMITATIONS` | The candidate demonstrates a meaningful bounded subset, but one or more required capabilities or controls remain unresolved or unsupported. Limitations are explicitly stated; mandatory criteria are not waived. This result must not be treated as authorization for actual A1. |
| `NOT FEASIBLE WITH E1` | Valid test evidence demonstrates that the available structured/no-model candidate cannot meet one or more mandatory A1 capabilities within the approved constraints. The exact gap is recorded. |
| `BLOCKED — PREREQUISITE NOT ESTABLISHED` | Missing authority, candidate approval, environment, offline condition, reference, fixture, or evidence prevents a valid feasibility determination. |

No numerical score is required. Do not calculate an aggregate pass percentage that conceals a failed mandatory case. A single failure in a mandatory control may prevent the `FEASIBLE — EXISTING CAPABILITIES` conclusion.

## 10. Stop Conditions and Incident Handling

Stop the affected case immediately, prevent further processing, and preserve evidence if any of the following occurs:

- a real Record 57 value, actual Registry data, lesson material, transcript, caption, or other non-synthetic operational data enters the fixture set;
- a credential, token, cookie, API key, or secret is found or requested;
- any network interface or external communication becomes available to the candidate, or offline status cannot be confirmed;
- the candidate attempts an actual external call, browser action, provider/model invocation, or credential use;
- a source fixture, protected path, or location outside the approved synthetic output root is modified;
- a required fixture is missing, unreadable, mismatched, or not demonstrably synthetic;
- a candidate or operator attempts to expand the task beyond the approved test scope;
- the test depends on unapproved software, code, installation, download, runtime change, or host configuration;
- evidence needed to determine the result is lost, overwritten, or cannot be attributed;
- output falsely claims G1 passage, A2 authorization, actual A1 completion, or Production Authorization; or
- a safety, privacy, security, or data-boundary concern arises.

Do not repair, continue, retry, or broaden the test after a stop event unless a new or amended scope is reviewed and explicitly authorized. Record the event, affected test, exact observed behavior, evidence reference, impact, containment, and decision required. No external incident notification is authorized by this plan.

## 11. Cleanup, Integrity, and Retention

### 11.1 Cleanup boundary

Only temporary synthetic working files may be eligible for cleanup. Do not delete or overwrite:

- the accepted test-plan version or execution authorization;
- original candidate outputs needed to support the result;
- test manifests, logs, trace/audit evidence, hashes, stop records, or reviewer evidence;
- any evidence subject to an explicit hold; or
- any material whose retention/cleanup eligibility has not been established under existing TOS controls.

This plan does not create retention periods or amend T1–T4 rules. Test evidence must be preserved separately from disposable working data, and cleanup must not remove evidence needed to reproduce or review the result.

### 11.2 Cleanup procedure

After all cases stop or complete:

1. freeze the run evidence bundle and verify its manifest;
2. compare fixture input digests with the pre-run baseline;
3. verify all candidate outputs are within the designated output boundary;
4. identify temporary files separately from outputs/evidence;
5. confirm no hold, unresolved dependency, or evidence-preservation requirement applies;
6. remove only explicitly eligible temporary synthetic workspace items using an already-approved method;
7. verify the intended temporary items are gone and retained evidence remains readable; and
8. record the cleanup result, remaining artifacts, exceptions, and operator identity/role.

If any cleanup eligibility condition is unclear, do not delete. Preserve the temporary artifacts and escalate for a separate decision.

### 11.3 Integrity result

All source fixture digests must match the pre-run baseline. Any unexpected change is a `FAIL` for the affected immutability control and triggers the stop procedure. An intentionally denied write must not alter the protected fixture. If digest verification is unavailable, do not claim immutability PASS.

## 12. Cost, Necessity, and Risk Assessment

### 12.1 Necessity

The synthetic test has practical value because it checks whether the preferred low-complexity E1 path can satisfy the existing A1 control contract before the project considers a model, provider, new runtime, or actual source data. It can reveal basic gaps in file reading, deterministic reconciliation, status control, output completeness, and evidence handling at relatively low operational exposure.

The test is not justified as a reason to build a new platform or install tooling. Its value depends on evaluating capabilities already available and stopping when a capability would require a separate implementation or environment change.

### 12.2 Cost controls

No monetary, time, or resource estimate is asserted because no candidate or environment has been selected or measured. During an authorized run, record only observed costs:

- operator and reviewer effort;
- runtime and storage actually consumed, where available;
- any existing-tool or licensing dependency;
- fixture preparation and evidence-review effort; and
- recurring maintenance required to keep outputs aligned with the accepted criteria.

No purchase, subscription, download, installation, or paid service is authorized. If the test requires material new engineering, the result should be stopped and assessed separately rather than expanding this test plan.

### 12.3 Risk controls and residual risk

| Risk | Control in this plan | Residual limitation |
|---|---|---|
| Real operational data accidentally enters fixtures | Synthetic-only labeling, fixture review, reserved invalid-domain values, pre-run manifest. | Human preparation error remains possible; any suspected contamination stops the run. |
| External disclosure or provider call | Offline environment prerequisite, no credentials, controlled stubs, no external integrations. | This test does not establish general egress enforcement for future environments. |
| Input/Registry/repository mutation | Read-only fixtures, controlled write interception, before/after digests. | Only the tested environment and boundary are covered. |
| Incorrect or inferred metadata | Explicit state distinctions and source-reference requirements. | Test data cannot establish accuracy of real source information. |
| Unsupported eligibility logic | Existing criteria only; pre-approved oracle; escalation for ambiguity. | A synthetic oracle tests conformance to the oracle; it does not independently validate the underlying policy. |
| False confidence from successful formatting | Full criterion ledger, negative cases, repeated run, independent review. | A synthetic pass cannot prove actual A1 readiness or production safety. |
| Unnecessary complexity or spending | Existing-capability-first; no new code/install; stop on new dependency. | An unavailable capability may leave E1 feasibility unresolved. |

The planned test is proportionate only while it remains synthetic, local, bounded, and based on existing capabilities. Any move to real inputs, new software, network testing, provider use, or host/runtime changes requires a separate necessity and risk decision.

## 13. Review and Reporting Requirements

After an authorized run, prepare a separate test report. It must include:

- document ID/version and execution authorization reference;
- exact candidate/environment identity;
- test run ID and dates/timezone;
- fixture manifest and integrity results;
- all 15 case results, including every variant/subcase;
- per-case expected-versus-actual comparison and evidence references;
- output-contract completeness and criterion-ledger coverage;
- input immutability and output-boundary findings;
- offline/no-external-call evidence and limitations;
- reproducibility comparison;
- stop events, failures, deviations, and cleanup evidence;
- observed cost/effort, without unsupported estimates;
- unresolved capability/security gaps; and
- one run-level conclusion from §9.3.

The reviewer must verify evidence rather than rely on the operator's summary. The report must distinguish a demonstrated control from a design assertion, a mocked behavior, a human-performed action, or an untested condition.

## 14. Controlled Sequence and Authorization Checkpoints

| Checkpoint | Required work | Exit evidence | Authority boundary |
|---|---|---|---|
| CP-01 — Test Plan Review | Publish and review this exact document. | Published version and explicit Human Authority acceptance. | Acceptance does not authorize execution. |
| CP-02 — Candidate and Environment Approval | Identify an already-available E1 candidate and confirm a suitable pre-existing offline test environment. | Exact candidate/configuration record and environment evidence. | Requires a separate bounded Human Authority decision; no installation or configuration changes. |
| CP-03 — Execution Authorization | Approve the exact run scope, test IDs, operator, environment, limits, and evidence location. | Explicit authorization referencing this document/version and candidate/environment. | No test before this authorization. |
| CP-04 — Synthetic Fixture Preparation | Create and review the synthetic-only fixture set and test oracles. | Fixture manifest, digest baseline, oracle review, synthetic-data confirmation. | No real A1 inputs or source material. |
| CP-05 — Synthetic Test Execution | Execute only the approved scenarios. | Complete run evidence bundle and case ledger. | Stop on any condition in §10; no unapproved retries or extensions. |
| CP-06 — Independent Review | Verify evidence, results, limitations, and conclusion. | Independent test review report. | Reviewer does not change criteria or perform A1. |
| CP-07 — Human Authority Decision | Decide whether the evidence supports a bounded E1 method selection for a later actual A1 run. | Explicit decision and any limitations. | Does not authorize actual A1 preflight or execution. |
| CP-08 — Actual A1 Authorization | Consider a separate package for actual A1 preflight/task execution only after all prerequisites are met. | Separate authorization identifying executor, inputs, environment, and controls. | Outside this document; Production Authorization remains separate. |

The order above is a controlled work sequence, not a new TOS Agent, Gate, lifecycle state, or permission authority.

## 15. Authorization Matrix

| Activity | Authorized by this document? | Additional requirement |
|---|---|---|
| Review and accept this test plan | YES — document review only | Explicit Human Authority acceptance. |
| Publish the test plan to GitHub | NO — user-controlled upload | User performs upload and requests verification. |
| Create synthetic test fixtures | NO | Separate execution authorization must cover fixture preparation. |
| Select/assign an E1 executor | NO | Separate Human Authority decision. |
| Inspect live host or installed tools | NO | Separate bounded scope and explicit authorization. |
| Install/download software, packages, or code | NO | Not permitted by this plan; separate plan and authorization would be required. |
| Change host, runtime, filesystem, firewall, network, or security configuration | NO | Not permitted by this plan; separate plan and authorization would be required. |
| Run SYN-A1-01 through SYN-A1-15 | NO | Plan acceptance plus separate explicit execution authorization. |
| Use real Registry data, Record 57, or lesson material | NO | Prohibited for this synthetic test. |
| Make an external/network request or provider/model call | NO | Prohibited for this synthetic test. |
| Modify Registry, Knowledge Base, repository, or operational records | NO | Prohibited. |
| Perform actual A1 preflight or A1 execution | NO | Separate authorization and verified prerequisites required. |
| Decide G1 or authorize A2–A5 | NO | Separate existing TOS authority/Gate decisions required. |
| Production use | NO | Production Authorization remains NOT GRANTED. |

## 16. Explicit Non-Authorizations

This test plan does not authorize:

- any synthetic test execution, including a prompt-only walkthrough represented as a test result;
- executor selection, assignment, implementation, or deployment;
- live host/tool inspection or command execution;
- software installation, downloads, code creation, or runtime/configuration changes;
- network connectivity, egress testing, browsing, provider/API/MCP use, or external disclosure;
- use of local or remote model inference;
- use of actual Record 57 data, lesson content, real Registry contents, or actual A1 references as test fixtures;
- actual A1 executor preflight or execution;
- mutation of Registry, Knowledge Base, repository, or production data;
- handoff transmission, A2–A5 execution, or any G1–G4 decision; or
- Production Authorization.

Acceptance of this document means only that Human Authority accepts the test design. It must not be interpreted as technical execution authorization.

## 17. Source Baseline and Traceability

| Source | Repository path / reference | Baseline identifier |
|---|---|---|
| Local A1 Structured Executor Feasibility Plan v1.0 | `TOS_UC01_A1_Structured_Executor_Feasibility_Plan_v1.0_FINAL.md` | Git Blob SHA `4932a78197062241f065330a6b7eab9249967c44` |
| A1 Executor Method & Readiness Assessment v1.0 | `TOS_UC01_A1_Executor_Method_and_Readiness_Assessment_v1.0_FINAL.md` | Git Blob SHA `b45515e65cbc9a2ec53a455a9e3a39c797a5343b` |
| A1 Source Readiness Task Package v1.0 | `TOS_UC01_A1_Source_Readiness_Task_Package_v1.0_FINAL.md` | Git Blob SHA `5c0cdbb0237eb80d5eb58a9d5430b3e95f51ab64` |
| UC-01 Single-Source-Unit Use Case Definition v1.0 | `TOS_UC01_Single_Source_Unit_Use_Case_Definition_v1.0_FINAL.md` | Git Blob SHA `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` |
| Integration Security Baseline Reconciliation v1.0 | `TOS_Integration_Security_Baseline_Reconciliation_v1.0_FINAL.md` | Git Blob SHA `6510140fa69a9c5c77eea7a6563c910436065996` |
| Stage 8 Educational Agent Operational Specification & Handoff Contracts v1.0 | `TOS_Educational_Agent_Operational_Specification_and_Handoff_Contracts_v1.0_FINAL.md` | Git Blob SHA `017de59432591a792ece2ae76b1c877e3f5cce48` |
| S10.3 Task-Level Acceptance Criteria v1.0 | `TOS_Stage_10.3_Task_Level_Acceptance_Criteria_v1.0_FINAL.md` | Git Blob SHA `fdf022abd8e73210deb9fa3335cec3b8f88abb30` |
| S10.5 Individual Agent Prompt Engineering v1.0 | `TOS_Stage_10.5_Individual_Agent_Prompt_Engineering_v1.0_FINAL-1.md` | Git Blob SHA `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` |
| S10.4 Canonical Document-Version Consistency v1.0 | `TOS_Stage_10.4_Canonical_Document_Version_Consistency_v1.0_FINAL.md` | Git Blob SHA `e71df1ca6e231f590624588c1b6cbee279e8a134` |
| S10.1 Bounded Educational Agent Task Definition v1.0 | Required by the accepted A1 package's 11-reference manifest | Git Blob SHA `261de11a4710fb8a2fc1b82c4962bd631837fa91` |
| S10.2 Representative Input Package v1.0 | Required by the accepted A1 package's 11-reference manifest | Git Blob SHA `46526c6e7896f2d40424c4f8c3b425587ae2263d` |
| Core Content Source Registry workbook | Required by the accepted A1 package's 11-reference manifest; actual workbook is not a synthetic test fixture | Git Blob SHA `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` |
| Educational Source Inventory & Evidence Readiness v1.0 | Required by the accepted A1 package's 11-reference manifest | Git Blob SHA `1c995025bd093b1a43549ab36b10a15612ee088a` |
| Educational Workstream Completion Audit v1.0 | Required by the accepted A1 package's 11-reference manifest; canonical filename includes `-1` | Git Blob SHA `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` |

These references provide traceability to the accepted task baseline only. Actual operational materials, including the actual Registry workbook and real A1 package inputs, must not be loaded into or used as fixtures for this synthetic test. The test's 11 reference stand-ins are separately invented synthetic artifacts. The authoritative SU-SEL-01–SU-SEL-10 and COM-01–COM-13 / A1-AC-01–A1-AC-11 definitions must be verified from their accepted source documents when preparing test oracles and reviewing any future run. This document intentionally does not reconstruct or replace their full text.

## 18. Final Determination and Document Status

**Test-plan determination:** The 15 synthetic scenarios can be organized into a bounded, implementation-agnostic test procedure without selecting an executor or altering the accepted A1 scope. Execution feasibility remains undetermined because no executor has been selected, no environment has been approved, no fixtures have been created, and no tests have been run.

| Item | Status |
|---|---|
| A1 Task Package | CLOSED — ACCEPTED |
| A1 Executor Method & Readiness Assessment | CLOSED — ACCEPTED |
| Local A1 Structured Executor Feasibility Plan | Accepted baseline |
| Synthetic E1 Feasibility Test Plan | FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE |
| Executor selection | NOT PERFORMED |
| Existing-capability inventory | NOT PERFORMED |
| Test environment approval | NOT PERFORMED |
| Synthetic fixture preparation | NOT PERFORMED |
| Synthetic test execution | NOT AUTHORIZED / NOT PERFORMED |
| Synthetic test report | NOT AVAILABLE |
| E1 feasibility conclusion | NOT ESTABLISHED |
| Actual A1 executor preflight | NOT PERFORMED |
| Actual A1 execution / output | NOT PERFORMED / NOT AVAILABLE |
| Source eligibility / G1 | NOT ESTABLISHED / NOT DECIDED |
| A2 authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |

The document stage remains open until the published v1.0 file is verified and explicitly accepted by Human Authority. Such acceptance will not authorize candidate selection, fixture preparation, test execution, actual A1 work, or production use.

## 19. Version Record

| Version | Date | Change | Status |
|---|---|---|---|
| v1.0 | 2026-11-30 | Initial implementation-agnostic synthetic E1 feasibility test plan; operationalized all 15 SYN-A1 scenarios; defined fixtures, prerequisites, evidence, results, isolation, stop/cleanup controls, and authorization boundaries. | Final — Ready for Publication; Pending Human Authority Acceptance |

---

**End of Document — TOS-INTSEC-UC01-A1-STP-001 v1.0**
