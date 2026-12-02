# TOS — First Integration Use-Case Prioritization Assessment

**Document ID:** TOS-INTSEC-UC-001  
**Version:** v1.0  
**Document Status:** FINAL — ACCEPTED BY HUMAN AUTHORITY (2026-12-02); PUBLISHED AND VERIFIED ON MAIN  
**Date:** 2026-11-30  
**Authority:** TOS Human Authority / System Owner  
**Scope:** Prioritization and bounded definition of the first Integration Security use-case candidate  
**Related Baseline:** TOS-INTSEC-BR-001 v1.0  
**Production Authorization:** NOT GRANTED

---

## 1. Executive Summary

This assessment determines which concrete TOS use case should be defined first under the accepted Integration Security requirements baseline.

**Priority recommendation:** define **UC-01 — Single-Source-Unit Educational Processing** as the first business use-case candidate. Assess **INT-01 — Model Provider** as the first possible integration category for that use case, but treat the need for an external model provider as a question to be established—not as an already-proven dependency.

The candidate maps directly to the existing bounded educational task: process one explicitly identified educational Source Unit through the five approved Educational Agents (A1–A5), subject to the existing G1–G4 Quality Gates and Human Authority controls. It does not create a new workflow, Agent, Gate, permission authority, or integration subsystem.

This prioritization is a **definition decision only**. It does not select a provider, establish that a remote provider is necessary, approve an Integration Profile, authorize external connectivity or disclosure of source material, authorize Agent execution, or authorize a technical test.

**Current determination:**

- First use-case candidate: **UC-01 — PRIORITY 1 / DEFINE FIRST**.
- First integration category to assess: **INT-01 Model Provider — CONDITIONAL CANDIDATE**.
- Requirement for a remote/external Model Provider: **NOT YET ESTABLISHED**.
- Exact Source Unit: **NOT SELECTED**.
- Provider, endpoint, credential, and implementation: **NOT SELECTED**.
- Operational execution readiness: **NOT ESTABLISHED**.
- External connectivity and Agent execution: **NOT AUTHORIZED**.
- Production Authorization: **NOT GRANTED**.

## 2. Purpose and Decision Question

The purpose is to prioritize the first practical business use case that can later provide a meaningful reason to assess one or more Integration Security controls.

The decision question is:

> Which bounded TOS use case offers the strongest present project value and clearest acceptance boundary, while avoiding unnecessary integrations, premature infrastructure choices, and unsupported claims of operational readiness?

This assessment compares four candidate categories already represented in the accepted Integration Security baseline:

1. Model Provider;
2. Data API;
3. MCP / External Tools; and
4. Inbound Events / Webhooks / Callbacks.

The comparison is qualitative and evidence-based. It is not a quantitative security score, procurement decision, provider ranking, or implementation design.

## 3. Governing Project Baseline

The following constraints govern this decision:

### 3.1 Existing bounded educational task

S10.1 defines the initial educational task as processing one explicitly identified educational Source Unit through the five approved Educational Agents, under the existing Quality Gates and Human Authority controls. A Source Unit comprises one identifiable source record, its explicitly associated and available source materials, traceable metadata, and any supporting evidence specifically authorized for the task.

The task boundary already exists. This assessment does not broaden it.

### 3.2 Five approved Agents and existing Gates

The approved Agent inventory remains:

| Agent | Existing responsibility | Boundary relevant to this use case |
|---|---|---|
| A1 | Source Inventory & Reconciliation | Establishes source identity, provenance, access/integrity observations, limitations, and task-specific eligibility for G1. |
| A2 | Educational Review & Extraction | Reviews only eligible, authorized, accessible source material and produces structured, source-linked educational records. |
| A3 | Evidence & Knowledge Validation | Evaluates claims against the available evidence and records validation outcomes, conflicts, and uncertainty. |
| A4 | Independent QC & Coverage | Independently assesses eligible outputs, traceability, quality, and coverage within the authorized task scope. It must not rewrite the work it assesses. |
| A5 | Knowledge Integration & Learning Record | Integrates only records eligible under the existing acceptance, QC, and controlled-integration rules. |

