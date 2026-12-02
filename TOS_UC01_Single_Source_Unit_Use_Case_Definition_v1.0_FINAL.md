# TOS — UC-01 Single-Source-Unit Educational Workflow Definition

**Document ID:** TOS-INTSEC-UC01-DEF-001  
**Version:** v1.0  
**Document Status:** FINAL — ACCEPTED BY HUMAN AUTHORITY (2026-12-02); PUBLISHED AND VERIFIED ON MAIN  
**Date:** 2026-11-30  
**Authority:** TOS Human Authority / System Owner  
**Prepared by:** Project Designer / System Architect  
**Related Decision:** TOS-INTSEC-UC-001 v1.0  
**Related Security Baseline:** TOS-INTSEC-BR-001 v1.0  
**Production Authorization:** NOT GRANTED
**Definition Outcome:** PASS — BOUNDED UC-01 DEFINITION AND METADATA-ONLY LEAD CANDIDATE IDENTIFIED; EXECUTION READINESS NOT ESTABLISHED

---

## 1. Purpose

This final definition translates the accepted first-use-case prioritization into a bounded UC-01 specification. It defines the existing A1–A5 workflow, maps 29 operation units to the approved S10.3 criteria, distinguishes deterministic/control work from semantic/model-assisted candidates, compares the three execution paths still open, and records the result of a metadata-only screen of the existing 115-record Core Content Source Registry.

**Source-screen outcome:** Registry Record 57 — “Month 6 - Ideal Swings Conditions For Any Market” — is identified as the sole provisional lead candidate because its record contains record-specific verified-channel-result evidence and a user-supplied corrected direct URL. This is a metadata shortlist result only. Current playback/availability, actual material access, task-specific source eligibility, and authorization remain unverified. Record 57 is **not selected as the operational Source Unit**, and A1 has not been assigned or authorized to assess it.

This is a definition and metadata-screening activity only. It does not select a provider, model, endpoint, runtime, credential, or implementation. It does not authorize external connectivity, source disclosure, technical testing, Registry/Knowledge Base modification, or Agent execution.

## 2. Governing Decisions and Boundaries

### 2.1 Accepted use-case direction

UC-01 is the first business use case to define:

**Process exactly one explicitly identified and eligible educational Source Unit through the existing A1–A5 workflow, subject to existing G1–G4 controls.**

INT-01 Model Provider remains a conditional integration category. The need for a remote provider has not been established. The definition must compare a remote model, a locally available model/runtime capability, and a valid no-provider/manual or deterministic path where applicable.

### 2.2 Existing architecture remains unchanged

| Component | Existing responsibility in UC-01 | Boundary retained |
|---|---|---|
| A1 | Source Inventory & Reconciliation | Establish source identity, provenance, metadata, access/integrity observations, discrepancies, limitations, and task-specific eligibility evidence. Does not validate educational truth or modify the Registry without authorization. |
| A2 | Educational Review & Extraction | Review only authorized, accessible, eligible source material and produce source-linked Educational Records. Extraction is not validation. |
| A3 | Evidence & Knowledge Validation | Assess claims against available evidence and approved criteria; preserve supporting/contradictory evidence, uncertainty, and insufficiency. Does not establish doctrine or policy. |
| A4 | Independent QC & Coverage | Independently assess the exact in-scope outputs, evidence, traceability, completeness, and criteria. Does not produce or correctively rewrite the work it assesses. |
| A5 | Knowledge Integration & Learning Record | Prepare controlled knowledge/learning records only for exact items and versions covered by explicit valid G3 acceptance and applicable G4 controls. |

Existing Gates remain unchanged:

- **G1 — Source Readiness**
- **G2 — Educational Record and Validation Readiness**
- **G3 — Independent QC and Coverage Acceptance**
- **G4 — Controlled Knowledge Integration**

The workflow remains A1 → A2 → A3 → A4 → A5, with existing TOS orchestration and handoff controls. No sixth Agent, new Gate, new approval authority, or parallel integration subsystem is introduced.

### 2.3 Scope limits

The UC-01 boundary is one Source Unit, one task identity/version, one authorized source-material scope, and one bounded set of outputs. It excludes multiple Source Units, corpus-wide coverage, unrelated Registry remediation, full mentorship/latest-video inventory, trading decisions/signals, live-market activity, and production use.

A Source Unit must be one identifiable Registry source record together with its explicitly associated and available source materials, traceable metadata, and task-specific authorized supporting evidence. Registry presence alone does not prove accessibility, authenticity, integrity, completeness, or eligibility.

## 3. UC-01 Task Definition

### 3.1 Objective

Produce a traceable educational processing package for one eligible Source Unit, consisting of:

1. A1 Source Inventory & Reconciliation Record;
2. A2 structured Educational Record(s) and scope accounting;
3. A3 Evidence & Knowledge Validation Record(s);
4. A4 Independent QC & Coverage Report; and
5. A5 Knowledge & Learning Record preparation, only for items eligible under valid G3 acceptance and the existing G4 process.

The task result is bounded to the selected Source Unit and its inspected scope. It cannot establish full-corpus or complete ICT knowledge coverage.

### 3.2 Entry conditions

Before an operational UC-01 task could be authorized, the task package would need to identify and verify:

- Task ID and version;
- one exact Source Unit ID and Registry reference;
- source title/identity and known provenance references;
- exact material references and authorized review scope;
- actual access status and any applicable restrictions;
- applicable S10.2 P1–P6 input views and versions;
- applicable S10.3 criteria and versions;
- approved Agent assignments, dependencies, and existing handoff/Gate context;
- stop conditions and required Human Authority decisions; and
- the approved execution mode and its applicable security boundaries.

No missing value may be reconstructed from memory or inferred from a Registry count, filename, title, or prior task.

### 3.3 Exit and result boundary

The task is not accepted merely because all five Agent outputs exist. Each applicable criterion requires traceable evidence; operational status, handoff disposition, task acceptance result, and Quality Gate decision remain separate.

S10.3 task results remain PASS / FAIL / INCOMPLETE / BLOCKED. Existing Stage 8 operational statuses and handoff dispositions remain unchanged. A task PASS does not automatically pass G1–G4. A5 cannot treat an A4 report or handoff receipt as G3 approval; valid explicit G3 acceptance for the exact item/version is mandatory before accepted integration, and G4 remains separate.

## 4. Agent Operation Inventory and Preliminary Model-Inference Assessment

The table identifies operation classes implied by existing Agent responsibilities and specifications. It does not add new Agent duties. “Deterministic/control” means that the operation can be performed through structured lookup, parsing, comparison, schema validation, or controlled bookkeeping where the required source data is available. “Semantic/model candidate” means that language understanding or evidence reasoning may assist; it does not establish that a model is mandatory or authoritative.

| Agent | Deterministic / control operations | Semantic or model-assisted candidate operations | Preliminary model-inference position |
|---|---|---|---|
| **A1** | Resolve the assigned Source Unit and Registry reference; compare structured metadata fields; inventory material references; record access observations; check required metadata presence; identify exact mismatches where values are structured; build source inventory and exception lists. | Assist with parsing or normalizing unstructured metadata and surfacing possible identity/provenance conflicts for human or authorized review. | **No model by default.** First determine whether structured lookup and controlled comparison are sufficient. Any semantic assistance is optional and cannot decide eligibility or validate educational claims. |
| **A2** | Verify the A1 eligibility handoff; enumerate authorized materials; parse/segment supported files; preserve timestamps/pages/sections; assign stable record IDs; validate required output fields; account for reviewed/unreviewed/inaccessible scope. | Review educational content; identify and structure source assertions/teachings; distinguish source content from interpretation/inference; classify records under approved rules; identify ambiguity and contradictions in the reviewed material. | **Strongest model-inference candidate.** The semantic extraction work may need language-model capability, but remote-provider necessity is not established. A local model or an authorized non-provider/manual path remains to be assessed. |
| **A3** | Check claim/record IDs and source links; verify evidence references and locators exist; map criteria IDs/versions; enforce required outcome fields; preserve validation ledgers and exception states. | Compare claims with supporting and contradictory evidence; assess relevance and sufficiency; explain why evidence supports, fails to support, or is insufficient for a claim; identify unresolved conflicts. | **Model-assisted candidate.** Reasoning assistance may be useful, but a model response is not evidence or truth by itself. A3 conclusions must remain traceable to source/evidence/criteria and preserve uncertainty. |
| **A4** | Establish the QC denominator/counting unit; compare expected and observed output inventories; verify IDs, versions, locators, criterion ledgers, scope accounting, and handoff fields; perform structured completeness and consistency checks. | Independently inspect source-to-record and claim-to-evidence relationships; assess unsupported content, evidence consistency, quality, and bounded coverage. | **Conditional model-assisted candidate.** Model use is not presumed. Any use must preserve actual independence from A2/A3 production and avoid shared-context or correlated-review assumptions. A human or separate controlled review path may be needed. |
| **A5** | Verify explicit G3 decision and exact item/version coverage; check required input references; assemble approved fields; preserve provenance, evidence, validation, QC, classification, limitations, and change history; validate record structure and submit through existing G4 controls. | Optional language assistance for bounded presentation/organization of a learning record, only if approved rules require it and it introduces no new claims or changes to validated content. | **No model by default.** Prefer deterministic assembly and validation. A model must not decide G3/G4 eligibility, create doctrine, or activate/integrate outside existing authority. |

### 4.1 Operation-to-Criterion Map

The following operation IDs are temporary analytical identifiers used only to make this definition reviewable. They do not create new Agent functions, contracts, Gates, permissions, or canonical TOS identifiers. Each operation maps to existing S10.3 criteria.

