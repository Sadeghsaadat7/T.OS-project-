# TOS — Integration Security Baseline Reconciliation & Requirements

**Document ID:** TOS-INTSEC-BR-001  
**Version:** v1.0  
**Document Status:** FINAL — ACCEPTED BY HUMAN AUTHORITY (2026-12-02); PUBLISHED AND VERIFIED ON MAIN
**Date:** 2026-11-30  
**Scope:** Architecture ownership reconciliation, integration-security requirements, and design-level acceptance criteria  
**Authority:** TOS Human Authority / System Owner  
**Production Authorization:** NOT GRANTED

---

## 1. Executive Summary

This document establishes the reconciled Integration Security requirements baseline for TOS. It maps the previously accepted integration-security principles and the 14 INT-SEC requirements to the frozen C1–C7 and D0–D14 architecture, defines the minimum Integration Profile, clarifies authorization intersection and operation-impact handling, and records design-level acceptance criteria for each requirement.

The review finds that the frozen architecture already provides the necessary ownership boundaries. **D6 remains the owner of the external-interaction boundary.** Existing C and D responsibilities remain intact. Integration Security is a cross-cutting requirements and control concern that uses those existing owners; it does not require a new architectural stage, Agent, Gate, permission engine, integration platform, credential manager, or security subsystem.

The 14 requirements are sufficiently defined at the requirements-baseline level by this document. That does **not** mean they are implemented, technically enforced, tested, or proven. Provider selection, implementation mechanisms, quantitative limits, and runtime acceptance tests remain separate future decisions. No integration provider, endpoint, MCP server, tool, credential technology, network implementation, or test is selected or authorized here.

**Current determination:**

- Architecture ownership reconciliation: **PASS**.
- Integration Profile minimum semantics: **DEFINED**.
- Authorization-intersection rule: **DEFINED**.
- S0/S1/S2 operation-impact and approval baseline: **DEFINED**.
- INT-SEC-01 through INT-SEC-14 requirements: **DEFINED at requirements level**.
- Technical implementation and control effectiveness: **NOT ESTABLISHED**.
- Production Authorization: **NOT GRANTED**.

## 2. Purpose, Scope, and Non-Goals

### 2.1 Purpose

The purpose of this document is to:

1. reconcile Integration Security with the frozen TOS architecture;
2. preserve the existing ownership and Authority model;
3. define a minimum versioned Integration Profile;
4. define how applicable authorization conditions combine without creating a universal Permission Engine;
5. establish the S0/S1/S2 operation-impact model and minimum approval expectations;
6. specify the 14 INT-SEC requirements and their design-level acceptance criteria;
7. integrate the accepted Network Egress, Secret Boundary, Data Classification, and Retention principles; and
8. state what remains undecided, unimplemented, untested, or unauthorized.

### 2.2 Scope

This is an architecture and requirements document. It defines expected behavior and boundaries, not technical implementation. It applies to four integration categories:

| ID | Integration type | Typical boundary concern |
|---|---|---|
| INT-01 | Model Provider | Model request/response, provider trust, data handling, output validation, and operation permissions. |
| INT-02 | Data API | Provider and endpoint integrity, data retrieval or mutation, data classification, provenance, and response validation. |
| INT-03 | MCP / External Tools | Server and tool identity/version/integrity, approved tool inventory, operation permissions, and side effects. |
| INT-04 | Inbound Events / Webhooks / Callbacks | Source authenticity, endpoint protection, event freshness, replay/duplicate handling, correlation, and controlled admission. |

These are integration categories, not separate TOS subsystems.

### 2.3 Non-Goals

This document does not:

- select or approve any provider, endpoint, API, MCP server, tool, webhook service, protocol, or vendor;
- define a generic Integration Platform, Permission Engine, Credential Management System, Security Platform, or new Agent/Gate;
- choose firewall, proxy, NAT, DNS, routing, certificate, secret-vault, SDK, runtime, container, or orchestration technologies;
- redefine C1–C7, D0–D14, Agent authority, Gate semantics, Evidence/Truth, Logic, Handoff, or Runtime Permission;
- define numeric timeout, rate, payload-size, retry, or retention values without an approved use case and supporting requirements;
- claim that any integration-security control has been implemented or tested;
- authorize installation, configuration, external connectivity, credential use, data transfer, or runtime testing; or
- grant Production Authorization.

## 3. Evidence Basis and Repository Source Baseline

The source documents below were fetched from the repository's `main` branch for this reconciliation on 2026-11-30. The values are Git Blob SHAs of the fetched file contents. They identify the source versions used for this review; they are not claims about a single commit SHA for the entire repository snapshot.