Existing Gates remain unchanged:

- **G1 — Source Readiness**;
- **G2 — Educational Record and Validation Readiness**;
- **G3 — Independent QC and Coverage Acceptance**; and
- **G4 — Controlled Knowledge Integration**.

An external provider, model output, tool, callback, or transport acknowledgement cannot pass a Gate, create an approval, establish Truth, authorize a Handoff, or change TOS lifecycle state.

### 3.3 Evidence and readiness limitations

The repository evidence distinguishes several different maturity levels:

- The five Agent roles, operational contracts, task boundary, acceptance criteria, and prompt packages are documented.
- S10.6 recorded ten individual synthetic Agent tests and five Handoff Interface Checks. The controlled simulation did not demonstrate actual independent Agent execution, real provider integration, deployment, or operational readiness.
- The Core Content Source Registry contains 115 records, but the Educational Workstream Completion Audit does not establish full-corpus source availability/authenticity, comprehensive content review, complete teaching extraction, corpus-wide validation, independent QC, or complete knowledge integration. A 115-record registry count is not evidence that all 115 sources have been reviewed or processed.
- The ID-15 record demonstrates basic Podman + WSL2 feasibility on the tested Surface Pro X ARM64 host, but does not finalize runtime selection or demonstrate independent TOS Agent execution, five-Agent capacity, or all required security/evidence controls.

These boundaries prevent the use-case selection from being misrepresented as authorization or proof of readiness.

## 4. Candidate Use Cases

### UC-01 — Single-Source-Unit Educational Processing

**Description:** Process exactly one explicitly identified and eligible educational Source Unit through the existing A1–A5 workflow. A Model Provider may be assessed for specific Agent operations only where a documented requirement shows that model inference is needed and an acceptable execution path is not otherwise available.

**Potential project value:** High. The use case advances the established educational knowledge-acquisition objective and has a bounded, pre-defined task and acceptance structure.

**Possible integration category:** INT-01 — Model Provider.

**Main concerns:** source/evidence disclosure, provider trust and data handling, secret access, network egress, Run-level evidence, runtime readiness, and preservation of A4 independence and G1–G4 authority boundaries.

**Assessment:** Highest-priority business use case to define. Remote Model Provider necessity and execution readiness remain unestablished.

### UC-02 — Source Metadata / Availability Reconciliation Through a Data API

**Description:** Use a specific external data service to retrieve or verify selected source metadata for A1, without processing lesson content through a model provider.

**Potential project value:** Medium and conditional. It becomes valuable if a concrete source-inventory or verification gap cannot be resolved from the approved registry and authorized source references alone.

**Integration category:** INT-02 — Data API.

**Main concerns:** provider/endpoint trust, provenance, rate/usage limits, credential scope, response validation, and avoiding the assumption that returned metadata proves source authenticity or educational coverage.

**Assessment:** Second candidate. No specific mandatory API dependency or service has been established.

### UC-03 — MCP / External Tool Access for Agent Workflows

**Description:** Give an Agent access to one or more external tools through an MCP server.

**Potential project value:** Unproven for the first bounded educational task. The existing workflow does not yet establish a need for a general-purpose tool-access layer.

**Integration category:** INT-03 — MCP / External Tools.

**Main concerns:** server and tool identity/version integrity, operation allowlisting, output trust, side effects, and a larger operational boundary.

**Assessment:** Defer. MCP must not be introduced merely to demonstrate integration capability.

### UC-04 — Inbound Events / Webhooks / Callbacks

**Description:** Allow an external service to initiate a TOS activity or send events into TOS.

**Potential project value:** Low for the currently defined single-Source-Unit educational task. No event-driven requirement is evidenced.

**Integration category:** INT-04 — Inbound Events.

**Main concerns:** endpoint protection, source authenticity, event freshness, replay/duplicate handling, correlation, and prevention of unauthorized downstream state changes.

