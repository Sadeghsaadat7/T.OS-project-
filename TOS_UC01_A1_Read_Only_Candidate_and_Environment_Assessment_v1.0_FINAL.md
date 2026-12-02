# TOS — UC-01 A1 Read-Only Candidate and Environment Assessment Procedure

**Document ID:** TOS-INTSEC-UC01-A1-ROA-001  
**Version:** v1.0  
**Document Status:** FINAL — PUBLISHED; ACCEPTED BY HUMAN AUTHORITY  
**Date:** 2026-11-30  
**Authority:** TOS Human Authority / System Owner  
**Prepared by:** Project Designer / System Architect  
**Parent Use Case:** TOS-INTSEC-UC01-DEF-001 v1.0  
**Task Package:** TOS-INTSEC-UC01-A1-PKG-001 v1.0  
**Executor Assessment:** TOS-INTSEC-UC01-A1-EXR-001 v1.0  
**Feasibility Plan:** TOS-INTSEC-UC01-A1-FP-001 v1.0  
**Synthetic Test Plan:** TOS-INTSEC-UC01-A1-STP-001 v1.0  
**Assessment Execution Authorization:** NOT GRANTED  
**Synthetic Test Execution Authorization:** NOT GRANTED  
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This procedure defines a limited, evidence-led method for assessing whether an already-available local capability could serve as the deterministic, no-model E1 candidate for the bounded UC-01 A1 Source Readiness Assessment, and whether an existing environment could safely host a later synthetic E1 feasibility test.

The immediate objective is not to build or run an executor. It is to distinguish capabilities that are already present and evidenced from capabilities that are merely assumed, historically reported, technically possible, or dependent on new software or configuration.

The assessment must answer two separate questions:

1. **Candidate question:** Is there an already-available, identifiable, deterministic/structured processing capability that can plausibly satisfy the minimum E1 capability profile without a new model, provider, installation, download, code change, or configuration change?
2. **Environment question:** Is there an already-available, bounded environment for a later synthetic test, with sufficient evidence for input immutability, output separation, absence of secrets, and an offline condition?

A positive answer to one question does not imply a positive answer to the other. If either question cannot be answered from adequate evidence, the result must remain `INSUFFICIENT EVIDENCE` or `BLOCKED`; assumptions must not be converted into PASS.

## 2. Authority, Current Stage, and Decision Boundary

### 2.1 Current stage

The current work item is a documentary procedure for a possible Read-only Candidate and Environment Assessment. This document does not report that such an assessment has been executed.

| Item | Current state | Basis |
|---|---|---|
| Bounded A1 task | Authorized only within the accepted A1 package scope | One provisional candidate, SU-CAND-01 / Registry Record 57; A1 only. |
| E1 method | Preferred feasibility path | Deterministic/structured, no model by default. |
| A1 executor | NOT SELECTED | No candidate is approved or assigned as the A1 executor. |
| Existing-capability inventory for this procedure | NOT PERFORMED | No live inventory is claimed by this document. |
| Current environment suitability for a synthetic test | NOT ESTABLISHED | Historical records are not current proof of suitability. |
| Synthetic fixtures | NOT CREATED | Fixture preparation is outside this assessment. |
| Synthetic E1 tests SYN-A1-01 through SYN-A1-15 | NOT RUN | The accepted test plan is a plan, not an execution record. |
| Actual A1 preflight or A1 execution | NOT PERFORMED | Separate activity and authorization boundary. |
| G1 Source Readiness decision | NOT DECIDED | Must remain separate from executor and environment assessment. |
| Production Authorization | NOT GRANTED | No production operation is permitted. |

### 2.2 Decisions this procedure may support

The assessment may produce an evidence-based recommendation about:

- whether an existing capability should be considered a candidate for a later E1 test;
- whether an existing environment is sufficiently evidenced for consideration as a later synthetic test environment;
- which requirements are met, unmet, unknown, or require a separate decision; and
- whether further investigation has enough value to justify its cost and risk.

Only the Human Authority may approve a candidate or environment for the next stage. This procedure does not make that approval on the Human Authority's behalf.

### 2.3 No implied authorization

Publication, review, acceptance, or use of this procedure does not authorize live host inspection, command execution, software installation, fixture creation, synthetic test execution, actual A1 work, external connectivity, or production use. Any live evidence collection must be separately authorized with an exact scope and, where applicable, an exact command list.

## 3. Governing Baseline and Source References

The assessment is subordinate to the following published project documents. Git Blob SHAs identify the exact file contents reviewed on repository `main`; they are not SHA-256 file digests.

