# TOS — UC-01 A1 Read-only Collection Result Record

**Document ID:** TOS-INTSEC-UC01-A1-RCR-001  
**Version:** 1.0  
**Document Status:** FINAL — READY FOR HUMAN AUTHORITY REVIEW AND ACCEPTANCE  
**Collection Outcome:** PARTIAL  
**Workstream:** Integration Security — UC-01 / A1  
**Assessment Label:** `E1-ENV-01`  
**Parent Authorization Scope:** TOS-INTSEC-UC01-A1-CAS-001, Version 1.0  
**Parent Collection Plan:** TOS-INTSEC-UC01-A1-RCP-001, Version 1.0  
**Production Authorization:** NOT GRANTED

---

## 1. Purpose and Determination

This record captures the sanitized results and operator attestations for the one-time, limited read-only metadata collection authorized under `TOS-INTSEC-UC01-A1-CAS-001` v1.0. It records only the information permitted by CAS-001 §6 and RCP-001 §8.

**Overall outcome: `PARTIAL`.** The operator confirmed that all four authorized command blocks were run once, on the intended primary Windows ARM64 TOS host, in an ordinary non-elevated PowerShell session. The submitted results provide the named-command inventory and selected operating-system, device, and processor metadata. However, the first command block returned only column headings; no values were provided for `PSVersion`, `PSEdition`, or `Platform`. Those three fields therefore remain `UNKNOWN`.

The missing values are not inferred or reconstructed. No command was rerun, and no retry or additional collection is authorized by this record. Because the required PowerShell metadata is incomplete, the collection is not classified as `COMPLETE`.

This record does not select an E1 candidate, establish environment suitability, authorize a synthetic test, authorize actual A1 execution, or grant Production Authorization.

## 2. Collection Context and Operator Attestations

| Field | Recorded value | Evidence / qualification |
|---|---|---|
| Assessment label | `E1-ENV-01` | Non-identifying label from CAS-001. |
| Observation date | 2026-12-01 | Date associated with the collection in this conversation. |
| Observation time | Approximately 11:00 | Operator-reported approximate time. |
| Time zone | Iran local time, UTC+03:30 | Explicitly confirmed by the operator. |
| Target device | Primary TOS host — Surface Pro X | Operator confirmed the intended primary host. Device metadata is also consistent with this attestation. |
| Session context | Ordinary, non-elevated PowerShell | Explicitly confirmed by the operator. |
| Command execution count | Each of the four authorized blocks was run exactly once | Explicitly confirmed by the operator. |
| Parent command baseline | `TOS-INTSEC-UC01-A1-RCP-001` v1.0, §7.1–§7.4 | Git Blob SHA `32d1f4f1e028285099631696b026231f692a3712`. |
| Output handling | Sanitized text transcription supplied in conversation | No raw console dump, screenshot, or independent host access is represented by this record. |

The target, session, run-count, and approximate time details above are operator attestations. The assistant did not execute commands on the host and did not independently inspect the device.

## 3. Sanitized Collection Results

### 3.1 PowerShell session metadata — RCP-001 §7.1

| Field | Result |
|---|---|
| `PSVersion` | `UNKNOWN` |
| `PSEdition` | `UNKNOWN` |
| `Platform` | `UNKNOWN` |

**Observation:** The submitted output contained the column headings only. No value was visible for any of the three fields. The operator later supplied the same header-only output; it did not add the missing values.

**Handling:** The values remain `UNKNOWN`. No inference is made from the PowerShell prompt, operating-system version, or other metadata. No command was rerun to recover them.

### 3.2 Named application command inventory — RCP-001 §7.2