| Operation ID | Agent / operation | Primary S10.3 criteria | Operation class | Model-inference position |
|---|---|---|---|---|
| A1-OP-01 | Identify the assigned Source Unit and reconcile its Registry/source identity references | A1-AC-01–03 | Structured lookup and comparison | No model by default. |
| A1-OP-02 | Assess required/available metadata and identify missing or unverified fields | A1-AC-04 | Parsing and field validation | No model by default; optional parsing assistance only for unstructured fields. |
| A1-OP-03 | Record source/material accessibility and integrity observations | A1-AC-05–06 | Access observation and integrity evidence capture | No model should infer accessibility or integrity from labels or summaries. |
| A1-OP-04 | Identify and record identity, metadata, version, or source discrepancies | A1-AC-07 | Structured comparison; optional text normalization | Model assistance may surface candidate matches only; no autonomous reconciliation of unresolved conflicts. |
| A1-OP-05 | Produce task-specific eligibility disposition and rationale from source evidence | A1-AC-08–09 | Evidence-based rule/application and controlled decision record | A model must not autonomously decide eligibility. Ambiguous or policy-dependent eligibility is stopped/escalated under existing controls. |
| A1-OP-06 | Preserve limitations and assign next action/route in the A1 output and handoff | A1-AC-10–11 | Structured record and handoff preparation | No model required by default. |
| A2-OP-01 | Verify A1 eligibility reference, authorized source scope, and exclusions | A2-AC-01–02 | Preflight and scope validation | No model required. |
| A2-OP-02 | Inspect authorized source material and establish source locators/segment boundaries | A2-AC-02, A2-AC-04 | File/media parsing and locator establishment | Parsing can be deterministic where supported; semantic segmentation may be model-assisted if justified. |
| A2-OP-03 | Extract source-attributed educational content into stable Educational Records | A2-AC-03, A2-AC-05, A2-AC-08 | Semantic extraction plus structured record generation | Strong model-inference candidate; model necessity and execution mode remain unproven. |
| A2-OP-04 | Apply approved classifications and distinguish source content from interpretation/inference | A2-AC-06–07 | Semantic classification under approved rules | Model-inference candidate; output must preserve source/interpretation distinctions and uncertainty. |
| A2-OP-05 | Detect and document ambiguity and contradictions in the reviewed material | A2-AC-09–10 | Semantic review | Model-inference candidate; detection is not permission to resolve conflicts silently. |
| A2-OP-06 | Account for reviewed/unreviewed/inaccessible portions and preserve limitations in handoff | A2-AC-11–12 | Structured accounting and handoff | No model required by default. |
| A3-OP-01 | Identify assessed claims and link them to source Educational Records | A3-AC-01–02 | Structured claim/record traceability | No model required for identity/link checks. |
| A3-OP-02 | Map supporting and contradictory evidence to claims and assess source attribution | A3-AC-03–06 | Evidence mapping and review | Mapping can be structured; relevance/contradiction assessment is a model-assisted candidate. |
| A3-OP-03 | Identify and apply the correct validation criteria and versions | A3-AC-07–08 | Criteria control plus reasoned application | Criteria identity/version checks are deterministic; application may be model-assisted but must be evidence-grounded. |
| A3-OP-04 | Assess evidence sufficiency, assign allowed validation outcome, and produce traceable rationale | A3-AC-09–12 | Evidence reasoning and controlled result recording | Model-assisted candidate; no model output is self-validating or independently authoritative. |
| A3-OP-05 | Preserve uncertainty and unresolved evidence conflicts and state next action | A3-AC-11, A3-AC-13 | Semantic review plus exception record | Model may assist detection; unresolved conflicts remain explicit and are escalated where required. |
| A4-OP-01 | Verify and declare independence from production/corrective rewriting of assessed work | A4-AC-01 | Role/provenance control | Not a model decision; must be established from task and execution history. |
| A4-OP-02 | Fix assessed scope, exclusions, exact input/output versions, and criteria versions | A4-AC-02–03 | Preflight and manifest validation | No model required. |
| A4-OP-03 | Inspect source-to-record and claim-to-evidence traceability | A4-AC-04 | Structured and evidence inspection | Automated link checks may help; any semantic review must be independent of upstream production. |
| A4-OP-04 | Review evidence consistency, classifications, and material conflicts | A4-AC-05–06, A4-AC-09 | Independent semantic/evidence assessment | Conditional model candidate; the independence method must be demonstrated, not inferred from a separate prompt alone. |
| A4-OP-05 | Compare expected and observed outputs and identify missing items | A4-AC-07–08 | Deterministic inventory comparison | No model required by default. |
| A4-OP-06 | Establish coverage scope, denominator, examined scope, and claim boundary | A4-AC-10, A4-AC-14 | Counting and scope accounting | No model required for denominator/accounting; any interpretation of coverage remains evidence-bound. |
| A4-OP-07 | Record limitations, corrective routes, and explicit QC disposition | A4-AC-11–13 | Findings synthesis and controlled disposition | Model assistance may help organize findings; A4 retains its own assessment responsibility and cannot create G3 acceptance. |
| A5-OP-01 | Verify upstream eligibility and explicit G3 acceptance for exact item/version | A5-AC-01–02 | Deterministic reference and scope validation | No model; no inference can substitute for the actual G3 decision. |
| A5-OP-02 | Preserve source, evidence, validation, classification, and limitation references | A5-AC-03–07 | Structured field mapping and integrity checking | No model required by default. |
| A5-OP-03 | Record integration rationale and create a stable Knowledge/Learning Record identity | A5-AC-08–09 | Controlled record preparation | No model by default; any optional wording support must not add or alter validated claims. |
| A5-OP-04 | Maintain version/change history and explicit governance status | A5-AC-10–11 | Deterministic change and status record | No model required. |
| A5-OP-05 | Verify G4 requirements and reserved Human Authority decisions before submission/action | A5-AC-12 | Control and approval verification | Not a model decision; A5 cannot self-approve G4 or make reserved decisions. |

### 4.2 Preliminary interpretation

The current evidence supports an operation-specific approach, not blanket access for all five Agents:

- A1 and A5 appear primarily supportable through structured/control operations for the defined responsibilities.
- A2 is the strongest candidate for language-model inference because its core work includes educational review and extraction.
- A3 may benefit from model-assisted evidence reasoning, but every assessment must remain evidence- and criteria-linked; model output cannot self-validate.
- A4 may benefit from model assistance only if its independence can be demonstrated for the actual assessment method. Using the same model/context that produced upstream outputs does not, by itself, demonstrate independent QC.

