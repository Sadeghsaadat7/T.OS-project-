# TOS — UC-01 A1 Limited Read-only Collection Authorization Scope

**Document ID:** TOS-INTSEC-UC01-A1-CAS-001\
**Version:** 1.1\
**Document Status:** FINAL — PUBLISHED — ACCEPTED BY HUMAN AUTHORITY (2026-12-02)\
**Workstream:** Integration Security — UC-01 / A1\
**Parent Plan:** TOS-INTSEC-UC01-A1-RCP-001, Version 1.0\
**Parent Plan Git Blob SHA:** `32d1f4f1e028285099631696b026231f692a3712`\
**Historical Baseline:** CAS-001 v1.0, Git Blob SHA `d66e246621d6695f5446aa138c820a019f5bff16`\
**Execution Authorization:** ONE-TIME AUTHORIZATION GRANTED — 2026-12-01; REPORTED AS EXECUTED; EXHAUSTED\
**Additional Collection Authorization:** NOT GRANTED\
**Synthetic Test Execution Authorization:** NOT GRANTED\
**Actual A1 Execution Authorization:** NOT GRANTED\
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This document records the limited read-only collection authorization boundary and its subsequent decision history for the UC-01 / A1 workstream.

Version 1.1 supplements CAS-001 v1.0 by recording recovered direct Human Authority approval for the one-time execution of the four exact command blocks in RCP-001 v1.0, §7.1–§7.4.

It also distinguishes:

1. Human Authority acceptance of CAS-001 as a document;
2. explicit one-time authorization to execute the exact collection commands;
3. operator-reported execution of those commands;
4. independent verification of execution, which was not performed;
5. acceptance of the resulting RCR-001 record; and
6. authorization for any subsequent activity.

These are separate evidence and authority states.

Version 1.1 does not modify the historical contents of v1.0, create retrospective authorization, or authorize another collection.

## 2. Historical Baseline and Version Integrity

CAS-001 v1.0 remains the immutable historical baseline.

| Field | Value |
|---|---|
| Historical document | CAS-001 v1.0 |
| Historical Git Blob SHA | `d66e246621d6695f5446aa138c820a019f5bff16` |
| Parent RCP-001 version | 1.0 |
| Parent RCP-001 Git Blob SHA | `32d1f4f1e028285099631696b026231f692a3712` |
| Original CAS-001 decision record | §10.3 |
| Original decision state | NOT GRANTED / NOT RECORDED / NOT PERFORMED |

The v1.0 decision record is preserved as the historical state recorded in that version. Its contents are not rewritten or retroactively interpreted as having contained the later authorization.

Version 1.1 records additional evidence that became available through recovery of the prior Human Authority conversation.

## 3. Authorization Object and Exact Parent Baseline

The one-time authorization object was limited to the exact command allowlist in RCP-001 v1.0, §7.1–§7.4.

The parent baseline was:

- Document ID: `TOS-INTSEC-UC01-A1-RCP-001`
- Version: `1.0`
- Git Blob SHA: `32d1f4f1e028285099631696b026231f692a3712`

The four permitted command blocks were:

1. RCP-001 §7.1 — PowerShell session metadata.
2. RCP-001 §7.2 — Presence and file-version metadata for six named application commands.
3. RCP-001 §7.3 — Selected operating-system metadata.
4. RCP-001 §7.4 — Selected device and processor-capacity metadata.

The authorization did not permit modified, substituted, shortened, extended, or additional commands.

The exact command text remains governed by the referenced RCP-001 v1.0 baseline.

## 4. Target Boundary

### 4.1 Authorized target

Exactly one device:

The intended primary Windows ARM64 TOS host, historically identified as the Surface Pro X / Windows 11 Pro environment.

### 4.2 Excluded targets

- Secondary MacBook.
- Other computers or devices.
- Virtual machines, cloud hosts, containers, remote sessions, or substitute environments.
- Any second device.

### 4.3 Identity minimization

The non-identifying assessment label was `E1-ENV-01`.

No hostname, serial number, hardware UUID, username, account name, domain, email address, or full executable path was required in the shared results.

## 5. Permitted Execution Boundary

The one-time authorization covered only:

- The four unchanged command blocks in RCP-001 v1.0, §7.1–§7.4.
- One collection pass.
- One ordinary, non-elevated PowerShell session.
- The intended primary Windows ARM64 TOS host.
- Execution in the order specified in the parent plan.

The authorization did not permit:

- Additional commands.
- Retries or a second collection pass.
- Troubleshooting or substitutions.
- Script creation or automated collection.
- Administrator privileges or execution-policy bypass.
- Network access or external requests.
- Launching discovered applications to obtain version information.
- Installation, configuration, repair, or system changes.

The authorization expired when the one-time collection pass was completed or the session was closed, whichever occurred first.

## 6. Permitted Data Elements

Only the following selected values were within the collection scope:

| Group | Permitted values |
|---|---|
| Collection context | Assessment label, date/time/timezone, operator attestations |
| PowerShell | `PSVersion`, `PSEdition`, `Platform` |
| Named commands | Discoverability and file-version metadata for `python`, `py`, `podman`, `wsl`, `docker`, `pwsh` |
| Operating system | Caption, Version, BuildNumber, OSArchitecture |
| Device | Manufacturer, Model, SystemType, TotalPhysicalMemory |
| Processor | Architecture, NumberOfCores, NumberOfLogicalProcessors |
| Exceptions | Concise error, redaction, or stop notes |

No raw output, full executable path, personal identifier, credential, or secret value was authorized for transmission.

## 7. Prohibited Actions and Data

This authorization did not permit:

- Any command outside the exact four-block allowlist.
- Full software, package, process, service, driver, filesystem, or environment-variable inventories.
- Registry, Knowledge Base, source-media, YouTube, lesson, transcript, or actual A1 input inspection.
- ACL, permission, identity-switching, access-denial, or privilege tests.
- Firewall, route, DNS, socket, port, traffic, connectivity, or egress inspection.
- Runtime, container, WSL2, Hyper-V, Sandbox, Windows-feature, or network configuration changes.
- Installation, update, repair, activation, enablement, or deployment.
- Fixture creation, synthetic tests, A1 preflight, or actual A1 execution.
- Secret, credential, token, key, certificate, or authentication-material access.
- Model/provider selection or external integration.
- Any Production activity.

## 8. Operator Pre-Execution Conditions

The one-time authorization required the operator to confirm:

1. The intended primary Windows ARM64 TOS host.
2. An ordinary, non-elevated PowerShell session.
3. The exact RCP-001 v1.0 command baseline.
4. One collection pass only.
5. Local output review and sanitized sharing.
6. No transmission of unexpected sensitive or out-of-scope material.

RCR-001 records the operator's subsequent confirmation of the target, session context, and execution count.

These confirmations remain operator attestations and are not represented as independent assistant observations.

## 9. Output Handling and Handoff

The collection output was reviewed locally and supplied as sanitized text transcription.

The resulting RCR-001 v1.0 records:

- `python`, `py`, `podman`, and `wsl` as discoverable by name;
- `docker` and `pwsh` as not discoverable by name in the observed command-resolution path;
- selected Windows, device, and processor metadata;
- missing PowerShell session values as `UNKNOWN`;
- the overall collection result as `PARTIAL`.

The result record does not contain an independently witnessed execution log or raw console evidence.

No additional collection or retry is authorized.

## 10. Human Authority Decisions and Authorization History

### 10.1 Proposed authorization statement in v1.0

CAS-001 v1.0 §10.1 defined the following proposed statement:

> I authorize one-time execution of only the four exact command blocks in §7.1–§7.4 of `TOS-INTSEC-UC01-A1-RCP-001` version 1.0 (Git Blob SHA `32d1f4f1e028285099631696b026231f692a3712`), on the intended primary Windows ARM64 TOS host, in one ordinary non-elevated PowerShell session, subject to all limits and stop conditions in `TOS-INTSEC-UC01-A1-CAS-001` version 1.0. No other command or action is authorized.

This text defines the bounded authorization object. It must not be treated as a verbatim transcript of the recovered conversation unless the original message is independently reproduced.

### 10.2 Recovered Human Authority approval

The prior project conversation records the following direct user response:

**“مجوز صادر شد ادامه بده”**