| Source | Repository path | Git Blob SHA |
|---|---|---|
| C1 — Agent Operational Contract | `TOS_Stage_C1_Agent_Operational_Contract_Framework_Final_v1.0.md` | `87696b0e5809d6532e3228fc9f5a4fe027099bf5` |
| C2 — Work Object Specification | `TOS_Stage_C2_Work_Object_Specification_Architecture_Final_v1.0.md` | `32cb5042fd1d5aeeaddcd61fd1761b7ff10537b9` |
| C3 — State & Lifecycle | `TOS_Stage_C3_State_and_Lifecycle_Specification_Architecture_Final.md` | `e7cb1218a6ee061d4c295e94ac20b62f20c15797` |
| C4 — Gate Specifications | `TOS_Stage_C4_Gate_Specifications_Architecture_Final_v1.0.md` | `603c6846e4aef4bfee859567ac5ab22539f4e267` |
| C5 — Evidence & Truth | `TOS_Stage_C5_Evidence_Truth_Specification_Final_v1.0.md` | `c48265f742579ebbccdfe07affad5ac30a8995bc` |
| C6 — Logic Operational Specification | `TOS_Stage_C6_Logic_Operational_Specification_Final_v1.0.md` | `9ba8e56da210e2a090baf6699ff2011fef73b371` |
| C7 — Handoff Protocol | `TOS_Stage_C7_Handoff_Protocol_Final_v1.0.md` | `1b20dd7e2b07bcfadd211db2eb8967bb19e598f5` |
| D0 — Stage D Boundary | `TOS_Stage_D0_Stage_D_Boundary_Definition_Final_v1.0.md` | `cf14b9f7e622fed465de662c77c7ed169e2a79a3` |
| D1 — Operational Coordination | `TOS_Stage_D1_Operational_Coordination_Architecture_Final_v1.0.md` | `7b22e9ea4eeafcd2826bd3e0f24d025fe12541f0` |
| D2 — Runtime Control | `TOS_Stage_D2_Runtime_Control_Architecture_Final_v1.0.md` | `7868f116aefadbf9491e312a1e529972baaafcc4` |
| D3 — Operational Continuity | `TOS_Stage_D3_Operational_Continuity_Architecture_Final_v1.0.md` | `fba0cf605249db26f78b81bed45784c693fe0c35` |
| D4 — Observability & Traceability | `TOS_Stage_D4_Minimal_Observability_Traceability_Architecture_Final.md` | `810bd7c0280397248feacea41efa7efc39a63ae0` |
| D5 — Failure & Recovery | `TOS_Stage_D5_Failure_Recovery_Architecture_Final_v1.0.md` | `041e65454023e5c59ceee63a665a2d87e1c0c960` |
| D6 — External Boundary | `TOS_Stage_D6_External_Boundary_Architecture_Final_v1.0.md` | `07639fab58b7ca6c45f34e92359290bd8de7e174` |
| D7 — Authority Preservation | `TOS_Stage_D7_Authority_Preservation_Architecture_Final_v1.0.md` | `1222f01edcd2067c82d3625091cdc8b367381160` |
| D8 — Identity & Correlation | `TOS_Stage_D8_Identity_Correlation_Architecture_Final_v1.0.md` | `b4eb3f7a9ee99875619bc4d5d2c8a58913306350` |
| D9 — Traceability & Observability | `TOS_Stage_D9_Operational_Traceability_Observability_Architecture.md` | `89a27cca02e7da2b0ffa46207e94049e7185b77f` |
| D10 — Operational Knowledge Validation & Learning | `TOS_Stage_D10_Operational_Knowledge_Validation_Learning_Architecture.md` | `759114bf08e9d0cea158e55b75f3c8f6ee686c54` |
| D11 — Operational Knowledge Governance & Evolution | `TOS_Stage_D11_Operational_Knowledge_Governance_Evolution_Architecture.md` | `1473de29c62dbcb6d3ae545c6d8bc1c6cc0a8428` |
| D12 — Operational Knowledge Application | `TOS_Stage_D12_Operational_Knowledge_Application_Architecture_Final.md` | `397b042ba917a60a3752262fb38a5ae8eb9241eb` |
| D13 — Operational Determination | `TOS_Stage_D13_Operational_Determination_Architecture_Final_v1_0.md` | `b6f375f886a0170cf9e36ecc29bc475ff788599d` |
| D14 — Architectural Gap Analysis & Closure | `TOS_D14_Architectural_Gap_Analysis_Stage_Closure_v1.0.md` | `9106577ece132256b5a59959c6941861cf872ef6` |
| Execution Environment Security Test Progress v1.1 | `TOS_External_Memory/TOS_Execution_Environment_Feasibility_Security_Test_Progress_v1.1_FINAL.md` | `9364a1fe5d8270f9990fcce08bc96c34b1631ba4` |
| Canonical Document Version Consistency S10.4 | `TOS_Stage_10.4_Canonical_Document_Version_Consistency_v1.0_FINAL.md` | `e71df1ca6e231f590624588c1b6cbee279e8a134` |

The S10.4 baseline records C1–C7 and D0–D14 as FINAL / FROZEN / CLOSED and establishes that conflicting embedded status text is stale historical metadata when a later explicit Human Authority decision controls. This document therefore uses those frozen architectures as constraints and does not reopen them.

A repository code search for `INT-SEC` did not locate a dedicated canonical requirements document at the time of this review. The INT-SEC identifiers and cross-cutting security principles are therefore formalized by this document as the requirements baseline; their prior existence as accepted project working decisions is not represented as prior repository publication.

The execution-environment progress report states that network egress restrictions and policy enforcement, secret/credential access boundaries, and full Run-level evidence integrity were not established by RT-13 through RT-17. The current document does not upgrade those gaps or infer controls from unrelated test results.

## 4. Frozen Architecture Constraints and Ownership

The following constraints govern Integration Security:

1. **D6 owns the external-interaction boundary:** admission, boundary constraint/protection, isolation, and boundary outcome. D6 does not own the external provider, internal semantics, execution, Truth, Authority, or Lifecycle.
2. **D6 admission is not authorization:** admission does not create Agent authority, Runtime Permission, Human/System Owner Authority, Truth Validation, Gate disposition, or Lifecycle transition.
3. **C1 and the current Assignment constrain the Agent:** an Assignment may narrow Contract scope but cannot expand the Agent's standing authority. Integration access cannot expand either.
4. **C2 owns Work Object identity and structure; C3 owns lifecycle and transitions; C4 owns Gate decisions.** External responses or callbacks cannot redefine or directly mutate these domains.
5. **C5 owns Evidence and Truth; C6 owns Logic.** Provider output, API response, model response, or MCP result is external information, not automatically Evidence, Truth, or validated Logic.
6. **C7 owns controlled Handoff execution.** External delivery or transport acknowledgments do not redefine Handoff identity, authorization, eligibility, completion, retry, or idempotency.
7. **D1 coordinates authorized flows; D2 controls Runtime conditions; D3 preserves continuity; D5 owns bounded Recovery.** None of these responsibilities is transferred to an integration provider or a new integration layer.
8. **D4 provides foundational observation/trace points; D9 owns end-to-end operational Traceability and Observability.** D8 owns operational Identity and Correlation. Integration Security consumes these capabilities without creating parallel owners.
9. **D7 preserves existing Authority boundaries.** It does not issue permissions or resolve conflicts by inference.
10. **D10–D13 retain knowledge and determination boundaries.** External content may be considered only through the appropriate evidence, validation, governance, application, and determination processes.
11. **Human Authority remains final** for architecture, approved policies, integrations, exceptions, controlled changes, and any separate authorization reserved to the System Owner.

### 4.1 Ownership Map

| Concern | Existing owner | Integration Security relationship |
|---|---|---|
| Agent capability and permitted work | C1 + current Assignment | Defines what the consumer Agent may do; an Integration Profile cannot enlarge it. |
| Work Object identity and structure | C2 | Provides controlled work context; external content cannot redefine it. |
| Lifecycle and transitions | C3 | Integration events cannot directly mutate lifecycle state. |
| Gate decisions | C4 | External responses cannot fabricate, bypass, or override Gate outcomes. |
| Evidence and Truth | C5 | External source material must follow Evidence/provenance/validation rules; integration success is not Truth. |
| Logic | C6 | External content cannot silently redefine or validate TOS Logic. |
| Handoff | C7 | External transfer cannot redefine Handoff; use C7 where a TOS Handoff actually occurs. |
| Operational coordination | D1 | Routes authorized flows; does not create permissions. |
| Runtime control and permission | D2 | Enforces applicable Runtime constraints; does not create Authority or execute Work. |
| Operational continuity | D3 | Preserves continuity context; does not decide Runtime permission, Authority, or Recovery. |
| Observation foundations | D4 | Provides foundational observation and Trace Points. |
| Failure and Recovery | D5 | Owns bounded Recovery; does not create an unlimited retry engine. |
| External interaction boundary | D6 | Owns admission, boundary protection, isolation, and boundary outcome. |
| Authority preservation | D7 | Preserves existing Authority boundaries; does not grant access. |
| Identity and Correlation | D8 | Preserves identities and correlations for providers, servers, tools, consumers, events, and interactions where required. |
| End-to-end Traceability and Observability | D9 | Preserves trace association, continuity, integrity, attribution, and gap visibility. |
| Knowledge validation and learning | D10 | External information may be considered through traceable evidence and explicit validation criteria. |
| Knowledge governance and evolution | D11 | Preserves source attribution, provenance, and governed knowledge status. |
| Controlled knowledge application | D12 | Controls contextual use; integration success does not grant applicability or Runtime Permission. |
| Operational determination | D13 | Accepts authorized, context-bound inputs and qualifies operational usability; input integrity is not Truth confirmation. |
| Architectural/system authority | Human Authority | Final approval for policy, integration approval, changes, exceptions, and separately authorized execution. |

