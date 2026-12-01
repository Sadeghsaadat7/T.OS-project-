# TOS — UC-01 A1 Limited Read-only Collection Authorization Scope

**Document ID:** TOS-INTSEC-UC01-A1-CAS-001  
**Version:** 1.0  
**Document Status:** FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE  
**Workstream:** Integration Security — UC-01 / A1  
**Parent Plan:** TOS-INTSEC-UC01-A1-RCP-001, Version 1.0  
**Parent Plan Git Blob SHA:** `32d1f4f1e028285099631696b026231f692a3712`  
**Execution Authorization:** NOT GRANTED  
**Synthetic Test Execution Authorization:** NOT GRANTED  
**Actual A1 Execution Authorization:** NOT GRANTED  
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This document converts the accepted Read-only Collection Justification and Authorization Plan (RCP-001) into a precise, one-session authorization boundary for a possible limited metadata collection on the primary Windows ARM64 TOS host.

It defines the target, permitted action, exact command source, execution limits, operator attestations, output handling, stop conditions, and the separate Human Authority decision required before any command is run.

This document is an authorization scope proposal. Its publication or acceptance does not itself authorize collection or execution.

## 2. Decision Context

The following documents have been accepted:

- `TOS-INTSEC-UC01-A1-ROA-001` — Read-only Candidate and Environment Assessment Procedure.
- `TOS-INTSEC-UC01-A1-RCP-001` — Read-only Collection Justification and Authorization Plan.

RCP-001 recommends a limited metadata-only collection to refresh selected information about the current PowerShell session, discoverability of six specifically named application commands, selected operating-system properties, and selected device/processor-capacity properties.

The collection is intended only to inform a later documentary assessment. It does not perform A1, test an E1 candidate, validate an execution environment, or establish isolation or network controls.

## 3. Authorization Object and Exact Parent Baseline

The sole proposed authorization object is the exact command allowlist in **RCP-001 §7.1–§7.4**, from the verified parent document identified by:

- Document ID: `TOS-INTSEC-UC01-A1-RCP-001`
- Version: `1.0`
- Git Blob SHA: `32d1f4f1e028285099631696b026231f692a3712`

The four permitted command blocks are:

1. RCP-001 §7.1 — PowerShell session metadata.
2. RCP-001 §7.2 — Presence and file-version metadata for the six named application commands.
3. RCP-001 §7.3 — Selected operating-system metadata.
4. RCP-001 §7.4 — Selected device and processor-capacity metadata.

**The command text must be copied unchanged from that exact parent baseline.** This scope does not authorize a rewritten, shortened, extended, substituted, or otherwise modified command. If the referenced parent version or SHA cannot be confirmed, do not execute; return for document-control reconciliation.

## 4. Target Boundary

### 4.1 Permitted target

Exactly one device: the primary Windows ARM64 host historically used for TOS development and previously identified as the Surface Pro X / Windows 11 Pro environment.

The operator must personally confirm, before opening the collection session, that the device in front of them is the intended primary TOS host. No extra command may be run to identify the device under this scope.

### 4.2 Explicitly excluded targets

- The secondary MacBook.
- Any other computer, virtual machine, cloud host, container, remote session, or substitute device.
- Any second device, even if technically similar.

### 4.3 Identity minimization

Use the non-identifying assessment label `E1-ENV-01` unless the Human Authority specifies another label.

Do not collect or share a hostname, serial number, hardware UUID, username, account name, domain, email address, full executable path, or other unique device/account identifier.

## 5. Permitted Execution Boundary

Only the four unmodified command blocks identified in §3 may be run, in the order listed, and only after the separate authorization in §10 is explicitly granted.

Execution conditions:

- One ordinary, non-elevated PowerShell session on the permitted target.
- One collection pass: each of the four command blocks is run no more than once.
- Run the blocks interactively and in the foreground; do not create a script file, scheduled task, wrapper, transcript, or automated collection job.
- Do not save raw output automatically.
- Do not run discovered applications to obtain version information or test behavior.
- Do not add commands to verify, troubleshoot, expand, or repeat the collection.
- Do not use administrator privileges, privilege elevation, execution-policy bypass, or another account.
- Do not access external services or perform any network request, DNS lookup, ping, port check, browser access, or connectivity/egress probe.

A missing named command is an expected inventory result, not a reason to install or search for it. A null file-version value is `UNKNOWN`, not a reason to invoke the executable or use another version command.

## 6. Permitted Data Elements

Only the following selected values may be included in the shared collection result:

| Group | Permitted shared values |
|---|---|
| Collection context | Assessment label `E1-ENV-01`; observation date/time/timezone; operator attestation that the session was non-elevated |
| PowerShell session | `PSVersion`, `PSEdition`, `Platform` |
| Named command inventory | For each of `python`, `py`, `podman`, `wsl`, `docker`, `pwsh`: `DiscoverableByName` and `FileVersion`, or `UNKNOWN` / `UNAVAILABLE` as applicable |
| Operating system | `Caption`, `Version`, `BuildNumber`, `OSArchitecture` |
| Device | `Manufacturer`, `Model`, `SystemType`, `TotalPhysicalMemory` |
| Processor | `Architecture`, `NumberOfCores`, `NumberOfLogicalProcessors` |
| Exceptions | Command error category or a concise redaction/stop note, without raw path or sensitive payload |