**Assessment:** Defer until a concrete event-driven use case is identified.

## 5. Comparative Prioritization

| Candidate | Strategic value now | Scope clarity | Relative integration burden | Current readiness | Priority |
|---|---|---|---|---|---|
| UC-01 — Single Source Unit educational workflow | High | High at task level; exact Source Unit and any provider need remain undefined | High if a remote Model Provider is required, because source disclosure, secrets, egress, runtime, and Run evidence must be addressed | Not ready for execution | **1 — Define first** |
| UC-02 — Source metadata Data API | Medium / conditional | Medium-low; no mandatory API dependency established | Medium | Not ready; service and endpoint undefined | **2 — Reassess if needed** |
| UC-03 — MCP / External Tools | Unproven | Low; no required tool operation established | High | Not ready | **3 — Defer** |
| UC-04 — Inbound Events | Low | Low; no event-driven task established | High | Not ready | **4 — Defer** |

The ranking expresses relative project priority, not measured risk, quantified cost, or provider suitability. UC-01 ranks first because the underlying educational task is already defined and strategically relevant—not because an external Model Provider has already been proven necessary.

## 6. Final Recommendation and Decision Boundary

### 6.1 Recommendation

Define **UC-01 — Single-Source-Unit Educational Processing** first. Within that definition, assess **INT-01 — Model Provider** as a conditional integration candidate.

The first definition activity must explicitly determine whether the bounded workflow needs:

- a remote Model Provider;
- a locally available model/runtime capability; or
- no model-provider integration for some or all Agent operations.

A remote provider must not be assumed simply because the system is AI-agent-based. The need must be supported by the task, prompt, runtime, quality, and feasibility requirements.

### 6.2 Proposed scope boundary

Any later UC-01 proposal should retain the following limits:

1. Exactly one identified Source Unit and one bounded task context.
2. No broad Registry, mentorship, Latest Videos, or full ICT corpus coverage claim.
3. A1 establishes source identity, provenance, access/integrity observations, limitations, and task-specific eligibility before A2 receives eligible material.
4. A2 reviews only authorized and accessible source material. Extraction is not validation.
5. A3 validates claims against evidence; it does not infer source eligibility from Registry presence.
6. A4 remains independent and does not perform corrective rewriting of the work it assesses.
7. A5 integrates only eligible, validated, and QC-accepted records under G4.
8. G1–G4 and existing handoff contracts remain unchanged.
9. Provider/model output remains untrusted external information and cannot supply Authority, Gate disposition, Truth validation, or lifecycle transitions.
10. Any model-provider call is limited to an individually justified operation and the exact approved input/output scope. No blanket Agent-wide or provider-wide access is implied.
11. No MCP, Data API, webhook, or other integration is included unless a separately evidenced requirement justifies it.
12. No trading decision, signal generation, live market operation, production activity, or unrelated source discovery is within this use case.

This is a design boundary for the next definition step. It is not a live task assignment, Integration Profile approval, or Run authorization.

## 7. Minimum Definition Inputs for UC-01

The next definition step should establish the following before any provider is selected:

| Definition area | Required decision/input | Current state |
|---|---|---|
| Business objective | What decision or deliverable should the single-Source-Unit run produce? | Bounded educational workflow exists; exact acceptance target for the selected Source Unit not yet instantiated. |
| Source Unit | Exact source record, authorized materials, locator, provenance, and availability | Not selected. |
| Consumer scope | Which of A1–A5 actually require model inference, and for what task operation? | Agent responsibilities exist; operation-level model need not established. |
| Execution mode | Remote model, local model/runtime, or no provider integration | Not decided. |
| Operation inventory | Exact inference operations, input/output boundaries, and operation impact classification | Not defined. |
| Data flow | Exact fields/material entering and leaving each operation; DC classification and minimization | Not defined for a concrete Source Unit. |
| Provider trust | Exact provider, endpoint, trust evidence, terms, retention, reuse/training, subprocessors, location, deletion, and incident terms | No provider selected or assessed. |
| Secret use | Whether a service credential is needed; scoped Credential Reference, consumer, operation, endpoint, and validity | Not defined; no secret use authorized. |
| Network boundary | Destination allowlist, workload binding, DNS/TLS, internal/management protection, and egress trace | Requirements baseline exists; implementation/effectiveness not established. |
| Run evidence | Run identity, input and prompt/profile versions, execution identity, provider interaction metadata, outputs, validation, handoffs, decisions, and cleanup evidence | Complete Run-level integrity not independently established. |
| Runtime | Selected runtime candidate and evidence that required boundaries can be enforced | Not finalized. |
| Acceptance and recovery | Task-specific acceptance criteria, stop conditions, failure handling, retry/idempotency, cleanup, and recovery | Existing generic criteria exist; concrete run-specific mapping remains to be defined. |