These are design hypotheses for the next decision step, not measured capability findings. The exact operation-to-model mapping remains OPEN.

### 4.3 No blanket model access

If an approved model capability is later selected, its access must be limited to individually justified operations, exact input/output fields, assigned consumer, task scope, approved endpoint/runtime, and applicable validity period. No Agent receives unrestricted model, tool, network, or file access merely because it belongs to UC-01.

## 5. Execution-Mode Decision — OPEN

Three paths remain under consideration. No path is selected in this version.

| Path | Description | What must be established | Current status |
|---|---|---|---|
| **E1 — No new model-provider integration** | Use deterministic/structured processing for control operations. Any semantic work requiring model inference remains unperformed unless an already-authorized capability is evidenced; a human-only substitute must be identified as human work, not represented as Agent execution. | Whether the full accepted task can legitimately be completed without adding a model-provider integration; which outputs remain unavailable or require separately authorized human review; whether an already-authorized model capability exists. | Not assessed to completion; no existing model capability is assumed. |
| **E2 — Local model/runtime** | Use a model capability available within a controlled local execution boundary, without assuming a remote provider. | Model/runtime feasibility on the chosen host; supported model and workload; quality against approved task criteria; isolation, resource, data, trace, and evidence controls; and whether a local service still constitutes a separately controlled integration boundary. | Not selected; runtime and model feasibility for this task not established. |
| **E3 — Remote Model Provider (INT-01)** | Send only specifically approved operation inputs to an assessed remote provider and receive outputs for controlled downstream processing. | Demonstrated need; exact provider/endpoint; provider trust and data terms; payload/DC mapping; Secret Boundary; egress enforcement; output validation; Run evidence; side-effect/operation classification; approval and stop/recovery rules. | Conditional only; no provider or endpoint selected; no connection authorized. |

### 5.1 Decision rule

Do not select E3 merely because the Agents are AI-oriented. First identify which operations cannot reasonably meet the accepted task requirements through the available non-remote paths. If only a subset requires model inference, the integration scope must cover only that subset. If local execution is viable, compare it against a remote provider using the same task-level acceptance and security requirements. If no path can satisfy the mandatory criteria, record the task as blocked/not ready rather than weakening the criteria.

### 5.2 Comparison dimensions

The later decision must compare E1–E3 on:

- ability to satisfy exact A1–A5 task outputs and S10.3 criteria;
- evidence traceability and reproducibility;
- A4 independence;
- data disclosure and data-class handling;
- Secret Boundary requirements;
- network and runtime isolation requirements;
- operational control, stop/retry/recovery behavior;
- Run-level evidence integrity;
- resource feasibility on the candidate host;
- cost and operational burden; and
- residual limitations and human review needs.

No numeric score should be assigned until evidence and comparable assumptions exist.

## 6. Integration Profile — Initial Input Register Only

This section records the information that a future Integration Profile proposal must resolve. It is not an approved or complete Integration Profile.

| Profile field | UC-01 current definition | Status |
|---|---|---|
| Integration ID / version | Not assigned; only if an integration is shown to be necessary | OPEN |
| Integration type | INT-01 only if a model-provider boundary is selected | CONDITIONAL |
| Provider / endpoint / identity | Not selected | OPEN |
| Consumer | Agent and exact operation must be named individually; not “all Agents” by default | OPEN |
| Operations | See Section 4; final operation IDs and payloads not defined | OPEN |
| Data classes | Exact payload not selected; classify each field/material before any disclosure. Source material/evidence may be DC-2; task/control data may be DC-1/DC-3 as applicable; secrets remain DC-4; trace/audit material DC-5. | OPEN |
| Credential Reference | None selected; no raw secret in prompt, workspace, handoff, evidence, trace, log, or repository | NOT AUTHORIZED |
| Permission / authorization | Must satisfy existing Human Authority, Runtime, Assignment, and integration authorization boundaries; no authorization granted here | NOT GRANTED |
| Operation impact | Determine per operation under S0/S1/S2; do not infer that read-only model inference removes data-disclosure risk | OPEN |
| Limits | Payload, rate, timeout, retry, concurrency, and cost limits require evidence-based task values | OPEN |
| Provider data policy | Retention, training/reuse, subprocessors, processing location, deletion, incident terms, and onward sharing | OPEN |
| Approval / expiry | Must be explicit in any later approved profile | OPEN |

### 6.1 Data-flow boundary

No exact input/output payload has been selected. A later specification must map each field from its source package view to a named operation and consumer, identify the output destination, classify the data, state whether minimization/redaction is required, and establish whether the payload may cross the TOS boundary. Public availability does not automatically authorize sending source material to a provider.

### 6.2 Operation impact versus data disclosure

S0/S1/S2 classification and data-disclosure review are separate controls. An operation that does not mutate TOS state may still transmit DC-2 material outside TOS. The final profile must assess both operational side effects and data boundary exposure; an S0 label must not be treated as permission to disclose data.

## 7. Required Security and Evidence Conditions

Before any real external connection or source disclosure could be considered, all applicable conditions in TOS-INTSEC-BR-001 must be satisfied and separately authorized. At UC-01 definition level, the unresolved conditions are:

1. Provider and endpoint trust assessment, if E3 is selected.
2. Exact payload and DC classification, minimization, and provider data-handling compatibility.
3. Secret access scoped to the exact consumer, service, endpoint, operation, and validity; no raw secret exposure.
4. Enforced workload-bound Network Egress controls, not merely written policy.
5. Protected workspace, Evidence, Trace, and Run-level record boundaries.
6. Runtime decision and evidence that the required controls can be enforced.
7. Actual Agent execution readiness distinguished from S10.6 synthetic tests.
8. Demonstrable A4 independence under the chosen execution arrangement.
9. Task-specific acceptance, stop, failure, retry/idempotency, cleanup, and recovery rules.
10. Human Authority acceptance of the applicable plan and a separate explicit execution authorization.

Current RT-13 through RT-17 evidence does not establish the above controls in full. This definition does not upgrade previous test results or infer control effectiveness.

## 8. Task Acceptance and Evidence Mapping

The task-specific implementation plan must preserve the accepted S10.3 criteria, not create substitutes. The initial mapping is:

| Agent | Primary criterion range | Minimum output/evidence focus | Gate boundary |
|---|---|---|---|
| A1 | A1-AC-01–11; applicable COM-01–13 | Source identity/provenance, metadata, access/integrity observations, discrepancies, explicit eligibility disposition, limitations, next action | G1 remains a separate decision |
| A2 | A2-AC-01–12; applicable COM-01–13 | Stable Educational Record IDs, source locators, attribution, classification, source/interpretation separation, scope accounting, limitations | G2 considers A2 with A3; A2 output alone does not pass G2 |
| A3 | A3-AC-01–13; applicable COM-01–13 | Claim-to-record/evidence mapping, criteria/version, supporting/contradictory evidence, sufficiency, validation outcome, uncertainty, rationale | G2 remains a separate decision |
| A4 | A4-AC-01–14; applicable COM-01–13 | Independence declaration, exact assessed inputs/scope, denominator, traceability/completeness/coverage findings, explicit QC disposition | G3 is a separate explicit decision |
| A5 | A5-AC-01–12; applicable COM-01–13 | Exact-item G3 entry verification, provenance/evidence/QC preservation, controlled Knowledge & Learning Record, change history, G4 submission | G4 remains separate; no self-approval |

For every Agent, the common S10.3 controls remain applicable where relevant: scope compliance, input traceability, output identity, required-output coverage, evidence traceability, limitation/uncertainty/conflict disclosure, version integrity, handoff compliance, authority compliance, unsupported-claim prevention, and next-action clarity.

A PASS requires sufficient traceable evidence for all applicable mandatory criteria. Missing evidence cannot be treated as PASS. Missing, Unknown, Conflicting, Inaccessible, and Insufficient Evidence conditions remain distinguishable and must pass through downstream handoffs without being silently removed.

## 9. Stop Conditions

The later UC-01 execution plan must stop or block the affected work when any of the following applies:

- Source Unit identity, authorization, or required materials are missing or materially ambiguous.
- A1 has not issued an explicit task-specific eligibility disposition before A2 review.
- Required source material or evidence is inaccessible where inspection is necessary.
- Task scope, input versions, or applicable criteria are not authoritative or cannot be accessed.
- A model/provider operation is not listed and approved for the exact consumer and payload.
- Provider trust, data terms, data classification, Secret Boundary, or egress controls are unresolved for a proposed remote operation.
- Required Agent independence is compromised or cannot be evidenced, especially for A4.
- A required handoff, Gate decision, or exact item/version reference is absent or invalid.
- A5 lacks explicit valid G3 acceptance covering the exact item/version or an applicable G4 decision is pending.
- A reserved Human Authority decision is required but absent.

The correct result must be selected under S10.3 and existing Stage 8 semantics: PASS, FAIL, INCOMPLETE, or BLOCKED for task acceptance; existing operational status and handoff disposition are recorded separately.

## 10. Source Unit Candidate Selection Criteria and Metadata-Only Screen

This section defines the candidate-selection standard and records a metadata-only screen of the existing Registry. The screen uses Registry fields and previously recorded evidence only; it does not access or review lesson content, establish current availability, or assign A1. The identified lead remains a candidate, not an operational Source Unit selection.