The executable path may be used locally by the exact RCP-001 §7.2 block for file-version metadata lookup, but it must not be copied into the shared result.

## 7. Prohibited Actions and Data

This scope does not authorize or permit:

- Any command not explicitly listed in RCP-001 §7.1–§7.4.
- Full software, package, module, process, service, driver, scheduled-task, filesystem, or environment-variable inventories.
- Registry, Knowledge Base, source-media, YouTube, lesson, transcript, caption, or actual A1 input inspection.
- File or directory search; file creation, modification, deletion, or copying.
- ACL, permission, identity-switching, access-denial, or privilege tests.
- Firewall, route, interface, DNS, socket, port, traffic, connectivity, or egress inspection/probing.
- Runtime, container, WSL2, Hyper-V, Sandbox, Windows-feature, or network configuration inspection beyond the exact command-presence inventory in RCP-001 §7.2.
- Installation, update, repair, configuration, activation, enablement, deployment, service start/stop, or host/runtime change.
- Fixture creation, synthetic test execution, A1 preflight, actual A1 execution, model/provider selection, or integration setup.
- Collection or disclosure of secrets, credentials, tokens, cookies, keys, certificates, secret-store contents, or authentication material.

## 8. Operator Pre-Execution Attestation

Immediately before the first command, the operator must be able to attest to every item below:

1. The device is the intended primary Windows ARM64 TOS host.
2. The PowerShell session is ordinary and non-elevated; it was not opened using “Run as administrator”.
3. The operator is using the exact RCP-001 v1.0 command blocks identified by the parent Git Blob SHA in §3.
4. The operator understands that the scope permits one collection pass only and no troubleshooting or command additions.
5. The operator will review output locally and share only the values permitted by §6.
6. No raw output, full path, account/device identifier, or unexpected sensitive content will be transmitted.

If any item cannot be confirmed, do not start the collection. Record `BLOCKED — PRE-EXECUTION CONDITION NOT MET` and return the issue to the Human Authority.

## 9. Output Handling and Handoff

Review the output locally before sharing any result. Provide only a sanitized transcription of the fields listed in §6. Do not send screenshots, terminal recordings, full console dumps, raw logs, or copied executable paths.

If unexpected personal, account, path, credential, secret, or unrelated content appears, stop. Do not include that content in the handoff. State only that unexpected sensitive or out-of-scope content appeared and identify the affected command block by section number.

Use the following result structure:

```text
Assessment Label: E1-ENV-01
Observation Date/Time/Timezone:
Target Attestation: Intended primary Windows ARM64 TOS host — CONFIRMED / NOT CONFIRMED
Session Attestation: Ordinary non-elevated PowerShell — CONFIRMED / NOT CONFIRMED
Parent Baseline: TOS-INTSEC-UC01-A1-RCP-001 v1.0
Parent Git Blob SHA: 32d1f4f1e028285099631696b026231f692a3712

PowerShell:
PSVersion:
PSEdition:
Platform:

Named Commands:
python — DiscoverableByName: ; FileVersion:
py — DiscoverableByName: ; FileVersion:
podman — DiscoverableByName: ; FileVersion:
wsl — DiscoverableByName: ; FileVersion:
docker — DiscoverableByName: ; FileVersion:
pwsh — DiscoverableByName: ; FileVersion:

Operating System:
Caption:
Version:
BuildNumber:
OSArchitecture:

Device:
Manufacturer:
Model:
SystemType:
TotalPhysicalMemory:

Processor:
Architecture:
NumberOfCores:
NumberOfLogicalProcessors:

Command Errors / Redactions / Stop Notes:
Collection Outcome: COMPLETE / PARTIAL / BLOCKED
Operator Attestation: I reviewed the local output and shared only the permitted fields.
```

Do not interpret a collection result as proof of an E1 executor, workspace isolation, input immutability, output confinement, secrets exclusion, or offline/egress enforcement. Preserve `NOT EVIDENCED`, `NOT ESTABLISHED`, and `UNKNOWN` states unless separate evidence supports a change.

## 10. Separate Human Authority Execution Decision

The execution decision must be explicit and separate from document acceptance. No command may be run based only on the user's agreement to prepare this scope, publication of this document, or acceptance of this document.

### 10.1 Proposed authorization statement

The following statement, if expressly issued by the Human Authority after accepting this document, grants only the bounded one-time collection described here:

> I authorize one-time execution of only the four exact command blocks in §7.1–§7.4 of `TOS-INTSEC-UC01-A1-RCP-001` version 1.0 (Git Blob SHA `32d1f4f1e028285099631696b026231f692a3712`), on the intended primary Windows ARM64 TOS host, in one ordinary non-elevated PowerShell session, subject to all limits and stop conditions in `TOS-INTSEC-UC01-A1-CAS-001` version 1.0. No other command or action is authorized.

### 10.2 Authorization limits

If granted, the authorization:

- applies to one collection pass in one session only;
- ends when that session is closed or the collection pass is completed, whichever occurs first;
- does not permit retries, substitutions, troubleshooting commands, or a second collection session;
- does not authorize automatic or repository upload of raw output; and
- does not authorize any action excluded by §7.

If collection cannot be completed within those limits, stop and request a new Human Authority decision. Do not infer permission to continue.

### 10.3 Decision record

| Decision field | State |
|---|---|
| CAS-001 document acceptance | PENDING HUMAN AUTHORITY ACCEPTANCE |
| Explicit one-time collection authorization | NOT GRANTED |
| Authorization date/time | NOT RECORDED |
| Target attestation | PENDING OPERATOR ATTESTATION |
| Collection execution | NOT PERFORMED |
| Collection result acceptance | NOT DECIDED |

## 11. Stop Conditions

Stop immediately, without workaround or scope expansion, if:

- the target device or operating-system/architecture class does not match the authorized target;
- the session is elevated, elevation is requested, or an administrator action appears necessary;
- the exact parent RCP version/SHA cannot be confirmed;
- any command text differs from the authorized parent baseline;
- any command requests network access or appears to initiate network activity;
- an application would need to be launched to obtain a value;
- unexpected personal, account, path, credential, secret, or unrelated data appears;
- a command fails in a way that would require a retry, alternate command, installation, repair, or configuration change; or
- the operator is uncertain whether an action is permitted.

Record only the stop category and affected section. Do not transmit sensitive output. The outcome must be `BLOCKED` or `PARTIAL`, as appropriate; never describe an incomplete collection as `COMPLETE`.

## 12. Interpretation and Downstream Decision Boundary

The collection result may support only a refreshed documentary assessment of:

1. which of the six named application commands are discoverable in the current command-resolution path and whether file-version metadata is available; and
2. the selected PowerShell, operating-system, device, and processor metadata.

A positive inventory result does not select or approve an E1 executor. A device/platform match does not establish environment suitability. The inventory cannot establish a secure workspace, immutable inputs, output confinement, effective access-control boundaries, independent identities, secrets exclusion, or offline enforcement.

After review, the Human Authority must separately decide whether to accept the sanitized collection evidence and whether any next documentary assessment is warranted. Synthetic E1 tests, actual A1 execution, runtime/network/system changes, and Production Authorization remain separate decisions.

## 13. Authorization Separation Matrix

| Activity | Status under this document |
|---|---|
| Prepare and publish this scope document | In scope |
| Accept this scope document | Requires explicit Human Authority acceptance |
| Run the exact RCP-001 §7.1–§7.4 commands | NOT AUTHORIZED until separate explicit decision in §10 |
| Add or substitute commands | NOT AUTHORIZED |
| Repeat collection or troubleshoot | NOT AUTHORIZED |
| Upload raw command output to GitHub | NOT AUTHORIZED |
| Accept sanitized collection results | Requires separate Human Authority decision |
| Select/assign an E1 executor | NOT AUTHORIZED |
| Create fixtures or run SYN-A1-01 through SYN-A1-15 | NOT AUTHORIZED |
| A1 executor preflight or actual A1 execution | NOT AUTHORIZED |
| Host/runtime/filesystem/identity/permission/network changes | NOT AUTHORIZED |
| Production Authorization | NOT GRANTED |

## 14. References

| Reference | Document ID | Version / baseline |
|---|---|---|
| Read-only Candidate and Environment Assessment Procedure | TOS-INTSEC-UC01-A1-ROA-001 | 1.0; accepted |
| Read-only Collection Justification and Authorization Plan | TOS-INTSEC-UC01-A1-RCP-001 | 1.0; accepted; Git Blob SHA `32d1f4f1e028285099631696b026231f692a3712` |
| Synthetic E1 Feasibility Test Plan | TOS-INTSEC-UC01-A1-STP-001 | 1.0; accepted; execution not authorized |
| Local A1 Structured Executor Feasibility Plan | TOS-INTSEC-UC01-A1-FP-001 | 1.0; accepted |

## 15. Document Control and Version Record

| Field | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CAS-001 |
| Version | 1.0 |
| Document Status | FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE |
| Scope | Exact boundary and separate authorization control for one limited read-only metadata collection session |
| Explicit Collection Execution Authorization | NOT GRANTED |
| Synthetic Test Execution Authorization | NOT GRANTED |
| Actual A1 Execution Authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |
| Change Summary | Defines a one-session, one-pass authorization boundary tied to the exact accepted RCP-001 command allowlist; includes target controls, operator attestations, data minimization, stop conditions, handoff format, and separate Human Authority authorization. |

---

**End of Document**