### 4.2 Requirement Applicability by Integration Type

The requirements apply according to the actual interaction surface; a requirement is not waived merely because an integration uses a different protocol or provider label.

| Requirement | Model Provider (INT-01) | Data API (INT-02) | MCP / External Tools (INT-03) | Inbound Events (INT-04) |
|---|---|---|---|---|
| INT-SEC-01 Approved Integration Only | Required | Required | Required | Required |
| INT-SEC-02 Authorization Intersection | Required | Required | Required | Required for event admission and every downstream operation |
| INT-SEC-03 Provider Trust Assessment | Required | Required | Required | Required for originating system/provider |
| INT-SEC-04 MCP Server and Tool Integrity | N/A unless MCP is used | N/A unless MCP is used | Required | N/A unless an MCP component is part of the event path |
| INT-SEC-05 Operation Impact Classification | Required per exposed operation | Required per exposed operation | Required per tool operation | Required for any event-triggered operation |
| INT-SEC-06 Input/Output Validation | Required | Required | Required | Required |
| INT-SEC-07 Reliable Execution and Retry | Required where retries/uncertain outcomes exist | Required where retries/uncertain outcomes exist | Required where retries/uncertain outcomes exist | Required for delivery, duplicate, and downstream retry behavior |
| INT-SEC-08 Integration Auditability | Required | Required | Required | Required |
| INT-SEC-09 Endpoint Integrity | Required | Required | Required | Required for the receiving endpoint and any outbound response path |
| INT-SEC-10 MCP Server Identity and Version | N/A unless MCP is used | N/A unless MCP is used | Required | N/A unless an MCP component is part of the event path |
| INT-SEC-11 Inbound Event Protection | N/A unless receiving inbound events | N/A unless receiving inbound events | N/A unless receiving inbound events | Required |
| INT-SEC-12 Provider Data Handling | Required | Required | Required | Required for event payloads and provider-held data |
| INT-SEC-13 Side-effect Approval | Required for S1/S2 operations | Required for S1/S2 operations | Required for S1/S2 tools | Required for every S1/S2 downstream effect |
| INT-SEC-14 Integration Change Control | Required | Required | Required | Required |

`N/A` means the specific interaction type is not present in the integration being assessed; it does not exempt a composite integration that includes that component. For example, an inbound event that triggers an MCP tool call must satisfy the inbound-event requirements and the applicable MCP/tool requirements.

## 5. Integration Profile — Minimum Required Semantics

An Integration Profile is the versioned, reviewable definition of one approved integration boundary and its permitted use. It is **policy/configuration metadata**, not an execution engine, permission authority, or credential store. A profile is not usable merely because it exists; it must be approved, in effect, and applicable to the current consumer, Assignment, operation, endpoint, and data classes.

### 5.1 Minimum Fields

| Field | Required meaning |
|---|---|
| Integration ID | Stable identifier for the integration relationship. |
| Profile Version | Immutable version identifier; operations are bound to the effective version used. |
| Integration Type | INT-01 Model Provider, INT-02 Data API, INT-03 MCP / External Tools, or INT-04 Inbound Events. |
| Provider Identity | Exact provider/originating-system identity and the evidence basis for identifying it. |
| Provider Trust Record | Assessment status, intended purpose, sources/evidence, limitations, reviewer/authority reference, review date, and reassessment/expiry trigger. |
| Direction and Interaction Mode | Explicit outbound, inbound, or bidirectional direction and the relevant request/response, tool-call, or event/callback mode. |
| Endpoint Binding | Approved endpoint reference and identity constraints; endpoint changes are controlled under INT-SEC-09/14. |
| Consumer Binding | Exact Agent, workload, or service identity permitted to consume the integration. A wildcard consumer is not allowed by default. |
| Allowed Operations | Explicit operation/tool/action allowlist; provider-level access alone is insufficient. |
| Operation Impact | S0, S1, or S2 classification for each operation. |
| Input Data Classes | Data classes the consumer may send or disclose to the provider. |
| Output Data Classes | Data classes expected/allowed to return and the internal handling restrictions. |
| Credential Reference | Non-secret reference to the separately controlled credential/secret record. Never store raw secret material. |
| Secret Scope | Consumer/service, permitted operation, target provider/endpoint, data scope where relevant, and validity window for secret use. |
| Permission Context | References to applicable C1 Contract, current Assignment, D2 Runtime Permission, D6 admission, and any required existing approval/Authority. |
| Limits | Approved bounds for request size, response size, rate, concurrency, duration, and usage/quota where relevant. Numeric values are supplied by the use case and approved separately. |
| Provider Data Policy | Purpose, disclosure, retention, reuse/training, sharing/subprocessor, location/residency where relevant, deletion/hold, and incident-notification expectations. |
| Input/Output Contract | Expected schemas, content types, validation rules, and prohibited/unsafe output classes. For inbound events, this includes approved event types and source/event binding. For MCP, it includes the individually approved tool inventory and input/output contracts. |
| Reliability Policy | Timeout, duplicate handling, retry eligibility, idempotency/reconciliation expectations, and escalation path. Numeric retry/timeout values are use-case-specific. |
| Trace/Audit Requirements | Required event metadata and redaction rules, referencing D4/D9/D8/C5 as applicable. |
| Approval Record | Approving authority/reference, scope of approval, conditions, effective date, review date, and expiry. |
| Status | Proposed, Approved, Suspended, Expired, Revoked, or Superseded as profile governance descriptors. These are profile statuses, not C3 lifecycle states. |

### 5.2 Profile Rules