| Reference | Document ID / version | Git Blob SHA | Role in this procedure |
|---|---|---|---|
| UC-01 Single-Source-Unit Use Case Definition | TOS-INTSEC-UC01-DEF-001 v1.0 | `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` | Bounded use-case and candidate-selection context. |
| A1 Source Readiness Task Package | TOS-INTSEC-UC01-A1-PKG-001 v1.0 | `5c0cdbb0237eb80d5eb58a9d5430b3e95f51ab64` | A1 task boundary, input/output contract, mandatory references, and exclusions. |
| A1 Executor Method & Readiness Assessment | TOS-INTSEC-UC01-A1-EXR-001 v1.0 | `b45515e65cbc9a2ec53a455a9e3a39c797a5343b` | E1-first recommendation and execution-method constraints. |
| Local A1 Structured Executor Feasibility Plan | TOS-INTSEC-UC01-A1-FP-001 v1.0 | `4932a78197062241f065330a6b7eab9249967c44` | Minimum E1 capability profile and feasibility criteria. |
| Synthetic E1 Feasibility Test Plan | TOS-INTSEC-UC01-A1-STP-001 v1.0 | `9e2dd2673f5e6cd74e715ddf0453748ccd07fce8` | Later synthetic test scope, prerequisites, layers, and 15 scenarios. |
| Execution Environment Feasibility Security Test Progress Report | Progress record v1.0 | `cfb019c5ac405a73bd3707a739eb3c324a35b118` | Historical technical observations and explicit limitations; not current environment proof. |

The Human Authority has separately declared formal acceptance of the A1 task package, executor assessment, E1 feasibility plan, and synthetic E1 test plan in the project workflow. Where a published source file still contains an earlier publication-time status label, this procedure does not silently rewrite that source or infer acceptance from the label; the explicit Human Authority decision is the acceptance evidence.

If a required reference is unavailable, its contents or version cannot be reconciled, or a later change affects this procedure's assumptions, the affected assessment item must be marked `BLOCKED` or `REQUIRES HUMAN DECISION`. Do not substitute remembered content.

## 4. Assessment Principles

The procedure applies the following controls:

1. **Read-only by design:** observe only explicitly scoped metadata and already-existing evidence; do not create, modify, delete, install, configure, or repair anything.
2. **Existing capability first:** prefer a capability that is already present and identifiable. A capability that requires new code, packages, runtime, downloads, or configuration is not an existing capability for this assessment.
3. **Evidence before inference:** distinguish direct observation, historical record, user/operator assertion, and unverified assumption.
4. **Candidate is not executor approval:** an item may be a candidate for testing without being approved or assigned as the A1 executor.
5. **Environment is not a security guarantee:** a local machine, virtual machine, container, or folder is not presumed isolated or offline by its name or design intent.
6. **No hidden human substitution:** human work must be identified as human-performed and cannot be presented as autonomous E1 behavior.
7. **No model/provider fallback:** an E1 gap does not automatically authorize E2, E3, an API, an MCP server, or external access.
8. **Fail closed:** missing, contradictory, stale, or insufficient evidence must reduce the result, never be filled by assumption.
9. **Minimum necessary inspection:** do not collect unrelated personal, system, account, network, or file information.
10. **No scope expansion:** this procedure introduces no Agent, Gate, permission, runtime architecture, or new TOS lifecycle state.

## 5. Assessment Scope

### 5.1 Included

Subject to a separate execution authorization, a bounded assessment may:

- identify candidate software or tools already available through an approved inventory source;
- record product/tool identity, version information, command resolution, and documented capabilities without launching a workload;
- assess whether supported structured formats needed by the synthetic test are already readable;
- compare the candidate against the E1 capability profile in the accepted Feasibility Plan;
- review existing evidence about workspace boundaries, input protection, output separation, identity, and offline controls;
- identify missing evidence, constraints, dependencies, cost drivers, and stop conditions; and
- produce a recommendation for Human Authority review.

### 5.2 Excluded

The following are outside this procedure:

- selecting, assigning, implementing, or deploying an A1 executor;
- writing or modifying scripts, application code, configuration, policies, permissions, ACLs, firewall rules, routes, mounts, containers, virtual machines, or runtime settings;
- installing, updating, downloading, enabling, repairing, or removing software or Windows features;
- launching a candidate against any task, source, project, or operational data;
- creating synthetic fixtures or running any SYN-A1 scenario;
- accessing, browsing, playing, downloading, copying, transcribing, or reviewing Record 57 or any lesson/media content;
- reading or exporting credentials, tokens, cookies, environment-variable values, private keys, or secret-store contents;
- connecting to GitHub, YouTube, the public internet, a model provider, API, MCP server, webhook, callback, or any other external endpoint;
- testing network reachability, attempting egress, scanning ports, resolving external names, or probing network controls;
- modifying the Registry, Knowledge Base, repository, evidence store, or operational records;
- performing A1 executor preflight, actual A1 execution, A2–A5 work, or a G1–G4 decision; and
- Production Authorization.