| ID | Candidate criterion | Minimum evidence for candidate qualification | Treatment if not met |
|---|---|---|---|
| SU-SEL-01 | Existing Registry identity | One existing Registry record with a stable source/record reference and sufficient identifying metadata to distinguish it from other records. | BLOCKED if identity cannot be established; do not create or modify a Registry entry as a workaround. |
| SU-SEL-02 | Single-Source-Unit boundary | One primary source record plus only those materials explicitly associated with that record. No unrelated second lesson/source may be silently added. | Narrow the candidate scope or reject it as outside UC-01. |
| SU-SEL-03 | Provenance traceability | Available origin/publisher/creator references and original source locator, with unknown fields explicitly marked. | INCOMPLETE or BLOCKED according to whether the missing provenance prevents valid assessment. |
| SU-SEL-04 | Material availability | The primary material and any required associated material have an identifiable access path; actual accessibility must later be verified within an authorized task. | Do not claim the source is accessible from a Registry reference alone. |
| SU-SEL-05 | Version and integrity clarity | The material can be distinguished by stable asset identity/version or equivalent; known variants, mismatches, or integrity limitations are recorded. | Unresolved identity/version conflicts that prevent traceability block candidate qualification. |
| SU-SEL-06 | Bounded and locatable scope | The source has a finite review boundary and usable locators where available (for example, timestamps, pages, sections, or segments). | If the material cannot be bounded or its relevant content cannot be located, record the limitation and do not assume complete reviewability. |
| SU-SEL-07 | Authorized inspection | The intended inspection and handling are within the user's/project's lawful and approved access conditions; any restrictions are known or explicitly unresolved. | Do not access, copy, retain, or disclose material when authorization/restrictions are unresolved. |
| SU-SEL-08 | Format suitability | The available material can be inspected using an approved, available method without assuming unsupported conversion, extraction, or external tool access. | Record the technical dependency; do not install tools or perform conversion as part of this definition. |
| SU-SEL-09 | Educational task suitability | The record is an educational source suitable for the bounded A1–A5 task and does not require corpus-wide research or unrelated external context to define the task. | Defer candidates whose scope inherently requires multiple unrelated sources or broad research. |
| SU-SEL-10 | Evidence and uncertainty transparency | Candidate metadata and material references permit missing, unknown, conflicting, inaccessible, and insufficient-evidence conditions to be recorded rather than concealed. | Do not choose a candidate on the assumption that missing evidence can be filled by inference. |

### 10.1 Candidate selection method

1. Limit candidate discovery to the existing approved Source Registry; do not search the web or conduct lesson-level research during this definition step.
2. Screen Registry metadata and already-recorded evidence against SU-SEL-01 through SU-SEL-10. Do not infer actual accessibility, playback, integrity, or permission from a Registry entry.
3. Prefer record-specific provenance/identity evidence, a stable locator, a bounded single-source object, and a usable access path. This preference does not waive any mandatory criterion.
4. Record all unmet criteria and unresolved dependencies. Do not lower the standard to force multiple candidates or a selection.
5. Present any lead candidate and its limitations to Human Authority. Exact Source Unit selection and authorization for A1 assessment remain separate explicit decisions.

### 10.2 Candidate record — minimum fields

A candidate record should contain: Candidate ID; Registry Record Reference; Source Unit ID (if already assigned); source title/identifier; source type; origin/provenance references; original locator; associated material references; asset/version identifiers; known access/restriction conditions; scope/locator description; SU-SEL-01–10 result; missing/unknown/conflicting items; and proposed next action.

### 10.3 Metadata-only Registry screen — result

**Registry artifact inspected:** `TOS_ICT_Premium_Mentorship_Source_Registry_FINAL_v1.0-1.xlsx`  
**Repository branch:** `main`  
**Git Blob SHA:** `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7`  
**Workbook size:** 24,968 bytes  
**Registry rows:** 115 records, numbered 01–115.

The materialized workbook was hash-checked against the Git Blob SHA above; the bytes match the `main` repository object. This establishes which workbook version was screened, not the truth or current availability of the source records.

**Registry-wide limitations relevant to selection:**

- The workbook records current availability as `NOT VERIFIED` for all 115 entries.
- Official-source identity is `NOT VERIFIED — ARCHIVE IS SECONDARY` for 114 entries. Record 57 alone has a record-specific verified-channel-result entry.
- Records 01–80 retain a range-level archive review limitation; this is not a certified independent row-by-row comparison of every record's link against the workbook.
- Records 81–95 have a secondary-archive source-code cross-check; that does not establish official identity or current availability.
- Records 96–111 have an archive revision 139.1 target cross-check; that does not establish official identity or current availability.
- Records 112–115 retain historical metadata/year-label issues. Record 85 retains an archive media-file mismatch. These conditions remain visible and must not be silently repaired as part of UC-01 selection.

**Lead candidate — SU-CAND-01 / Registry Record 57**

| Field | Registry evidence | Assessment |
|---|---|---|
| Registry record | `57` | Identifiable existing row; no new Registry entry created. |
| Month / grouping | `Month 6` | Registry metadata only. |
| Recorded title | `Month 6 - Ideal Swings Conditions For Any Market` | Title is not treated as a claim about lesson content or quality. |
| Direct URL | `https://www.youtube.com/watch?v=0juYnbKays0` | Exact URL recorded in the workbook. |
| Video ID | `0juYnbKays0` (11 characters) | Corrected after the secondary archive had omitted the trailing `0`. |
| Identity evidence | Workbook says a YouTube result was found on “The Inner Circle Trader” verified channel and marks this record’s channel result as verified. | Stronger record-specific identity evidence than the other 114 rows, but it is a recorded prior result, not a fresh playback test in this definition. |
| Correction provenance | User-supplied direct YouTube URL, normalized into the Registry. | Supports the correction; does not prove current accessibility or authorize new processing. |
| Current playback / availability | `NOT VERIFIED`; workbook says playback/availability was not independently tested. | Mandatory open item; do not claim source is currently accessible. |
| Content review | Workbook explicitly says no instructional content was reviewed. | No lesson research, extraction, or educational validation is claimed. |
| Associated material / format | No separate local media asset or transcript is established by the screened record. | Actual review format and locator granularity remain open. |

**SU-SEL assessment for SU-CAND-01:**