1. A profile must be specific enough to determine the provider, endpoint, consumer, operations, data classes, side-effect class, secret reference, conditions, and approval scope.
2. The profile must not contain raw passwords, API keys, private keys, bearer tokens, recovery codes, session cookies, or other secret values.
3. The profile cannot grant or override permission outside C1, the current Assignment, D2 Runtime constraints, D6 boundary admission, or the applicable existing Authority/approval boundary; each remains an independent condition.
4. Profile approval is not perpetual. Expiry, suspension, revocation, material change, or loss of a required trust condition removes eligibility for new operations.
5. An operation must be bound to the profile version and policy context under which it is attempted. Historical operations must not silently resolve to a newer profile version.
6. Where a relevant field is unknown, missing, ambiguous, or inconsistent, the integration is not eligible for the affected operation.
7. No default wildcard endpoint, consumer, operation, credential scope, or data class is permitted.

## 6. Authorization Intersection and Operation Admission

### 6.1 Core Rule

An integration operation may proceed only when **every applicable permission and boundary condition is independently satisfied**. This is a conjunctive decision rule, not a merger of authority owners and not a new Permission Engine.

Conceptually:

```text
OPERATION ALLOWED
    only if all applicable conditions are satisfied:

    Approved + Current Integration Profile
AND Correct Consumer / Agent Identity
AND C1 Contract permits the capability
AND Current Assignment permits this specific work and scope
AND D2 Runtime state/permission allows execution
AND D6 admits this provider, endpoint, direction, and interaction
AND Required operation-level Authority / approval exists
AND Required secret access is independently permitted (if a secret is needed)
AND Input/output data classes and provider policy are compatible
AND Operation-specific safety, limit, and validation conditions pass
AND C7 authorization/eligibility passes, when a TOS Handoff is involved
```

D7 preserves the established Authority boundary; it is not an additional permission issuer. C4 is consulted only where a relevant Gate is part of the governing workflow. C7 is applicable to an actual TOS Handoff, not automatically to every API call. D3 continuity conditions and D5 recovery conditions are applied where the flow requires them; they do not replace Runtime Permission or operation authorization.

### 6.2 Distinctions That Must Remain Separate

| Concept | Meaning | Does not imply |
|---|---|---|
| Integration Profile approval | The integration relationship is approved within a defined scope and period. | Permission for every Agent, Assignment, operation, endpoint, data class, or side effect. |
| C1 Contract permission | The Agent has a standing capability within its Contract. | Permission for the current Assignment or every specific operation. |
| Assignment authorization | The current work and scope are authorized for that Agent. | Runtime permission, boundary admission, or approval for an undeclared side effect. |
| D2 Runtime Permission | Runtime conditions allow the relevant execution. | Semantic Authority, provider approval, or permission to exceed the Assignment. |
| D6 Boundary Admission | The external interaction may cross the defined boundary under applicable boundary rules. | Agent authority, Runtime Permission, Truth, Lifecycle transition, or Handoff completion. |
| Operation-level approval | A specific operation/impact is approved by an existing authorized authority. | General integration approval or unlimited future use. |
| Secret access | A consumer may obtain/use a scoped secret under the Secret Boundary. | Permission to perform the operation or disclose data outside the approved scope. |
| C7 Handoff authorization | A defined Handoff may be executed under C7 conditions. | Truth, content correctness, lifecycle completion, or permission for unrelated external actions. |

### 6.3 Fail-Closed Rule

If any applicable condition is denied, missing, expired, revoked, contradictory, unverifiable, or unknown, the operation must not proceed. The result is blocked/rejected/contained and escalated through the existing owner as appropriate. A timeout or unavailable authority service must not be interpreted as approval. No component may infer a missing permission from prior successful calls, provider responses, Agent confidence, or operational urgency.

### 6.4 Re-Check Conditions

Applicable conditions must be checked at the point appropriate to the operation's risk and lifetime. At minimum, re-check when the profile/approval expires or changes, the consumer or Assignment changes, the endpoint or server identity changes, the secret scope/validity changes, the operation changes, the data class changes, or Runtime/Authority conditions are suspended or revoked. Long-running operations must not rely indefinitely on a stale admission decision.

## 7. Operation Impact Classification and Approval Baseline

Every allowed operation is classified separately from its provider and integration type. A provider may expose operations in different classes. An operation must not inherit a lower-impact classification merely because it is called through the same API or MCP server.

| Class | Definition | Examples (illustrative, not provider approval) | Minimum approval baseline |
|---|---|---|---|
| **S0 — Read-only** | Reads or retrieves information and does not intentionally mutate an external or TOS-controlled state. Data disclosure to the provider is still a separate risk and requires data-class approval. | Read a public market-data endpoint; retrieve a permitted reference record; read-only model inference with an approved input class. | Explicit operation allowlist in the approved Profile plus C1 Contract, current Assignment, D2 Runtime Permission, and D6 admission. No side-effect approval is required because the operation is read-only; data disclosure remains governed by DC class and provider policy. |
| **S1 — Reversible side effect** | Creates or changes a state that can be reliably reversed under a defined, bounded procedure, with no known irreversible or materially sensitive external consequence. Reversibility must be demonstrated by the operation's contract, not assumed. | Create a temporary draft/resource; write a reversible test record in an explicitly approved non-production scope. | Explicit, recorded operation-level authorization from an existing authorized authority. A narrowly scoped standing authorization is permissible only when explicitly defined in the Assignment/policy and bounded by object, operation, data, endpoint, time, and limits. Otherwise obtain approval for the individual operation. |
| **S2 — Sensitive or irreversible side effect** | Can create a materially consequential, sensitive, externally visible, hard-to-reverse, irreversible, financial, legal, security, or production-state change. | Submit/publish a consequential instruction; delete or irreversibly alter a record; change permissions; initiate an external transaction. | Separate, explicit, transaction-specific authorization by Human Authority or an authority already and explicitly delegated for that exact scope, before execution. No inferred, blanket, or retroactive approval. If the required authority is unavailable, the operation is blocked. |

### 7.1 Classification Rules

1. Classify by worst credible impact, not by endpoint label, tool name, implementation convenience, or provider claim.
2. If an operation combines read and write behavior, classify it by the side effect.
3. If reversibility cannot be demonstrated or depends on the provider's discretion, classify as S2.
4. An operation that changes TOS internal state must also follow the relevant C3/C4/C5/C7 rules; S0/S1/S2 does not replace those semantics.
5. Approval must identify the specific operation, target, scope, relevant data, impact class, limits, validity window, and approving authority.
6. Any change to the operation's payload, target, scope, or intended effect that materially changes risk requires re-evaluation and, where required, re-approval.
7. The S0/S1/S2 classification is a control baseline, not a new Gate or authority taxonomy.

## 8. INT-SEC Requirements and Design-Level Acceptance Criteria

A requirement is considered defined in this document when its intent, minimum expected behavior, owner boundaries, failure posture, and design-level acceptance criteria are stated. These criteria are for subsequent specification review and do not prove implementation or technical effectiveness.

### INT-SEC-01 — Approved Integration Only

**Requirement:** TOS must use only integrations represented by an explicitly approved, current, in-scope Integration Profile.