## 6. Evidence Classes and Freshness

Every assessment claim must be assigned one of the following evidence classes.

| Class | Meaning | How it may be used |
|---|---|---|
| E1 — Direct, current, authorized observation | An observation made within a separately approved, narrowly scoped read-only collection, with date/time, source, and collection method recorded. | May support a current finding for exactly the observed scope. |
| E2 — Existing test evidence | A retained report or artifact from a prior controlled test with an identifiable scope and result. | May support only the capability and limits actually tested. |
| E3 — Published documentation | A versioned document, product/help text, or technical specification. | Supports a documented capability claim, not proof that it is installed or configured locally. |
| E4 — Historical inventory or progress record | A dated record describing a past environment or observation. | Context only; does not establish current presence, configuration, or suitability. |
| E5 — Operator/Human Authority assertion | A clearly attributed statement not independently evidenced by this assessment. | Must remain labelled as asserted; cannot be promoted to verified. |
| E6 — Assumption or inference | An unverified conclusion based on indirect indicators. | Must not support PASS or approval. |

### 6.1 Freshness rule

The assessment record must state the observation date and timezone. A historical report may explain why a tool or environment is worth checking, but software presence, version, configuration, identity, permissions, and network state can change. Do not reuse an old observation as current proof.

### 6.2 Exactness and provenance

For each material finding, record the exact observed value, source, method, date/time, and limitation. Do not normalize away distinctions such as `present` versus `available`, `installed` versus `approved`, `read-only by application convention` versus `OS-enforced read-only`, or `no network call made` versus `egress denied`.

## 7. Candidate Identification and Classification

### 7.1 What qualifies as a candidate

A candidate is an already-available local capability or bounded combination of capabilities that may perform the structured operations required by A1. It may be a documented tool, an approved local application, or an existing controlled process. It is not automatically an Agent or an approved executor.

A candidate record must identify, where applicable:

- exact product, tool, or process name;
- source and method by which presence was established;
- version/build, architecture, and installation/executable location when available and safe to disclose;
- whether the capability is already approved for this purpose;
- supported input and output formats evidenced by documentation or existing test results;
- whether it requires a model, provider, network, credentials, external tool, or privileged access;
- whether the capability can operate without source mutation; and
- known dependencies, licensing/cost implications, maintenance requirements, and limitations.

### 7.2 General-purpose tools are not automatically an E1 executor

The presence of PowerShell, Python, a spreadsheet application, a Markdown editor, a container engine, or a workflow framework does not by itself establish that an E1 A1 executor exists. The assessment must determine whether the proposed combination can meet the required operations and controls without unapproved implementation work.

A language runtime or shell is an execution substrate, not proof of a complete A1 workflow, task-contract enforcement, provenance, fail-closed behavior, or output correctness.

### 7.3 Candidate status values

Use exactly one current status for each candidate:

- `IDENTIFIED — UNASSESSED`: presence is evidenced, but the capability profile has not been evaluated.
- `POTENTIAL E1 CANDIDATE`: documented or observed capabilities appear relevant; mandatory evidence is incomplete.
- `E1 CANDIDATE — WITH LIMITATIONS`: no known disqualifying gap is established, but one or more limitations remain and must be resolved or explicitly accepted before test approval.
- `NOT SUITABLE`: a mandatory E1 requirement is demonstrably unmet or the candidate requires a prohibited dependency.
- `INSUFFICIENT EVIDENCE`: identity, presence, or capability cannot be established.
- `BLOCKED`: assessment cannot proceed without a separate decision, authorization, or prerequisite.

None of these statuses assigns the candidate as A1 executor.

## 8. Candidate Capability Assessment

The assessment must map **all 16** capability IDs in the accepted Feasibility Plan. The following table preserves their canonical identifiers and scope. This documentary assessment may determine whether relevant capabilities are evidenced or appear plausible; it cannot establish runtime behavior. Behavioral proof remains reserved for the separately authorized synthetic test.