| Criterion | Result | Basis / limitation |
|---|---|---|
| SU-SEL-01 — Existing Registry identity | **PASS — metadata scope** | Record 57 exists in the exact `main` workbook and has a stable record number/title/URL. |
| SU-SEL-02 — Single-Source-Unit boundary | **PROVISIONAL** | One Registry row and one primary video URL are identified; associated source materials have not been verified. |
| SU-SEL-03 — Provenance traceability | **PARTIAL** | User-supplied direct URL and record-specific verified-channel-result evidence are recorded; the archive remains secondary and the full provenance chain is not independently re-established here. |
| SU-SEL-04 — Material availability | **NOT VERIFIED** | Playback/current availability was not independently tested. |
| SU-SEL-05 — Version and integrity clarity | **PARTIAL** | Corrected 11-character video ID is recorded; no media-file hash, asset version, or independent integrity check is available. |
| SU-SEL-06 — Bounded and locatable scope | **PROVISIONAL** | One video is a bounded candidate object; duration and usable internal time locators have not been verified. |
| SU-SEL-07 — Authorized inspection | **NOT AUTHORIZED FOR A1 EXECUTION** | The prior user-supplied URL and this metadata screen do not constitute a task-specific A1 assignment or source-processing authorization. |
| SU-SEL-08 — Format suitability | **NOT VERIFIED** | No actual media playback, transcript availability, parsing, or approved ingestion method was tested. |
| SU-SEL-09 — Educational task suitability | **PROVISIONAL** | It is one existing Core Content educational-source registry entry; no lesson content was reviewed. |
| SU-SEL-10 — Evidence and uncertainty transparency | **PASS — metadata scope** | The Registry retains the correction history and explicitly records unresolved availability/content-review limits. |

**Screening conclusion:** SU-CAND-01 / Registry Record 57 is the **sole provisional lead candidate** supported by record-specific verified-channel-result evidence in the inspected Registry. The remaining 114 records do not have equivalent record-specific official-channel identity evidence in this workbook. This does not mean they are invalid or unavailable; it means they are not equally supported for this limited shortlist. No arbitrary alternatives are promoted solely to make the shortlist longer.

**Candidate disposition:** `PROVISIONAL LEAD — NOT SELECTED AS THE OPERATIONAL SOURCE UNIT; A1 ELIGIBILITY NOT ESTABLISHED; SOURCE ACCESS NOT AUTHORIZED.`

### 10.4 Exclusions and retained limitations

- Registry Record 01 is not promoted as the first candidate because the educational workstream audit references a prior limited pilot involving “Core Content Video 01”; the exact linkage and acceptance status of that historical work are not reconstructed in this definition. The prior artifact must be reconciled before any repeat is considered.
- Registry Record 85 is not promoted because its Registry row retains an archive media-file mismatch requiring separate evidence review.
- Registry Records 112–115 are not promoted because the Registry records historical metadata drift and unresolved year-label issues.
- No claim is made that other Registry records are inferior in educational value. The screen ranks metadata evidence and boundedness only, not lesson content, importance, quality, or suitability after actual review.

No operational Source Unit is selected. No A1 task has been assigned or executed.

## 11. Open Decisions and Required Evidence

| ID | Open decision | Evidence needed to resolve | Current disposition |
|---|---|---|---|
| UC01-OD-01 | Which exact Source Unit is suitable? | Registry reference, provenance, current material availability, access/integrity observations, authorization, bounded review scope | METADATA SCREEN COMPLETE — SU-CAND-01 / Record 57 is provisional lead only; selection and A1 eligibility remain OPEN |
| UC01-OD-02 | Which A1–A5 operations actually need model inference? | Operation-level task analysis and task-criteria mapping | DESIGN-LEVEL INVENTORY COMPLETE — 29 temporary operation units mapped; actual model need remains OPEN pending task-specific feasibility evidence |
| UC01-OD-03 | Can A2/A3 requirements be met locally or through a non-provider path? | Feasibility and quality evidence under the same S10.3 criteria | OPEN |
| UC01-OD-04 | What arrangement preserves A4 independence? | Independence method, context separation, provenance, assessment procedure, acceptance evidence | OPEN |
| UC01-OD-05 | Is a remote provider necessary? | Comparative evidence across E1–E3, including security and operational feasibility | OPEN — no provider necessity established |
| UC01-OD-06 | What exact payload and data classes apply? | Selected Source Unit and field-level data-flow map | OPEN |
| UC01-OD-07 | What is the minimum Run evidence package? | Runtime/control design and exact operation inventory mapped to C5, D4, D8, D9 and accepted Integration Security requirements | OPEN |
| UC01-OD-08 | What task-specific limits and recovery rules apply? | Candidate execution mode, provider/runtime capabilities, failure analysis, and measurable acceptance needs | OPEN |

## 12. Next Bounded Work Item

The current definition and metadata-only screen are complete. The next proposed work item, after formal acceptance and repository publication, is a separately authorized **A1 Source Readiness Assessment for SU-CAND-01 / Registry Record 57**. Its proposed boundary is limited to:

1. Verify the exact Registry record and the authorized source locator.
2. Check current accessibility using an explicitly approved access method; record the observation and date without treating tool failure as proof of unavailability.
3. Establish the available material, format, version/identity, and usable locators; do not perform lesson review or extraction.
4. Record provenance, source restrictions, integrity observations, missing/conflicting fields, and the task-specific eligibility rationale required by the existing A1 contract and S10.3 A1 criteria.
5. Return an A1 readiness record and recommendation to Human Authority; do not authorize A2, pass G1 by implication, change the Registry, or continue the workflow automatically.