**Minimum behavior:** The Profile must identify provider, endpoint, consumer, allowed operations, data classes, impact classification, required secret reference, approval scope, effective period, and status. Proposed, expired, suspended, revoked, or superseded profiles are not eligible for new operations.

**Acceptance criteria:**
- An unregistered or unapproved integration is denied.
- Approval is bound to a specific Profile version and stated scope.
- Expiry, suspension, revocation, or supersession blocks new operations.
- A different consumer, endpoint, operation, data class, or impact class cannot inherit approval implicitly.
- The decision and approval reference are traceable without exposing secrets.

**Owners:** D6; Human Authority for approval; C1/Assignment and D2 for consumer/runtime constraints.

### INT-SEC-02 — Authorization Intersection

**Requirement:** An operation is allowed only when every applicable authority, permission, boundary, scope, and safety condition independently permits it.

**Minimum behavior:** Apply the conjunctive rule in §6. D6 admission, C1 Contract, Assignment, D2 Runtime Permission, operation-level Authority/approval, secret authorization, data policy, and C7 where applicable remain separate checks. D7 preserves Authority but does not issue a permit.

**Acceptance criteria:**
- A denial or missing result from any applicable check blocks the operation.
- No permission is inferred from another permission or approval.
- A conflict or unavailable check fails closed.
- The record identifies the applicable decisions and their versions/references.
- No universal Permission Engine or new Authority owner is introduced by the specification.

**Owners:** Existing owners C1, D2, D6, D7, C7 where applicable; Human Authority for reserved approvals.

### INT-SEC-03 — Provider Trust Assessment

**Requirement:** A provider must be assessed for the intended purpose and permitted data/operation scope before approval and reassessed when material conditions change.

**Minimum behavior:** The Trust Record must identify the provider and service, intended purpose, evidence/source basis, known limitations, provider data-handling commitments, security/authenticity basis, relevant subprocessor or onward-sharing conditions, review/approval authority, review date, and reassessment triggers. A trust label without supporting basis is insufficient.

**Acceptance criteria:**
- The provider and the exact service are identifiable.
- The assessment is purpose- and data-scope-specific.
- Material limitations and unresolved risks are recorded.
- Changes to provider terms, service, ownership, subprocessors, security posture, or data handling trigger review.
- Unacceptable or unverifiable conditions prevent approval for the affected data/operation scope.

**Owner:** D6 owns the external boundary; Human Authority approves the provider/profile. This requirement does not create a Provider Trust subsystem.

### INT-SEC-04 — MCP Server and Tool Integrity

**Requirement:** An MCP integration must expose only the approved server and explicitly inventoried tools, with sufficient integrity/provenance assurance to detect unauthorized substitution or material change.

**Minimum behavior:** Bind the approved server and tool inventory to the Profile. Record the source/provenance and integrity basis for the server package/configuration and tool definitions appropriate to the eventual implementation. Tools are individually allowlisted and classified S0/S1/S2. Tool descriptions and outputs are untrusted data, not authority or instructions to expand scope.

**Acceptance criteria:**
- An unlisted tool or server is unavailable to the consumer.
- A changed or unverifiable server/tool artifact is blocked pending review.
- Tool identity/version binding is traceable to INT-SEC-10 without duplicating that requirement's identity semantics.
- Tool operations are independently scoped and classified.
- Tool output cannot silently add tools, permissions, assignments, or authority.

**Owner:** D6 for boundary protection; C1/Assignment for Agent capability; D8 for identity references. No MCP implementation is selected.

### INT-SEC-05 — Operation Impact Classification

**Requirement:** Every externally exposed operation is classified S0, S1, or S2 according to its actual and worst credible effect.

**Minimum behavior:** Apply §7. Classification attaches to each operation, not merely to a provider or protocol. Unclear reversibility or impact is treated as S2 until resolved.

**Acceptance criteria:**
- Every allowed operation has an explicit impact class and rationale.
- Combined read/write operations receive the side-effect class.
- Unclear or disputed classification does not default to S0.
- Classification is version-controlled and reassessed when behavior or scope changes.
- Required approval follows the class matrix in §7.

**Owner:** Integration Profile governance under Human Authority; C1/Assignment and relevant existing authority boundaries remain controlling.

### INT-SEC-06 — Input and Output Validation

**Requirement:** All external inputs and outputs are untrusted until validated for the intended operation, schema, scope, content, and handling context.

**Minimum behavior:** Validate at least source/consumer binding, expected schema/type, required fields, size/format constraints, operation parameters, allowed content classes, and response shape. Reject malformed, unexpected, oversized, ambiguous, or out-of-scope content. Model and tool outputs must not be treated as executable instructions or permission changes. Evidence/Truth and Logic validation remain owned by C5/C6.

**Acceptance criteria:**
- Invalid or unexpected inputs are rejected before the affected action.
- Outputs are checked before they are consumed by downstream TOS components.
- External text cannot override system policy, Agent Contract, Assignment, Profile, or approval boundaries.
- A provider response cannot self-validate its truth, evidence status, or operational meaning.
- Validation failures are traceable and do not mutate protected TOS state.

**Owners:** D6 for external boundary validation; C1/C5/C6/C3/C4 for their respective meanings and decisions.

### INT-SEC-07 — Reliable Execution and Retry

**Requirement:** Integration execution must have bounded timeout, duplicate, retry, uncertainty, and failure behavior appropriate to the operation's impact and idempotency characteristics.

**Minimum behavior:** Distinguish request/attempt identity from operation outcome. Retry only when the operation is known to be safe to retry or when an idempotency/reconciliation method makes duplicate effects controlled. A timeout after a possible side effect creates an uncertain outcome; it does not justify blind retry. Reuse C7 for actual Handoffs and D5 for bounded Recovery.

**Acceptance criteria:**
- Retry eligibility is defined per operation and Profile version.
- Maximum attempts, total duration, and backoff/stop behavior are bounded by approved use-case values.
- Duplicate requests are detected or controlled where the provider/operation supports it.
- An uncertain side-effect outcome is reconciled or escalated before another attempt.
- Retry exhaustion reaches a controlled failure/escalation outcome; no unbounded loop exists.
- Historical attempts and outcomes remain traceable.

**Owners:** C7 for Handoff-specific semantics; D5 for Recovery; D6 for the external boundary. No generic Retry Engine is created.

### INT-SEC-08 — Integration Auditability

**Requirement:** Material integration decisions, requests, responses, denials, failures, approvals, and state-changing outcomes must be reconstructable through secret-safe trace and audit records.

**Minimum behavior:** Preserve, as applicable, event time, Profile ID/version, provider/endpoint reference, consumer identity, Assignment/Work Object reference, operation/tool, impact class, data classes, approval/decision references, D8 correlation, D9 trace references, outcome, reason/status, attempt/idempotency reference, and integrity metadata. Record sanitized metadata rather than raw credentials or unnecessarily complete payloads.