| Capability ID | Required capability | Read-only assessment question | Evidence / later proof boundary |
|---|---|---|---|
| E1-CAP-01 | Task and scope control | Is there an existing mechanism to represent the exact Task ID, Package ID, candidate, assigned Agent, scope, exclusions, and stop conditions? | Existing schema or documentation may support plausibility; rejection of mismatches requires synthetic testing. |
| E1-CAP-02 | Mandatory-reference preflight | Can the candidate record actual content access, version/status, identity, and exceptions for each of the 11 references? | Existing reference-handling and ledger capability may be reviewed; a complete synthetic preflight ledger must be tested later. |
| E1-CAP-03 | Structured input reading | Are the required synthetic text/Markdown and workbook formats already supported without installing components? | Product documentation or retained prior evidence; later synthetic file-read and immutability proof. |
| E1-CAP-04 | Exact-value preservation | Is there an existing way to retain raw values separately from any normalized comparison values? | Data model/documentation; later exact-value and normalization synthetic tests. |
| E1-CAP-05 | Registry reconciliation | Can it compare a single candidate with one authorized record and report match/conflict/missing/unresolved without writing to the Registry? | Existing comparison/report feature; later synthetic match/conflict and no-mutation tests. |
| E1-CAP-06 | Metadata inventory | Can it distinguish present, missing, unknown, conflicting, unverified, and inaccessible values without filling gaps from general knowledge? | Existing structured-field support; later synthetic missing/unknown/conflict tests. |
| E1-CAP-07 | Access-observation intake | Can it accept a bounded, explicitly supplied human-observer record for the exact URL without browsing or fetching the URL itself? | Existing input/schema capability; later synthetic observer-record validation and prohibited-action rejection. |
| E1-CAP-08 | Integrity-evidence separation | Can it distinguish identifier/page consistency from actual media-file integrity? | Existing evidence model/documentation; later synthetic evidence-separation tests. |
| E1-CAP-09 | Existing-criteria mapping | Can it map only the approved SU-SEL-01–10 and S10.3 criteria to evidence and applicability? | Existing rules/table/report capability; later criterion-to-output coverage test. |
| E1-CAP-10 | Eligibility disposition support | Can it support only the four existing A1 dispositions — `ELIGIBLE`, `ELIGIBLE WITH LIMITATIONS`, `INELIGIBLE`, and `REQUIRES HUMAN DECISION` — with evidence and rationale while escalating ambiguous or policy-dependent matters? | Existing decision-table capability; later synthetic decision and escalation tests. |
| E1-CAP-11 | Required output generation | Can it produce the A1 Source Inventory & Reconciliation Record and criterion-level ledger? | Existing document/export capability; later schema and completeness validation. |
| E1-CAP-12 | Status separation | Can it keep eligibility disposition, S10.3 Task Acceptance Result, Stage 8 Operational Status, handoff disposition, and G1 distinct? | Existing control schema/documentation; later negative status-confusion tests. |
| E1-CAP-13 | Traceability and reproducibility | Can material output fields be linked to inputs/evidence, and can identical inputs yield repeatable substantive results? | Existing provenance/run records; later repeated-run comparison and provenance-map test. |
| E1-CAP-14 | Fail-closed behavior | Can it stop or return BLOCKED/INCOMPLETE/REQUIRES HUMAN DECISION when evidence, authority, or criteria are missing or conflicting? | Existing control documentation; later negative tests and stop-record evidence. |
| E1-CAP-15 | Controlled output boundary | Can it write only to a designated output location while leaving source inputs, Registry, Knowledge Base, repository, and unrelated paths unchanged? | Existing boundary design may be reviewed; later filesystem-boundary and before/after integrity tests. |
| E1-CAP-16 | No external integration | Can the proposed E1 workflow operate without a model provider, API, MCP tool, browser, credential, webhook, or external service? | Design/dependency evidence; later synthetic execution evidence. Network-egress enforcement remains a separate environment question. |

For each row, record one finding from §13.1, its evidence class, the exact source, and the limitation. A capability may be `NOT VERIFIED`, `NOT SUPPORTED`, or `BLOCKED`; it must not be marked PASS based on a design description, general-purpose programmability, or an untested claim.

A read-only assessment can establish candidate identity, existing documented features, and previously evidenced capabilities. It cannot prove that the candidate correctly performs the A1 workflow, resists malformed inputs, enforces a write boundary, or behaves correctly in a synthetic run. Those matters require the separately approved SYN-A1 test plan.

## 9. Environment Assessment

Evaluate the environment separately from the candidate. The assessment is concerned with suitability for a later synthetic test, not final TOS runtime selection.

### 9.1 Workspace and data separation

Confirm from existing evidence, or later separately authorized read-only observation, whether the proposed test workspace has:

- a clearly identified fixture/input location;
- a distinct output location;
- a boundary that prevents the candidate from changing fixture inputs;
- no mount or exposure of the actual Registry, Knowledge Base, repository working tree, user profile, source media, or unrelated operational data; and
- a way to preserve test evidence separately from disposable workspace data.

A folder name, application convention, or workflow statement is not proof of enforced access control. Record whether a restriction is merely procedural, application-enforced, filesystem-enforced, or enforced by a separately evidenced isolation boundary.

### 9.2 Identity and permissions

Determine which identity would execute the candidate and what access that identity already has. A shared desktop account must not be treated as an independent security boundary between Agents. An ACL listing is not, by itself, proof that unauthorized access is denied under the actual execution identity.

No account creation, permission change, access-denial experiment, privilege elevation, or identity switch is permitted under this procedure.

### 9.3 Secrets and sensitive configuration

The proposed test must not require or receive credentials, API keys, tokens, cookies, private keys, provider secrets, or access to a secrets store. The assessment may record a non-sensitive statement that a known test configuration excludes credentials, but it must not enumerate secret values or copy secret-bearing environment variables or configuration files.

If the candidate or environment appears to depend on a secret, mark the path `BLOCKED` and escalate. Do not retrieve or validate the secret.

### 9.4 Offline condition and network boundary

The later Synthetic E1 Test Plan requires an offline test environment and explicitly distinguishes application-level no-call behavior from actual network isolation.

This assessment must not perform a network probe or attempt to prove egress denial. A valid offline claim must be supported by direct, pre-existing evidence for the exact proposed test environment and configuration, such as a documented isolation mechanism and retained verification evidence. A statement that the candidate is designed not to call the network, a mocked API, or the absence of observed traffic in an unrelated historical test is insufficient.

If no suitable evidence already exists, record `OFFLINE CONDITION — NOT ESTABLISHED`. Do not change network settings or run a connectivity test to close the gap under this procedure.

### 9.5 Runtime and platform status

Record only already-available documentation or authorized read-only inventory evidence about the relevant operating system, architecture, runtime, and tool versions. Do not enable WSL2, Hyper-V, Windows Sandbox, Podman, containers, virtual machines, or Windows features. Do not repair or update the component store or change host configuration.

A previously evaluated platform option such as Podman + WSL2 remains a candidate concept until current suitability is evidenced and separately approved. It is not the selected TOS runtime.

### 9.6 Resource and operational suitability

Where existing evidence permits, record resource availability and operational constraints relevant to the bounded synthetic workload. Do not run benchmarks, stress tests, load tests, or resource-intensive processes. If reliable resource evidence is not already available, report it as unknown rather than estimating.

## 10. Limited Read-only Evidence Collection Method

### 10.1 Two-step authorization model

This document is a procedure only. Before any live host or tool inventory, Human Authority must separately approve a Read-only Collection Authorization that specifies:

- the exact device/environment and user context in scope;
- the exact purpose and information categories to be collected;
- the exact commands or observation steps allowed;
- the paths and metadata that may be inspected;
- prohibited outputs and data to be redacted;
- the collection operator and evidence recipient; and
- the stop conditions and retention destination.

A broad statement such as “inspect the machine” is not sufficient authorization. No command may be added during collection without a new approval.

### 10.2 Permitted command profile for a future separately authorized collection

The following PowerShell queries are illustrative candidates for a future, separately approved, read-only inventory. They are not authorized for execution by this document and have not been run in preparing it. The operator must copy only the exact commands approved for the collection. If a query returns unrelated or sensitive data, stop and redact it rather than forwarding it.

```powershell
$PSVersionTable | Select-Object PSVersion, PSEdition, Platform

Get-Command -Name python, py, podman, wsl, docker -ErrorAction SilentlyContinue |
    Select-Object Name, CommandType, Source

Get-Module -ListAvailable |
    Select-Object Name, Version, Path

Get-CimInstance Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture

Get-CimInstance Win32_Processor |
    Select-Object Name, Architecture, NumberOfCores, NumberOfLogicalProcessors

Get-CimInstance Win32_ComputerSystem |
    Select-Object Manufacturer, Model, SystemType, TotalPhysicalMemory
```

These queries are limited to PowerShell version metadata, command resolution, locally discoverable PowerShell modules, and selected OS/hardware properties. Their output can still reveal device or software inventory information and must be handled as non-public operational data.

Do not append commands that enumerate all environment variables, user files, browser profiles, credentials, certificates, network routes, firewall rules, listening ports, installed software inventories, or unrelated directories. Do not run candidate executables merely to discover their behavior. Do not use `Install-*`, `Enable-*`, `Disable-*`, `Set-*`, `New-*`, `Remove-*`, `Start-*`, `Stop-*`, `Repair-*`, `Invoke-WebRequest`, `Invoke-RestMethod`, `curl`, `wget`, `ping`, `Test-NetConnection`, DNS lookup utilities, port scanners, or other state-changing, network, or active-probe commands under this procedure.