The response immediately followed the proposed one-time authorization statement.

Recovered conversation event:

| Field | Recorded value |
|---|---|
| Authority | Human Authority / System Owner |
| Approval date | 2026-12-01 |
| Conversation event timestamp | `2026-12-01T07:14:24Z` |
| Iran local time | `2026-12-01 10:44:24` (UTC+03:30) |
| Approval type | Direct approval of the immediately preceding one-time execution authorization proposal |
| Authorized parent | RCP-001 v1.0 |
| Authorized scope | CAS-001 v1.0, §10.1–§10.2 |
| Target | Intended primary Windows ARM64 TOS host |
| Session | One ordinary non-elevated PowerShell session |
| Permitted execution | Four exact RCP-001 §7.1–§7.4 command blocks, once |
| Additional commands | NOT AUTHORIZED |

**Evidence classification:** DIRECT HUMAN AUTHORITY APPROVAL — CONVERSATION RECORD.

The approval is not inferred from document acceptance or from the later RCR-001 result.

The exact preceding conversation text is not reproduced in this document as a verbatim transcript. The scope is established by the approval sequence, the recorded user response, the contemporaneous CAS-001 §10.1 authorization object, and the recovered conversation context.

### 10.3 Separate CAS-001 document acceptance

CAS-001 v1.0 was separately accepted by the Human Authority before the execution authorization event.

| Field | Recorded value |
|---|---|
| Acceptance date | 2026-12-01 |
| Conversation event timestamp | `2026-12-01T07:06:29Z` |
| Iran local time | `2026-12-01 10:36:29` (UTC+03:30) |
| Accepted document | CAS-001 v1.0 |
| Acceptance effect | Document acceptance only |
| Execution authorization effect | NONE by itself |

The subsequent one-time execution authorization is a separate Human Authority decision and must not be merged with this document-acceptance event.

### 10.4 Updated decision record

| Decision field | v1.0 historical state | v1.1 recorded state |
|---|---|---|
| CAS-001 document acceptance | PENDING in v1.0 repository metadata | ACCEPTED — 2026-12-01; conversation evidence |
| Explicit one-time collection authorization | NOT GRANTED | GRANTED — 2026-12-01 07:14:24Z |
| Authorization target | Pending | Intended primary Windows ARM64 TOS host |
| Authorization scope | Proposed | Four exact RCP-001 v1.0 §7.1–§7.4 blocks, once |
| Authorization session | Proposed | One ordinary non-elevated PowerShell session |
| Target attestation | Pending | Operator-confirmed in RCR-001 |
| Collection execution | NOT PERFORMED in v1.0 decision snapshot | REPORTED EXECUTED ONCE in RCR-001 |
| Independent execution verification | Not available | NOT PERFORMED |
| Authorization status | Historical | EXHAUSTED — ONE-TIME SCOPE |
| Collection result acceptance | Not decided in v1.0 | RCR-001 ACCEPTED — 2026-12-01 |
| Additional collection authorization | Not granted | NOT GRANTED |

### 10.5 Execution and evidence limitations

The recovered Human Authority approval establishes the one-time authorization decision.

It does not independently establish that the commands were executed.

RCR-001 v1.0 separately records that the operator confirmed all four blocks were run once, in the intended session and on the intended host.

The assistant did not independently witness the execution or inspect the host.

Accordingly:

- Authorization: DIRECT HUMAN AUTHORITY APPROVAL — CONVERSATION EVIDENCED.
- Execution: OPERATOR-REPORTED / OPERATOR-ATTESTED.
- Raw execution evidence: NOT INDEPENDENTLY VERIFIED.
- Collection outcome: PARTIAL.
- One-time authorization: EXHAUSTED.
- Further collection: NOT AUTHORIZED.

## 11. Stop Conditions

The original stop conditions remain unchanged:

- Target mismatch.
- Elevated session or privilege requirement.
- Parent version/SHA mismatch.
- Command text mismatch.
- Network activity or access request.
- Application launch required to obtain a value.
- Unexpected sensitive or unrelated data.
- Failure requiring retry, substitution, installation, repair, or configuration change.
- Uncertainty about whether an action is permitted.

No workaround or scope expansion is authorized.