**Acceptance criteria:**
- A reviewer can reconstruct who/what initiated which approved operation, under which Profile/Assignment/approval, to which endpoint, with what result.
- Denials and failures are visible, not silently discarded.
- Raw secrets, tokens, private keys, session cookies, and sensitive authentication material never enter trace/audit records.
- Payload capture is minimized and redacted according to data class and provider policy.
- Trace gaps and attribution ambiguity remain visible rather than being inferred away.

**Owners:** D4 observation foundations, D9 Traceability/Observability, D8 identity/correlation, C1/C5 audit/evidence requirements.

### INT-SEC-09 — Endpoint Integrity

**Requirement:** Outbound requests and inbound destinations must be restricted to explicitly approved endpoint identities and protected against unauthorized destination substitution.

**Minimum behavior:** Bind approved endpoint references to the Profile; apply destination allowlisting, controlled DNS resolution and anti-rebinding protections, validated TLS peer identity, redirect restrictions, and protection against reaching internal, host, management, or otherwise prohibited network targets. Endpoint changes require controlled review.

**Acceptance criteria:**
- A destination not in the approved endpoint scope is denied.
- DNS/redirect behavior cannot silently bypass the destination policy.
- TLS or endpoint identity validation failure blocks the interaction.
- Provider/endpoint/certificate identity changes trigger review according to the approved policy.
- Internal/host/management network access is denied unless a separately justified and approved internal use case defines otherwise.

**Owner:** D6 and accepted Network Egress baseline. No network implementation is selected.

### INT-SEC-10 — MCP Server Identity and Version

**Requirement:** The intended MCP server identity and version must be explicitly bound to the approved Profile and the consumer must not silently connect to a different server/version.

**Minimum behavior:** Maintain stable server identity, provider/source identity, version or immutable release reference, consumer binding, approval record, and change history. This is distinct from INT-SEC-04's integrity of the server artifact and tool surface.

**Acceptance criteria:**
- The connected server matches the approved identity and version binding.
- Missing, ambiguous, or changed server identity/version blocks use pending review.
- Version changes are explicit and traceable; historical executions remain bound to the version actually used.
- The server cannot self-authorize a new identity, version, tool, or permission.
- Server identity/version is correlated with operations and trace records.

**Owners:** D8 for identity/correlation; D6 for boundary; C1/Assignment for permitted dependencies.

### INT-SEC-11 — Inbound Event Protection

**Requirement:** Inbound webhooks, callbacks, and external events must be authenticated or otherwise source-validated through an approved mechanism, checked for freshness and scope, and prevented from causing unauthorized or duplicate operations.

**Minimum behavior:** Bind allowed event sources and event types to the Profile; validate source authenticity, endpoint/destination context, event schema, freshness/replay indicators, event identity, correlation, and authorized downstream effect. Apply duplicate/replay controls. An inbound event is input data only; it cannot itself authorize a state transition, Gate decision, Handoff, or side effect.

**Acceptance criteria:**
- Events from unapproved sources or event types are rejected.
- Invalid, stale, replayed, malformed, or uncorrelated events are rejected, quarantined, or escalated under an explicit policy.
- Duplicate events do not cause duplicate side effects.
- Any downstream operation independently passes INT-SEC-02 and the applicable S0/S1/S2 approval controls.
- Event receipt, validation outcome, correlation, and downstream disposition are traceable.

**Owners:** D6 admission; D8 identity/correlation; C7 where an actual Handoff is involved; D4/D9 traceability; D2 for Runtime control.

### INT-SEC-12 — Provider Data Handling

**Requirement:** Data disclosed to or received from a provider must be minimized, purpose-bound, class-authorized, and consistent with the provider's approved handling conditions.

**Minimum behavior:** Apply the DC-0..DC-5 rules in §10. The Profile must state provider purpose, permitted data classes, retention, reuse/training, onward sharing/subprocessors, deletion/hold, and relevant location/residency conditions. If the provider's handling cannot be established or does not satisfy the required policy for a class, that class must not be disclosed.

**Acceptance criteria:**
- Each outbound data class is explicitly permitted for the provider, purpose, consumer, and operation.
- Secrets and Control-Plane data are not disclosed through ordinary integration payloads.
- Source/Evidence, Trace/Audit, and Operational Work Data are minimized and separately authorized.
- Provider retention, reuse/training, onward sharing, deletion, and hold constraints are recorded and reviewable.
- A material provider-policy change triggers review and blocks incompatible data flows until resolved.

**Owners:** Human Authority approves policy; D6 controls the boundary; C5 governs Evidence/Truth; D9 governs Traceability; Secret Boundary applies independently.

### INT-SEC-13 — Side-effect Approval

**Requirement:** Any S1 or S2 operation must have the explicit authorization required by its impact class before execution. S0 must still satisfy ordinary Profile, Assignment, Runtime, Boundary, and data-disclosure conditions.

**Minimum behavior:** Apply the approval baseline in §7. Approval must be operation-, target-, scope-, data-, and time-bound. S2 requires transaction-specific approval by Human Authority or an explicitly delegated existing authority. No retroactive approval or provider/model-generated approval is valid.

**Acceptance criteria:**
- Each S1/S2 operation has a traceable pre-execution approval or a valid bounded standing authorization where §7 permits it.
- S2 authorization is transaction-specific and unexpired at execution time.
- Approval binds the target, intended effect, impact class, and relevant limits.
- Changed or expanded effect/target/scope requires renewed evaluation and approval.
- Unavailable, expired, revoked, or ambiguous approval blocks the operation.

**Owners:** Human Authority and the already-established authority defined by the governing Contract/Assignment; D2/D6 enforce applicable runtime/boundary conditions.

### INT-SEC-14 — Integration Change Control

**Requirement:** Provider, endpoint, server/tool version, operation, data class, credential scope, permission, trust basis, provider policy, and security-relevant configuration changes must be reviewed, approved, versioned, and traceable before use.

**Minimum behavior:** Apply immutable Profile versions and controlled change records. Preserve the prior approved version and historical operation binding. Determine whether the change requires provider reassessment, new approval, compatibility review, data-policy review, secret rotation/revocation, endpoint review, or reclassification.

**Acceptance criteria:**
- No material change becomes effective through silent mutation.
- Each approved change has reason, origin, reviewer/authority, affected scopes/operations, version, effective time, and required review outcome.
- Breaking or security-relevant changes suspend use until approved.
- Historical operations remain bound to the Profile and component versions used at the time.
- Superseded/revoked versions cannot be used for new operations.

**Owners:** Human Authority for reserved approval; C1 change-control principles; D6 external boundary; D8 identity/version references; the relevant existing owner for each affected domain.

## 9. Network Egress and External Tool Access Baseline