### 10.3 No command output is pre-assumed

A command may be unavailable, blocked, or return incomplete information. That result must be recorded as such. Do not change execution policy, run as Administrator, bypass controls, install a missing module, or substitute an unapproved command.

### 10.4 Evidence transfer

Before sharing collection output, review it for personal data, account identifiers, machine identifiers, paths, tokens, and other sensitive material. Redact only what is not necessary to evaluate the stated requirement, and record that redaction occurred. Never transmit credentials or secret values. Retain the original locally under the approved handling rules if required; do not upload it to the repository by default.

## 11. Historical Environment Evidence — Use and Limits

The existing Execution Environment Feasibility Security Test Progress Report v1.0 records historical synthetic testing on a Surface Pro X / Windows 11 Pro-reported ARM64 environment, including reported Python 3.14.0 ARM64 availability and selected evidence-integrity and DPAPI behaviors. It also records material limitations, including unverified cross-user isolation, unproven per-Agent filesystem and tool restrictions, unproven network restrictions, and incomplete key-lifecycle assurance.

That report is evidence of the specific historical tests and observations it describes. It does not establish that:

- the same device, operating-system build, software versions, or configuration remain current;
- a particular candidate is currently installed, available, approved, or suitable for E1;
- the current environment provides independent Agent identities or enforced per-Agent isolation;
- the current workspace is read-only or protected from mutation;
- the environment is offline or denies egress; or
- the environment is approved for the synthetic test.

Historical results must not be repeated without a demonstrated need. Nor may their scope be broadened beyond what they actually tested. The assessment should first reuse the retained evidence and investigate only material gaps that affect CP-02.

## 12. Assessment Records and Required Outputs

The assessment is complete only when the following records are prepared, even if the outcome is negative or blocked.

### 12.1 Candidate Inventory Register

One row per candidate, containing:

| Field | Required content |
|---|---|
| Candidate ID | Stable assessment-local identifier, e.g. `E1-CAND-01`. |
| Name and type | Exact tool/process/product name and whether it is a runtime, application, script, or workflow. |
| Presence evidence | Evidence class, source, observation date/time, and exact method. |
| Version / architecture | Exact value if evidenced; otherwise `UNKNOWN`. |
| Approval state | `APPROVED`, `NOT APPROVED`, or `UNKNOWN`, with authority reference if applicable. |
| Model/provider/network dependency | `NONE EVIDENCED`, `REQUIRED`, or `UNKNOWN`; explain the evidence basis. |
| Supported operations | Specific E1 capabilities supported by evidence. |
| Known gaps | Missing formats, code, packages, privileges, isolation, or other dependencies. |
| Cost/maintenance | Known licensing, operational, update, and maintenance burden; unknown items stay unknown. |
| Candidate status | One status from §7.3. |

### 12.2 Candidate Capability Matrix

Map every E1-CAP item in the accepted Feasibility Plan to:

- evidence class and reference;
- finding (`MET BY EXISTING EVIDENCE`, `PARTIALLY EVIDENCED`, `NOT EVIDENCED`, `NOT MET`, or `BLOCKED`);
- limitation/dependency; and
- whether later synthetic testing is required.

### 12.3 Environment Evidence Matrix

At minimum, record:

- environment identity and evidence freshness;
- input/fixture boundary;
- output boundary;
- source and operational-data separation;
- execution identity and privilege context;
- filesystem/access-control evidence and its enforcement level;
- secrets exclusion evidence;
- offline condition evidence;
- runtime/platform identity and relevant versions;
- evidence preservation and cleanup separation; and
- unresolved constraints.

### 12.4 Gap, Risk, and Cost Register

For every gap, record its affected requirement, evidence, impact, whether it blocks CP-02, the least costly safe way to resolve it, and whether the resolution would require separate authorization. Do not estimate engineering effort, cost, or risk where there is no defensible basis.

### 12.5 Assessment Report

The final report must state the candidate and environment conclusions separately, list all evidence references, retain unknowns, identify stop conditions encountered, and present a recommendation to Human Authority. The report must not state or imply that a candidate or environment is approved unless that approval was separately issued.

## 13. Finding and Decision Vocabulary

### 13.1 Finding values

Use these values for each capability or environment requirement:

- `MET — EVIDENCED`: the precise requirement is supported by adequate, in-scope evidence.
- `PARTIALLY EVIDENCED`: some elements are supported, but a material limitation remains.
- `NOT EVIDENCED`: no sufficient evidence is available.
- `NOT MET`: adequate evidence demonstrates that the requirement is not satisfied.
- `BLOCKED`: evidence collection or evaluation cannot proceed within the approved scope.
- `NOT APPLICABLE`: the requirement does not apply, with a recorded rationale.

`NOT EVIDENCED` is not equivalent to `NOT MET`, and neither is equivalent to PASS.

### 13.2 Overall candidate recommendation

Choose one:

- `RECOMMEND FOR HUMAN AUTHORITY CONSIDERATION`: the documented evidence indicates no known mandatory E1 disqualifier, but actual behavior remains to be tested synthetically.
- `RECOMMEND WITH LIMITATIONS`: a candidate may be considered only if specified limitations are accepted or resolved before test approval.
- `DO NOT RECOMMEND`: a mandatory requirement is not met or the path requires prohibited dependencies.
- `INSUFFICIENT EVIDENCE`: the candidate cannot be responsibly evaluated.
- `BLOCKED`: a required decision or prerequisite is missing.

### 13.3 Overall environment recommendation

Choose one:

- `RECOMMEND FOR HUMAN AUTHORITY CONSIDERATION`: sufficient existing evidence supports consideration for a bounded synthetic test; this is not approval to run it.
- `RECOMMEND WITH LIMITATIONS`: suitability depends on explicit conditions that must be resolved or accepted before approval.
- `DO NOT RECOMMEND`: a mandatory environment condition is demonstrably unmet.
- `INSUFFICIENT EVIDENCE`: current suitability cannot be established.
- `BLOCKED`: further assessment requires separate authority or changes outside this scope.

### 13.4 CP-02 recommendation

The report may recommend one of the following, without making the decision:

| Recommendation | Meaning |
|---|---|
| `GO — FOR HUMAN AUTHORITY DECISION` | A named candidate and named environment have sufficient evidence to be submitted for explicit approval. No test is authorized. |
| `GO WITH CONDITIONS — FOR HUMAN AUTHORITY DECISION` | A candidate/environment pair may be considered only after listed conditions are satisfied and verified. |
| `NO-GO` | One or more mandatory requirements are not met. |
| `BLOCKED` | The assessment cannot reach a defensible conclusion within the approved scope. |

CP-02 approval must identify the exact candidate, environment, versions/configuration, constraints, and evidence baseline. General approval of “E1” or “the local machine” is insufficient.

## 14. Mandatory Stop and Escalation Conditions

Stop the affected activity immediately and record the reason if any of the following occurs:

1. The requested observation exceeds the exact read-only authorization.
2. A command or application would write, install, download, enable, repair, configure, or otherwise change state.
3. The collection would expose credentials, tokens, private keys, cookies, secret values, or unrelated personal information.
4. A live external connection, network probe, or egress test appears necessary.
5. A candidate requires a new package, script, model, provider, API, MCP server, or other unapproved dependency.
6. The proposed environment exposes the real Registry, Knowledge Base, repository, source media, production data, or unrelated user workspace.
7. Input immutability, output separation, identity boundary, or offline condition is asserted but not evidenced.
8. Source documents conflict, a required version cannot be verified, or authority/acceptance is unclear.
9. A result would require interpreting lesson content, making an ICT judgment, deciding eligibility for Record 57, or deciding G1.
10. Any unexpected side effect, warning, permission prompt, elevation request, or state change occurs.
11. Evidence handling would require uploading raw host inventory or sensitive output to an unapproved destination.
12. A previously approved condition has changed or can no longer be verified.

Do not work around a stop condition. Return the issue to Human Authority for a separate decision.

## 15. Cost, Value, and Proportionality

The purpose of this assessment is to avoid premature implementation and avoid repeating work already supported by retained evidence.

| Activity | Expected decision value | Cost/risk posture | Decision rule |
|---|---|---|---|
| Review accepted plans and retained test evidence | High: identifies exact requirements and previously tested areas | Low; documentary only | Perform first. |
| Identify already-documented candidate capabilities | Medium to high | Low if limited to existing documentation | Use before live collection. |
| Bounded, separately authorized read-only inventory | Medium if presence/version evidence is material | Low to moderate; may reveal operational metadata | Perform only for unresolved decision-relevant gaps. |
| Re-run previously passed technical tests | Low absent a changed requirement or environment | Additional execution risk and possible duplication | Do not repeat without a documented gap. |
| Install, update, configure, or develop a candidate | Unknown value at this stage | Higher cost and change risk | Outside this procedure; requires a separate proposal and authorization. |
| Run SYN-A1-01 through SYN-A1-15 | Potentially high after prerequisites are met | Not justified until candidate and environment are approved | Requires separate explicit execution authorization. |