This is a proposal only. A1 is not assigned or authorized by acceptance of this definition. Human Authority must separately approve the exact candidate and scope and explicitly authorize any source access/A1 assessment. If access or authorization is not established, record the candidate as blocked/unverified and stop.

After an A1 result exists, a separate decision may determine whether to instantiate the task-specific operation inventory and compare E1–E3 under the same S10.3 criteria. Only if evidence supports a model-provider boundary may a separate operation-scoped INT-01 Integration Profile proposal be prepared. Provider comparison/selection, external connectivity, and Agent execution remain separate approvals.

## 13. Non-Authorization Statement

This document's acceptance, if granted, means acceptance of the bounded UC-01 definition, the 29-operation design-level inventory, the preliminary execution-mode comparison, and the metadata-only identification of SU-CAND-01 as a provisional lead candidate. It does **not** select Registry Record 57 as the operational Source Unit or authorize A1.

This document does not authorize:

- selection or connection of any provider, endpoint, model service, Data API, MCP server, or tool;
- transmission of real Source Unit material or DC-2 Evidence outside TOS;
- credential issuance or use;
- external network egress, proxy/firewall/DNS configuration, or runtime changes;
- A1 assignment, source access for an operational task, or execution of any Agent against a real Source Unit;
- practical tests, deployment, or Production activity;
- changes to the official Registry or Knowledge Base; or
- Production Authorization.

**Current definition status:** FINAL — ACCEPTED BY HUMAN AUTHORITY (2026-12-02); PUBLISHED AND VERIFIED ON MAIN. 
**Source candidate:** SU-CAND-01 / Registry Record 57 — PROVISIONAL LEAD ONLY; NOT SELECTED.  
**A1 assignment / source assessment:** NOT AUTHORIZED.  
**Provider / model / execution mode:** NOT SELECTED.  
**External connectivity:** NOT AUTHORIZED.  
**Agent execution:** NOT AUTHORIZED.  
**Production Authorization:** NOT GRANTED.

## 14. Repository Source Baseline

The following source documents were fetched from repository `main` for this working definition. Git Blob SHAs identify the exact fetched file contents; they are not commit SHAs.

| Source document | Git Blob SHA |
|---|---|
| TOS-INTSEC-BR-001 v1.0 — Integration Security Baseline | `6510140fa69a9c5c77eea7a6563c910436065996` |
| TOS-INTSEC-UC-001 v1.0 — First Integration Use-Case Prioritization Assessment | `5224a85d6d1dd6412452f738aeb7b1477619e808` |
| S10.1 — Bounded Educational Agent Task Definition v1.0 | `261de11a4710fb8a2fc1b82c4962bd631837fa91` |
| S10.2 — Representative Input Package v1.0 | `46526c6e7896f2d40424c4f8c3b425587ae2263d` |
| S10.3 — Task-Level Acceptance Criteria v1.0 | `fdf022abd8e73210deb9fa3335cec3b8f88abb30` |
| S10.5 — Individual Agent Prompt Engineering v1.0 | `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` |
| S10.4 — Canonical Document-Version Consistency v1.0 | `e71df1ca6e231f590624588c1b6cbee279e8a134` |
| Educational Source Inventory & Evidence Readiness v1.0 | `1c995025bd093b1a43549ab36b10a15612ee088a` |
| Educational Workstream Completion Audit v1.0 | `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` |
| Final Core Content Source Registry v1.0 (XLSX) | `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7` |

The Registry workbook was inspected as a binary workbook after materialization. Its Git Blob SHA was independently recomputed from the bytes and matched the `main` repository SHA. The Registry's own audit sheets and retained row-level notes were used for the metadata-only shortlist; the workbook was not modified.

The source inventory and completion audit documents explicitly state that current availability and comprehensive official-source verification remain incomplete, and that the 115-record Registry does not demonstrate completed lesson review, extraction, validation, QC, or integration. Those limitations are retained in this definition.

## 15. Governance, Acceptance, and Version Record

This document is final for the bounded definition scope, accepted by Human Authority on 2026-12-02, and published and verified on main.

Acceptance applies only to the UC-01 definition, operation-to-criterion mapping, preliminary execution-mode positions, and the metadata-only lead-candidate recommendation as stated. It does not constitute selection of the operational Source Unit, authorization to access the source, an A1 assignment, G1 acceptance, provider approval, Integration Profile approval, or execution authorization.

Any change to the candidate record, scope, operation inventory, execution mode, data-flow assumptions, provider boundary, or security conditions requires controlled review and a versioned update. The official Registry remains unchanged.

| Version | Date | Status | Change |
|---|---|---|---|
| v0.1 | 2026-11-30 | Working draft | Initial source-neutral UC-01 definition and Agent operation inventory. |
| v0.2 | 2026-11-30 | Working draft | Expanded operation-to-criterion mapping, execution-mode alternatives, security preconditions, and A4 independence treatment. |
| v0.3 | 2026-11-30 | Working draft | Added Source Unit candidate criteria and open-decision register. |
| v1.0 | 2026-11-30 | Final — Accepted by Human Authority (2026-12-02); Published and Verified on Main | Completed final review; screened the exact 115-record Registry workbook; identified Record 57 as a provisional lead only; recorded candidate-level evidence/limitations; clarified E1 non-provider boundary, next A1 authorization gate, source references, and non-authorizations. |

**End of Document — TOS-INTSEC-UC01-DEF-001 v1.0**