## 8. Mandatory Preconditions Before Real External Connectivity or Source Disclosure

The following are prerequisites, not optional enhancements. Their order may be refined in a later plan, but no real provider connection or real Source Unit disclosure may occur until all applicable conditions are satisfied and separately authorized.

1. **Provider and endpoint trust assessment:** identify the exact provider and endpoint; review evidence of identity, intended purpose, service terms, data retention, model training/reuse, onward sharing/subprocessors, location/residency, deletion, and incident handling.
2. **Data disclosure decision:** identify the exact payload and fields crossing the TOS boundary. Source content and associated evidence may be DC-2. Public availability does not automatically remove source/evidence handling obligations. Disclose only the minimum approved material under compatible provider terms. If compatibility cannot be established, do not disclose it.
3. **Secret Boundary:** establish a credential path scoped to the approved consumer/service, provider/endpoint, operation, and validity. Raw secrets must not enter prompts, ordinary workspaces, handoffs, Evidence, Trace/Audit records, logs, or the repository. Credential availability does not itself authorize an operation.
4. **Network Egress enforcement:** define and demonstrate the applicable default-deny, destination allowlist, workload-bound access, DNS/TLS validation, internal/management-network protection, inbound restrictions, and traceability controls. The RT-13 through RT-17 results do not establish network-egress enforcement.
5. **Workspace and Run evidence:** define per-workload workspace boundaries and complete Run-level evidence capture, integrity, access, retention, and cleanup. Evidence and Trace must remain protected from ordinary workspace cleanup, and secrets must not be logged.
6. **Runtime readiness:** resolve the applicable ID-15 prerequisites and make an evidence-based runtime decision. Podman + WSL2 is a demonstrated feasibility candidate on the tested host, not a selected or production-approved TOS runtime.
7. **Actual Agent readiness:** distinguish synthetic prompt simulation from real Agent execution. Establish source eligibility/accessibility, runtime support, operational control, handoff and Gate behavior, and the specific acceptance evidence required for the bounded task.
8. **A4 independence:** define how independent QC is preserved if any provider/model or shared execution service is used across multiple Agents. Do not assume that separate prompts or model calls alone establish effective independence; equally, do not introduce a second provider without a demonstrated need.
9. **Bounded plan and authorization:** produce a use-case-specific Integration Profile proposal and a separate implementation/verification plan with acceptance criteria, data boundaries, limits, evidence, failure handling, cleanup, and recovery. Obtain Human Authority acceptance, verified repository publication where required, and separate explicit execution authorization before state-changing work or live external connectivity.

## 9. Risks and Controls Specific to the First Use Case