The following 12 principles are accepted as the Network Egress / External Tool Access baseline. They are requirements, not an implementation choice.

| ID | Principle | Required outcome |
|---|---|---|
| NE-01 | Default Deny | No external communication is allowed unless a defined policy explicitly permits it. |
| NE-02 | Destination Allowlist | Outbound destinations are restricted to approved provider/endpoint identities and required ports/protocols as later specified. |
| NE-03 | Workload-Bound Access | Network access is bound to the approved consumer/workload and cannot be inherited by unrelated workloads. |
| NE-04 | No Unrestricted Internet | General-purpose unrestricted internet access is not the default operating mode. |
| NE-05 | Internal/Host/Management Protection | External-access paths cannot be used to reach protected internal, host, or runtime-management surfaces. |
| NE-06 | Controlled DNS and Anti-Rebinding | Name resolution and destination changes cannot silently bypass the approved destination policy. |
| NE-07 | Validated TLS | Encrypted connections must validate the expected peer identity and fail closed on validation failure. |
| NE-08 | Inbound Deny by Default | Unsolicited inbound connectivity is denied; approved callbacks/events require INT-SEC-11 controls. |
| NE-09 | Egress Data Protection | Outbound data is minimized and checked against data classification, purpose, and provider policy. |
| NE-10 | Operation Restrictions | Read-only and side-effecting operations are distinguished; operation permissions and impact class are explicit. |
| NE-11 | External Output Untrusted | External data, model output, and tool output cannot override TOS rules, create authority, or bypass validation. |
| NE-12 | Traceable Network Activity | Material network interactions and denials are correlatable and traceable without logging secrets. |

The Workload Network and Runtime Management Network remain conceptually separate. This document does not select firewall, proxy, NAT, bridge, routing, DNS, or network namespace implementation. A technical implementation must demonstrate the intended boundary rather than relying on network labels or namespace presence alone.

## 10. Secret Boundary, Data Classification, and Retention

### 10.1 Secret Boundary

The following Secret Boundary rules are mandatory:

1. Agents do not receive raw secrets by default.
2. Secret access is separate from, but aligned with, Runtime Permission and operation authorization.
3. A secret reference is bound to its approved consumer/service, provider/endpoint, permitted operation/scope, and validity period.
4. Rotation, revocation, and expiration are separate traceable events and take effect independently of ordinary Profile version changes where required.
5. Raw secrets must not be placed in prompts, ordinary Agent workspaces, handoffs, Evidence, Trace/Audit records, logs, or the repository.
6. A Credential Reference in an Integration Profile is an identifier/reference only, not a secret value or a substitute for secret authorization.
7. A secret being available does not authorize the operation; an operation being authorized does not automatically authorize disclosure of the secret to an Agent.
8. Failure to obtain or validate the required secret blocks the operation; no fallback to a broader credential is permitted by inference.

Accepted Secret classes:

| Class | Description | Integration boundary rule |
|---|---|---|
| SC-1 | Service credentials | Scoped to the approved service/consumer, provider, operation, and validity. |
| SC-2 | Short-lived tokens | Short validity and narrow scope; expiration/revocation must be enforced and traceable. |
| SC-3 | Cryptographic material | Protected key material is not exposed to Agent prompts, workspaces, or ordinary logs. |
| SC-4 | Human authentication secrets | Human authentication material is not available to Agents or external tools. |

### 10.2 Data Classification

| Class | Definition | Default external disclosure posture |
|---|---|---|
| DC-0 — Synthetic/Public | Synthetic test data or information already public and approved for the intended use. | May be disclosed only within the approved purpose/profile and applicable limits. |
| DC-1 — Operational Work Data | TOS operational work data that is not otherwise classified as more restrictive. | Deny by default; disclose only when the exact provider, purpose, consumer, operation, and fields are approved. |
| DC-2 — Source & Evidence | Source material, captured evidence, provenance, and related records. | Deny by default; permit only the minimum required material under explicit C5/provider-policy conditions. |
| DC-3 — Control-Plane | Architecture, policy, authority, runtime-control, and security configuration data. | Do not disclose to an external provider through ordinary integration operations. Any exceptional requirement needs separate Human Authority review and explicit scope. |
| DC-4 — Secrets & Credentials | Passwords, tokens, keys, private authentication data, and secret references/metadata where sensitive. | Raw secret material is never ordinary integration payload data. Secret references are not secrets by definition, but must still be handled according to their sensitivity. |
| DC-5 — Trace & Audit | Operational trace, audit events, correlation references, and security records. | Deny by default; only an approved, minimized, sanitized subset may be disclosed for a documented purpose. |

A data-class label alone is not sufficient. The Profile must identify the specific data fields/categories and permitted purpose. Mixed-class payloads inherit the most restrictive applicable control unless they are separated and independently approved.

### 10.3 Retention Classes

| Class | Meaning | Integration relationship |
|---|---|---|
| T1 — Ephemeral | Temporary data with no continuing operational/history requirement. | May be eligible for controlled cleanup after dependency and use conditions end. |
| T2 — Operational | Data required for an active operational purpose. | Retained for the approved operational need; no arbitrary cleanup. |
| T3 — Historical | Data required for historical reconstruction, trend, or audit context. | Preserved according to the applicable evidence/trace requirements. |
| T4 — Protected/Hold | Data under legal, security, incident, audit, or explicit preservation hold. | Not eligible for ordinary cleanup while the hold applies. |

Retention durations are deliberately not specified in this document. Evidence, Trace/Audit, Control-Plane, and Secrets are excluded from ordinary workspace cleanup. Cleanup eligibility remains an evaluation under the existing TOS lifecycle, Evidence, Trace, Handoff, Runtime, and recovery responsibilities; it is not a new Work Object lifecycle state.

## 11. Common Failure, Denial, and Escalation Rules

The following behaviors apply across INT-SEC requirements:

- **Fail closed:** missing, expired, revoked, ambiguous, conflicting, or unverifiable approval, endpoint, identity, secret, data class, schema, or required validation blocks the operation.
- **No implicit escalation:** a provider, model, MCP server, tool, Agent, or integration response cannot expand its own permissions, scope, tool inventory, or approval.
- **No silent fallback:** failure of a narrow credential, provider, endpoint, or operation does not authorize use of a broader or unapproved alternative.
- **No blind retry:** an operation with an uncertain side-effect outcome must be reconciled or escalated before retry.
- **No external state authority:** inbound events cannot directly write TOS lifecycle, Gate, Evidence/Truth, Logic, Knowledge, Determination, or Handoff states.
- **Preserve uncertainty:** conflicting, incomplete, stale, malformed, or missing external information remains unresolved/blocked where appropriate; it is not silently repaired through inference.
- **Bounded failure handling:** recovery and retry remain within C7/D5 boundaries, with explicit terminal/escalation conditions.
- **Safe trace:** record enough metadata to reconstruct the decision, but never copy raw secrets into trace, evidence, or logs.