| Name | `DiscoverableByName` | `FileVersion` reported | Recorded interpretation |
|---|---:|---|---|
| `python` | `True` | `3.13.5` | Discoverable by name; file-version metadata returned. |
| `py` | `True` | `3.13.5` | Discoverable by name; file-version metadata returned. |
| `podman` | `True` | `UNKNOWN` (blank in submitted output) | Command is discoverable; file-version metadata was not returned. |
| `wsl` | `True` | `10.0.26100.8737 (WinBuild.160101.0800)` | Discoverable by name; file-version metadata returned. |
| `docker` | `False` | `NOT APPLICABLE` | Not resolved as an application command by name in the observed command-resolution path. |
| `pwsh` | `False` | `NOT APPLICABLE` | Not resolved as an application command by name in the observed command-resolution path. |

Interpretation limits:

- `DiscoverableByName = True` establishes only that the named application command was resolved through the command-resolution path used for this collection. It does not establish that the tool is configured, operationally suitable, approved, or an A1 executor.
- `DiscoverableByName = False` does not prove that the corresponding software is absent from the device. It means only that the named application command was not resolved through the observed command-resolution path.
- The blank Podman `FileVersion` is `UNKNOWN`; it is not evidence that Podman is absent or unusable.
- No discovered application was launched to obtain version output or test behavior.

### 3.3 Selected operating-system metadata — RCP-001 §7.3

| Field | Reported value |
|---|---|
| `Caption` | `Microsoft Windows 11 Pro` |
| `Version` | `10.0.26300` |
| `BuildNumber` | `26300` |
| `OSArchitecture` | `ARM 64-bit Processor` |

### 3.4 Selected device metadata — RCP-001 §7.4

| Field | Reported value |
|---|---|
| `Manufacturer` | `Microsoft Corporation` |
| `Model` | `Surface Pro X` |
| `SystemType` | `ARM64-based PC` |
| `TotalPhysicalMemory` | `16609443840` bytes (approximately `15.47 GiB`) |

### 3.5 Selected processor metadata — RCP-001 §7.4

| Field | Reported value |
|---|---:|
| `Architecture` | `12` |
| `NumberOfCores` | `8` |
| `NumberOfLogicalProcessors` | `8` |

The numeric processor architecture value is retained exactly as reported. The OS and system-type fields independently report an ARM64 platform. No processor benchmark or runtime test was performed.

## 4. Evidence Provenance and Classification

| Evidence item | Source / method | Evidence class | Limitation |
|---|---|---|---|
| Named-command inventory | Sanitized transcription of RCP-001 §7.2 output supplied by the operator after the authorized collection | E1 — current authorized observation, operator-transcribed | Not independently witnessed by the assistant; only the permitted fields are retained. |
| OS/device/processor metadata | Sanitized transcription of RCP-001 §7.3–§7.4 output supplied by the operator after the authorized collection | E1 — current authorized observation, operator-transcribed | Not independently witnessed by the assistant; only the permitted fields are retained. |
| PowerShell session metadata | RCP-001 §7.1 output supplied by the operator | E1 — current authorized observation, incomplete output | Column headings were visible, but all three requested values were missing. |
| Target confirmation | Operator confirmation in conversation | E5 — operator assertion | Not independently verified by host access. |
| Non-elevated session confirmation | Operator confirmation in conversation | E5 — operator assertion | No privilege or token inspection was authorized or performed. |
| One-time execution confirmation | Operator confirmation in conversation | E5 — operator assertion | No independent execution log was collected. |
| Approximate time and time zone | Operator confirmation in conversation | E5 — operator assertion | Time is approximate; no exact timestamp was captured. |

The evidence describes the values submitted by the operator. This record does not claim independent observation by the assistant, access to the host, or cryptographic integrity of the operator's local console output.

## 5. Collection Completeness Assessment