| Risk | Why it matters | Required treatment before execution |
|---|---|---|
| Unnecessary remote provider dependency | The use case may be achievable through another approved execution mode | Establish provider necessity before selection or connection. |
| Source/evidence disclosure | Educational source material may be DC-2 and provider retention/reuse conditions may be incompatible | Classify exact payload; minimize; assess provider terms; fail closed if unresolved. |
| Provider output treated as authoritative | Model output can contain errors, omissions, or unsupported interpretations | Preserve source attribution and uncertainty; use A3 validation and A4 independent QC. |
| Gate or Authority bypass | Provider output or callback could be misinterpreted as approval | Only existing TOS owners and Human Authority can make applicable decisions. |
| A4 independence weakened | Shared model/service/context may create correlated review errors | Define independence safeguards and acceptance evidence before execution. |
| Credential exposure | API credentials can leak through prompts, logs, workspace, or handoff | Use the accepted Secret Boundary; raw secrets stay outside Agent-visible content and ordinary records. |
| Unrestricted egress | An Agent or compromised tool may reach unapproved destinations | Enforce and verify workload-bound allowlisted egress before real connectivity. |
| Incomplete Run record | Without complete evidence, results cannot be independently reconstructed | Define and test Run-level evidence integrity before operational use. |
| Overgeneralized coverage claim | One Source Unit cannot demonstrate full-corpus coverage | Restrict all claims to the selected Source Unit and explicit task scope. |

## 10. What This Assessment Does Not Authorize

This document does not authorize:

- selection, activation, or connection of any Model Provider, Data API, MCP server, external tool, or webhook service;
- transmission of real source content, DC-2 Evidence, or operational data to an external service;
- creation, issuance, or use of live credentials;
- enabling external network egress for any TOS workload;
- installation or configuration of an MCP server, API client, webhook endpoint, proxy, firewall, secret store, runtime, or other infrastructure;
- execution of any Educational Agent against a real Source Unit;
- modification of the official Registry or Knowledge Base;
- changes to C1–C7, D0–D14, the five-Agent inventory, or G1–G4;
- any technical test, deployment, trading operation, or production activity; or
- Production Authorization.

A synthetic-only connectivity/security test, if later justified, must be separately scoped and authorized. It would not count as UC-01 execution or as evidence of educational task performance.

## 11. Next Bounded Work Item

After this assessment is formally accepted, the next proposed work item is:

**UC-01 Definition — Single-Source-Unit Educational Workflow / Conditional INT-01 Assessment.**

That work should produce a use-case specification and draft Integration Profile inputs, limited to:

- business objective and expected task deliverable;
- Source Unit selection criteria (without conducting lesson research as part of this definition step);
- Agent-by-Agent operation inventory and proof of any model-inference need;
- decision between remote provider, local execution capability, or no provider integration;
- minimal data flow and data-class mapping;
- provider trust questions, if a remote provider is shown to be necessary;
- Secret Boundary, network, workspace, Run evidence, and A4 independence requirements;
- acceptance evidence, stop conditions, failure handling, and recovery needs; and
- explicit non-authorizations and the next approval gate.

Provider comparison/selection, real connectivity, source disclosure, practical tests, and Agent execution must remain separate decisions and require their own approval.

## 12. Final Assessment Determination

**Priority recommendation:** UC-01 — one educational Source Unit through the existing A1–A5 workflow.  
**Integration category for first assessment:** INT-01 Model Provider, conditional on proving that a remote provider is required.  
**Other integration categories:** UC-02 Data API remains conditional; UC-03 MCP and UC-04 Inbound Events are deferred.  
**Exact Source Unit:** NOT SELECTED.  
**Provider / endpoint:** NOT SELECTED.  
**Integration Profile approval:** NOT GRANTED.  
**Operational execution readiness:** NOT ESTABLISHED.  
**External connectivity / Agent execution:** NOT AUTHORIZED.  
**Production Authorization:** NOT GRANTED.

**Final determination:** PASS — PRIORITIZATION AND FIRST USE-CASE CANDIDATE DEFINED; EXECUTION READINESS AND PROVIDER NECESSITY NOT ESTABLISHED.

## 13. Governance, Acceptance, and Version Record

This document is final for the current prioritization scope and was accepted by Human Authority on 2026-12-02; publication on main was verified. Acceptance does not approve a provider or authorize integration execution.

Acceptance means that the relative priority and the bounded UC-01 definition direction are accepted. It does not mean that a remote Model Provider is required, selected, trusted, or approved; that an Integration Profile is approved; that source material may be disclosed; that controls are implemented or tested; or that a test or Agent execution is authorized.