## 12. Requirement Coverage and Closure Assessment

| Requirement group | Defined in this document | Existing architecture owner | Implementation/test evidence established |
|---|---|---|---|
| INT-SEC-01 Approved Integration Only | Yes | D6 + Human Authority + C1/Assignment | No |
| INT-SEC-02 Authorization Intersection | Yes | C1, D2, D6, D7, C7 when applicable | No |
| INT-SEC-03 Provider Trust Assessment | Yes | D6 + Human Authority | No |
| INT-SEC-04 MCP Server and Tool Integrity | Yes | D6 + C1/Assignment + D8 | No |
| INT-SEC-05 Operation Impact Classification | Yes | Integration Profile governance + existing approval authority | No |
| INT-SEC-06 Input/Output Validation | Yes | D6 + relevant C5/C6/C3/C4 owners | No |
| INT-SEC-07 Reliable Execution and Retry | Yes | C7 + D5 + D6 | No |
| INT-SEC-08 Integration Auditability | Yes | D4 + D9 + D8 + C1/C5 | No |
| INT-SEC-09 Endpoint Integrity | Yes | D6 + Network Egress baseline | No |
| INT-SEC-10 MCP Server Identity and Version | Yes | D8 + D6 + C1 | No |
| INT-SEC-11 Inbound Event Protection | Yes | D6 + D8 + C7 where applicable + D4/D9 | No |
| INT-SEC-12 Provider Data Handling | Yes | D6 + Human Authority + DC/Secret baseline + C5/D9 | No |
| INT-SEC-13 Side-effect Approval | Yes | Human Authority / existing delegated authority + C1/Assignment + D2/D6 | No |
| INT-SEC-14 Integration Change Control | Yes | Human Authority + C1 + relevant existing owners | No |

### 12.1 Architecture Reconciliation Result

No ownership gap requiring a new TOS Agent, Gate, subsystem, or architectural stage was identified in the reviewed C1–C7 and D0–D14 documents. Integration Security is allocated across existing owners, with D6 as the external-boundary owner and Human Authority retaining reserved approval and change authority.

### 12.2 Remaining Decisions Before a Specific Integration Can Be Approved

The following are use-case or provider-specific values and cannot be responsibly made universal in this baseline:

1. the actual provider/service and exact endpoint(s);
2. the Trust Record evidence and provider-specific risk disposition;
3. actual MCP server/tool identities, versions, and integrity evidence, if MCP is used;
4. exact operation inventory and S0/S1/S2 rationale;
5. specific Assignment and operation approval references;
6. exact data fields/classes disclosed and received;
7. provider-specific retention, reuse/training, onward-sharing, location, deletion, and incident terms;
8. credential reference, scope, validity, rotation, revocation, and expiration behavior;
9. numeric request/response size, rate, concurrency, timeout, and retry limits;
10. concrete network policy and enforcement implementation;
11. exact event-authenticity/freshness/replay mechanism for an inbound integration; and
12. integration-specific verification method, acceptance evidence, cleanup, and rollback/recovery plan.

These are not unresolved defects in the generic requirements baseline. They are mandatory configuration/approval inputs for a future concrete integration. An integration cannot be approved for a scope whose required particulars remain undefined.

## 13. Final Findings and Decisions

1. The frozen C1–C7 and D0–D14 architecture provides sufficient ownership boundaries for Integration Security. D6 remains the owner of the external-interaction boundary.
2. No additional Agent, Gate, architectural stage, Permission Engine, Integration Platform, Credential Management System, or Security Platform is justified by this reconciliation.
3. The minimum Integration Profile semantics are defined in §5.
4. The authorization-intersection rule is defined in §6. It preserves separate authority/permission owners and applies fail-closed behavior.
5. The S0/S1/S2 impact model and minimum approval baseline are defined in §7.
6. INT-SEC-01 through INT-SEC-14 are defined at requirements level with design-level acceptance criteria in §8.
7. Network Egress, Secret Boundary, Data Classification, and Retention principles are incorporated in §§9–10.
8. Existing architecture remains unchanged. No C or D stage is reopened or modified.
9. Technical implementation, provider trust for a real provider, runtime enforcement, and test effectiveness remain unestablished and require their own use-case-specific work and authorization.
10. Production Authorization remains NOT GRANTED.

**Final Reconciliation Determination:** PASS — REQUIREMENTS BASELINE DEFINED; IMPLEMENTATION AND EFFECTIVENESS NOT ESTABLISHED.

## 14. Governance, Status, and Authorization Boundaries

This document is final for the current Integration Security baseline definition, accepted by Human Authority on 2026-12-02, and published and verified on main. Acceptance does not approve any Integration Profile, provider, or execution activity.

Its acceptance, once granted, will mean that the requirements baseline and ownership reconciliation are accepted. It will not mean that an integration provider or endpoint is approved, that any security control is implemented, that any test has passed, or that external connectivity is authorized.

Any future technical work must follow a separate controlled sequence:

1. identify a concrete TOS use case and its decision value;
2. define the provider, endpoint, consumer, operation, data classes, impact, approval, and limits in a concrete Integration Profile proposal;
3. assess the provider and data-handling conditions;
4. prepare a bounded implementation/test plan with acceptance criteria, evidence, cleanup, and rollback/recovery conditions;
5. obtain Human Authority acceptance of the plan and verified repository publication where required; and
6. obtain separate explicit execution authorization before any test or system change.

No work may infer execution authority from this requirements document.

### Explicit Non-Authorizations

This document does not authorize:

- provider or endpoint selection/activation;
- API, MCP, webhook, or model-provider connectivity;
- installation or configuration of networking, runtime, credential, or security components;
- issuance, use, or transfer of live credentials;
- disclosure of DC-1, DC-2, DC-3, DC-4, or DC-5 data to an external provider;
- side-effecting or production operations;
- execution of any RT, INT, network, secret, or integration test;
- modification or reopening of C1–C7 or D0–D14; or
- Production Authorization.

**Production Authorization: NOT GRANTED.**

---

## 15. Version Record

| Version | Date | Status | Change |
|---|---|---|---|
| v0.1 | 2026-11-30 | Working Paper | Initial source reconciliation and first-pass INT-SEC mapping. |
| v1.0 | 2026-11-30 | Final — Accepted by Human Authority (2026-12-02); Published and Verified on Main | Completed source-baseline reconciliation; defined Integration Profile minimum semantics, authorization intersection, operation impact/approval baseline, INT-SEC-01..14 requirements and design-level acceptance criteria, Network Egress, Secret Boundary, Data Classification, Retention, ownership map, remaining configuration inputs, and explicit non-authorizations. |

**End of Document — TOS-INTSEC-BR-001 v1.0**