## 12. Interpretation and Downstream Decision Boundary

The collection result supports only a limited documentary assessment of command discoverability and selected platform metadata.

It does not establish:

- An existing A1-specific E1 executor.
- Satisfaction of E1-CAP-01 through E1-CAP-16.
- A bounded synthetic fixture workspace.
- Input immutability or output confinement.
- Effective access-control boundaries.
- Secrets exclusion.
- Offline enforcement.
- Synthetic E1 test suitability.
- Actual A1 readiness.
- G1 passage.
- Production Authorization.

Any future collection or test requires a separate Human Authority decision.

## 13. Authorization Separation Matrix

| Activity | Current status |
|---|---|
| Prepare and publish CAS-001 v1.1 | PUBLISHED — 2026-12-02; ACCEPTED BY HUMAN AUTHORITY — 2026-12-02 |
| CAS-001 v1.0 document acceptance | ACCEPTED — 2026-12-01 |
| One-time RCP-001 §7.1–§7.4 collection | AUTHORIZED ONCE — 2026-12-01 |
| Reported one-time execution | RECORDED IN RCR-001 — OPERATOR-ATTESTED |
| Independent execution verification | NOT PERFORMED |
| Additional collection or retry | NOT AUTHORIZED |
| Raw output recovery | NOT AUTHORIZED |
| Synthetic fixture creation or SYN-A1 tests | NOT AUTHORIZED |
| E1 candidate selection or assignment | NOT AUTHORIZED |
| A1 preflight or actual A1 execution | NOT AUTHORIZED |
| A2–A5 execution | NOT AUTHORIZED |
| G1–G4 decisions | NOT AUTHORIZED |
| System/runtime/network changes | NOT AUTHORIZED |
| Production Authorization | NOT GRANTED |

## 14. References

| Reference | Document ID | Version / baseline |
|---|---|---|
| Read-only Candidate and Environment Assessment Procedure | TOS-INTSEC-UC01-A1-ROA-001 | 1.0 |
| Read-only Collection Justification and Authorization Plan | TOS-INTSEC-UC01-A1-RCP-001 | 1.0; blob `32d1f4f1e028285099631696b026231f692a3712` |
| Read-only Collection Result Record | TOS-INTSEC-UC01-A1-RCR-001 | 1.0; blob `4311247f6485361bc71453a8618fc6eecc2f569e` |
| Authorization Chain Reconciliation | TOS-INTSEC-UC01-A1-ACR-001 | 1.0; blob `6a30891a18d889821b9b5b65a4ab2e3d5da90ba7` |
| Documentary E1 Candidate and Environment Reassessment | TOS-INTSEC-UC01-A1-DER-001 | 1.0; blob `ef92e8f7df5b29da5bc14f47de7163d6f37c4435` |

## 15. Document Control and Version Record

| Field | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CAS-001 |
| Version | 1.1 |
| Document Status | FINAL — PUBLISHED — ACCEPTED BY HUMAN AUTHORITY (2026-12-02) |
| Historical Version | v1.0 preserved unchanged |
| Scope | Historical authorization boundary and recovered one-time authorization evidence |
| One-time collection authorization | GRANTED — 2026-12-01; EXHAUSTED |
| Additional collection authorization | NOT GRANTED |
| Synthetic Test Execution Authorization | NOT GRANTED |
| Actual A1 Execution Authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |
| Host inspection / command execution for v1.1 preparation | NOT PERFORMED |
| Source documents modified | None |
| Change Summary | Adds recovered direct Human Authority approval evidence for the one-time RCP-001 v1.0 §7.1–§7.4 collection; distinguishes document acceptance, execution authorization, operator-reported execution, independent verification, and result acceptance; records the one-time authorization as exhausted. Preserves v1.0 historical content and all downstream non-authorizations. |

## 16. Version History

| Version | Date | Description |
|---|---|---|
| 1.0 | 2026-12-01 | Original one-session, one-pass collection authorization scope proposal and decision record. |
| 1.1 | 2026-12-02 | Published controlled supplement recording recovered direct one-time Human Authority approval and its evidence limitations. |

---

**End of Document — TOS-INTSEC-UC01-A1-CAS-001 v1.1**