| Requirement | Result | Basis |
|---|---|---|
| Intended primary Windows ARM64 host confirmed | PASS — operator-attested | Operator confirmed Surface Pro X as the intended primary TOS host; reported OS/device metadata is consistent. |
| Ordinary non-elevated session confirmed | PASS — operator-attested | Operator explicitly confirmed. |
| Four authorized blocks run once each | PASS — operator-attested | Operator explicitly confirmed. |
| PowerShell metadata returned | PARTIAL | No values for `PSVersion`, `PSEdition`, or `Platform`. |
| Six named-command inventory returned | PASS — within observed output | All six command rows were supplied. Podman file version remains `UNKNOWN`. |
| Selected OS metadata returned | PASS — within observed output | All four requested OS fields were supplied. |
| Selected device metadata returned | PASS — within observed output | All four requested device fields were supplied. |
| Selected processor metadata returned | PASS — within observed output | All three requested processor fields were supplied. |
| Sanitized handoff | PASS — based on submitted content | No hostname, username, account identifier, full executable path, or secret value is included in this record. |

**Collection Outcome: `PARTIAL`.** The four blocks were reported as executed once, but the output set does not contain every requested PowerShell session value. A run-count attestation does not convert missing output values into collected evidence.

## 6. Findings Supported by This Record

The following narrow findings are supported:

1. The operator reports that the collection was performed on the intended primary Surface Pro X TOS host, in an ordinary non-elevated PowerShell session, on 2026-12-01 at approximately 11:00 Iran local time (UTC+03:30).
2. The submitted inventory reports `python`, `py`, `podman`, and `wsl` as discoverable by name. It reports `docker` and `pwsh` as not discoverable by name in the observed command-resolution path.
3. The submitted inventory reports file-version metadata for `python`, `py`, and `wsl`. Podman file-version metadata remains unknown.
4. The submitted OS and system-type metadata identify a Windows 11 Pro ARM64-class platform and a Surface Pro X model.
5. The PowerShell session version, edition, and platform values remain unknown.

These findings refresh only the exact command-discoverability and platform metadata requested by RCP-001. They do not establish software configuration, runtime health, operational suitability, security enforcement, or A1 capability.

## 7. Explicitly Unestablished Matters

This collection does not provide evidence sufficient to establish any of the following:

| Requirement / decision | Current state after this collection |
|---|---|
| Existing A1-specific E1 executor identified | NOT ESTABLISHED |
| Any general-purpose tool approved or assigned as A1 executor | NOT APPROVED / NOT ASSIGNED |
| E1-CAP-01 through E1-CAP-16 satisfied | NOT ESTABLISHED by this collection |
| Bounded fixture/input workspace | NOT EVIDENCED |
| Input immutability or source protection | NOT EVIDENCED |
| Separate and enforced output boundary | NOT EVIDENCED |
| Separation from Registry, Knowledge Base, repository, and operational data | NOT EVIDENCED by this collection |
| Independent execution identities or effective access-control boundary | NOT ESTABLISHED |
| Secrets exclusion | NOT ESTABLISHED |
| Offline condition or OS-level egress denial | NOT ESTABLISHED |
| Evidence preservation and cleanup separation | NOT EVIDENCED |
| Suitability for SYN-A1-01 through SYN-A1-15 | NOT ESTABLISHED |
| Actual A1 executor preflight or A1 execution | NOT PERFORMED |
| G1 Source Readiness decision | NOT DECIDED |
| Production Authorization | NOT GRANTED |

The presence of a shell, language runtime, command, local host, or platform feature must not be treated as proof of a complete E1 workflow or a secure test environment.

## 8. Scope Compliance and Non-Authorization Record

Based on the operator's attestations and the submitted sanitized output:

- The collection was reported as limited to the four RCP-001 §7.1–§7.4 command blocks.
- Each block was reported as run once; no retry or additional command was reported.
- No discovered application was reported as launched to obtain version information.
- No installation, configuration change, repair, runtime enablement, network probe, external connection, fixture creation, or test execution is reported in this collection.
- No raw host inventory or raw console dump is included in this record.

This record does not independently verify the absence of unreported actions. It records the bounded operator attestations and supplied output only.

The following remain NOT AUTHORIZED or NOT GRANTED:

- another host collection, retry, troubleshooting command, or expanded inventory;
- installation, update, repair, configuration, runtime, filesystem, identity, permission, or network changes;
- E1 candidate selection or assignment as A1 executor;
- synthetic fixture preparation or execution of SYN-A1-01 through SYN-A1-15;
- A1 executor preflight or actual A1 execution;
- model/provider selection or external integration;
- A2–A5 work, a G1–G4 decision, or any downstream handoff; and
- Production Authorization.

## 9. Recommended Next Step

After Human Authority review and acceptance of this result record, the next justified step is a **documentary reassessment** of the existing E1 candidate evidence and environment evidence using the accepted ROA-001 procedure and this sanitized collection record.

That reassessment must keep the candidate question and environment question separate, map all 16 E1-CAP requirements without inferring behavior from command presence, preserve the `UNKNOWN`, `NOT EVIDENCED`, and `NOT ESTABLISHED` states, and provide a CP-02 recommendation only if the evidence supports one.

No further live host collection is recommended solely to recover the three missing PowerShell values. Under the one-time CAS-001 authorization, the collection pass has ended; any additional collection would require a new, separately reviewed and explicitly authorized scope. This result record does not authorize that new collection.

## 10. Governing References and Baseline Integrity

The following source documents were fetched from repository `main` for this record:

| Reference | Document ID | Version | Git Blob SHA |
|---|---|---:|---|
| Read-only Collection Justification and Authorization Plan | TOS-INTSEC-UC01-A1-RCP-001 | 1.0 | `32d1f4f1e028285099631696b026231f692a3712` |
| Limited Read-only Collection Authorization Scope | TOS-INTSEC-UC01-A1-CAS-001 | 1.0 | `d66e246621d6695f5446aa138c820a019f5bff16` |
| Read-only Candidate and Environment Assessment Procedure | TOS-INTSEC-UC01-A1-ROA-001 | 1.0 | `3d9c10cdba41ad620dcad96cb25f150f062cbc0a` |

The SHAs above identify the reviewed Git blobs; they are not file-system SHA-256 digests. RCP-001 and CAS-001 were read from `main`. No repository write or change was performed in preparing this record.

## 11. Human Authority Review and Acceptance

Human Authority review should confirm that:

- the operator attestations are recorded accurately;
- the sanitized values match the output the operator intended to submit;
- the three PowerShell metadata fields remain `UNKNOWN`;
- the collection outcome remains `PARTIAL`; and
- the limits and non-authorizations in this record are preserved.

**Human Authority decision:** PENDING  
**Acceptance statement:** `I formally accept TOS-INTSEC-UC01-A1-RCR-001, Version 1.0.`  
**Acceptance date/time:** To be recorded upon explicit acceptance.

Acceptance of this result record acknowledges the accuracy and handling of the recorded evidence. It does not authorize any further collection, test, A1 execution, system change, integration, or production activity.

## 12. Document Control and Version Record

| Field | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-RCR-001 |
| Version | 1.0 |
| Document Status | FINAL — READY FOR HUMAN AUTHORITY REVIEW AND ACCEPTANCE |
| Collection Outcome | PARTIAL |
| Parent authorization | TOS-INTSEC-UC01-A1-CAS-001 v1.0 |
| Parent collection plan | TOS-INTSEC-UC01-A1-RCP-001 v1.0 |
| Scope | Sanitized record of one-time, limited read-only metadata collection and operator attestations |
| Change Summary | Initial result record; captures the submitted command inventory and platform metadata, records missing PowerShell session values as UNKNOWN, classifies the collection PARTIAL, and preserves all downstream authorization boundaries. |
| Repository publication | NOT YET PUBLISHED |
| Human Authority acceptance | PENDING |
| Additional collection authorization | NOT GRANTED |
| Synthetic E1 test authorization | NOT GRANTED |
| Actual A1 execution authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |

---

**End of Document**