Do not prolong CP-02 to obtain perfect knowledge of unrelated host properties. Collect only evidence that changes the candidate/environment decision or materially affects the later synthetic test's safety and validity.

## 16. Relationship to CP-02 and the Accepted Synthetic Test Plan

This procedure supports the evidence-gathering portion of CP-02 — Candidate and Environment Approval. It does not replace the checkpoints or test prerequisites in `TOS-INTSEC-UC01-A1-STP-001`.

The controlled sequence is:

1. Review the accepted baseline and existing evidence.
2. If a material evidence gap remains, obtain a separate Read-only Collection Authorization.
3. Perform only the approved read-only observations and produce the records in §12.
4. Submit separate candidate and environment recommendations to Human Authority.
5. Human Authority decides whether to approve a named candidate/environment pair for the next stage.
6. If approved, prepare a distinct synthetic-test execution authorization request with exact scope, limits, operator, and run controls.
7. Execute no synthetic scenario unless that separate authorization is explicitly granted.

A CP-02 recommendation does not authorize fixture creation. Candidate/environment approval does not authorize the 15 synthetic tests. Synthetic test execution does not authorize actual A1 preflight or execution. A1 execution does not itself decide G1 or authorize A2. Production Authorization remains separate and has not been granted.

## 17. Acceptance Criteria for This Assessment Procedure

The procedure's later assessment output is reviewable only when:

- the exact candidate(s) and environment have been identified, or their absence is explicitly recorded;
- each material finding has an evidence class, source, date/time, and limitation;
- historical evidence is not represented as current proof;
- the capability matrix covers the accepted E1 capability profile without adding new A1 duties;
- candidate and environment findings remain separate;
- offline, read-only, and isolation claims are stated only at the enforcement level actually evidenced;
- gaps, unknowns, stop conditions, and cost/risk implications are recorded;
- no prohibited action, external contact, source access, project mutation, or test execution is claimed or performed; and
- the conclusion is framed as a recommendation for Human Authority, not an approval.

A negative, limited, insufficient-evidence, or blocked outcome can satisfy the procedure if it is accurate and complete.

## 18. Explicit Non-Authorizations

This document does not authorize:

- live host inventory or execution of the illustrative PowerShell commands in §10.2;
- selection, assignment, or approval of an A1 executor;
- software installation, update, download, repair, deployment, or code/configuration change;
- WSL2, Podman, Docker, Hyper-V, Windows Sandbox, or any runtime enablement/configuration;
- creation or modification of filesystem, identity, permission, ACL, firewall, or network boundaries;
- network access, egress testing, external calls, browsing, or provider integration;
- synthetic fixture creation or execution of SYN-A1-01 through SYN-A1-15;
- actual A1 preflight or A1 task execution;
- use of real Record 57 material or actual Registry/Knowledge Base data;
- A2–A5 execution, G1–G4 decisions, or any handoff; or
- Production Authorization.

## 19. Document Control and Version Record

| Field | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-ROA-001 |
| Version | v1.0 |
| Document Status | FINAL — PUBLISHED; ACCEPTED BY HUMAN AUTHORITY |
| Supersedes | Initial working draft for the same assessment procedure; no previously accepted version. |
| Change summary | Finalized scope, governing references, evidence classes, candidate and environment criteria, restricted read-only collection model, PowerShell query examples, stop conditions, cost/value rules, CP-02 relationship, and non-authorizations. |
| Prepared date | 2026-11-30 |
| Human Authority acceptance | ACCEPTED BY HUMAN AUTHORITY — USER-CONFIRMED |
| GitHub publication | VERIFIED ON MAIN |
| Execution authorization | NOT GRANTED |
| Synthetic test authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |

---

## 20. Final Determination

This document establishes a bounded procedure for assessing existing E1 candidate capabilities and existing environment evidence without authorizing technical changes or test execution.

The justified next step is documentary review first, followed—only if material gaps remain and Human Authority separately authorizes it—by narrowly scoped read-only evidence collection. If available evidence is insufficient to support a candidate or environment recommendation, the correct outcome is `INSUFFICIENT EVIDENCE` or `BLOCKED`, not an inferred PASS and not automatic implementation.

**Current determination:** Procedure finalized for publication. Candidate selection, current environment suitability, live read-only collection, synthetic test execution, actual A1 execution, and Production Authorization remain unapproved or unperformed as stated above.