Any material change to the selected use case, Source Unit scope, operation inventory, data classes, provider, endpoint, or security boundary requires controlled review and versioned change under the accepted TOS governance and Integration Security requirements.

| Version | Date | Status | Change |
|---|---|---|---|
| v0.1 | 2026-11-30 | Working Assessment | Initial comparison of four integration use-case candidates and first prioritization recommendation. |
| v1.0 | 2026-11-30 | Final — Accepted by Human Authority (2026-12-02); Published and Verified on Main | Completed final review; qualified INT-01 as conditional on proving remote-provider necessity; clarified one-Source-Unit scope, existing A1–A5/G1–G4 boundaries, prerequisites, risks, readiness limitations, and non-authorizations. |

---

## 14. Repository Source Baseline

The following repository documents were fetched from `main` for this assessment. Git Blob SHAs identify the exact source-file contents reviewed; they are not commit SHAs.

| Source | Repository path | Git Blob SHA |
|---|---|---|
| Integration Security Baseline v1.0 | `TOS_Integration_Security_Baseline_Reconciliation_v1.0_FINAL.md` | `6510140fa69a9c5c77eea7a6563c910436065996` |
| S10.1 Bounded Educational Agent Task Definition v1.0 | `TOS_Stage_10.1_Bounded_Educational_Agent_Task_Definition_v1.0_FINAL.md` | `261de11a4710fb8a2fc1b82c4962bd631837fa91` |
| S10.2 Representative Input Package v1.0 | `TOS_Stage_10.2_Representative_Input_Package_v1.0_FINAL.md` | `46526c6e7896f2d40424c4f8c3b425587ae2263d` |
| S10.3 Task-Level Acceptance Criteria v1.0 | `TOS_Stage_10.3_Task_Level_Acceptance_Criteria_v1.0_FINAL.md` | `fdf022abd8e73210deb9fa3335cec3b8f88abb30` |
| S10.5 Individual Agent Prompt Engineering v1.0 | `TOS_Stage_10.5_Individual_Agent_Prompt_Engineering_v1.0_FINAL-1.md` | `fa4bac4a33b9261a64ccf0a9810dbb9d9a1f2fb6` |
| S10.6 Controlled Synthetic Test Execution Results v1.0 | `TOS_S10.6_Controlled_Synthetic_Test_Execution_Results_Report_v1.0_FINAL.md` | `10035d5caa8c717f57830bdfe6e166af2118ce56` |
| Educational Workstream Completion Audit v1.0 | `TOS_Educational_Workstream_Completion_Audit_v1.0-1.md` | `fa59975ee5959dc7d9cf640fc9ed0c4a8717a141` |
| ID-15 Parent Track Document-Control Reconciliation v1.0 | `TOS_ID-15_Parent_Track_Document_Control_Reconciliation_v1.0.md` | `0042c54241876bdb71f3f18ed3de73045e1957fe` |
| ID-15N Minimum Runtime Isolation Test Plan v1.0 | `TOS_ID-15N_Minimum_Runtime_Isolation_Test_Plan_v1.0_FINAL.md` | `e457ba34a7d556526e495f2534dff6d874860f58` |
| ID-15N Runtime Feasibility Results Report v1.0 | `TOS_ID-15N_Runtime_Feasibility_Results_Report_v1.0_FINAL.md` | `17a3b6741f484285d2c2469874a8ef459e690012` |
| Execution Environment Feasibility / Security Test Progress v1.1 | `TOS_External_Memory/TOS_Execution_Environment_Feasibility_Security_Test_Progress_v1.1_FINAL.md` | `9364a1fe5d8270f9990fcce08bc96c34b1631ba4` |
| Educational Agent Pre-Implementation Readiness Verification v1.0 | `TOS_Educational_Agent_Pre_Implementation_Readiness_Verification_v1.0_FINAL.md` | `091a6b7600e7cd689a46cb8a2e65553f680bd504` |

**End of Document — TOS-INTSEC-UC-001 v1.0**
