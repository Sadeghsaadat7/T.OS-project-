# TOS — UC-01 A1 Read-only Collection Justification and Authorization Plan

**Document ID:** TOS-INTSEC-UC01-A1-RCP-001  
**Version:** 1.0  
**Document Status:** FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE  
**Workstream:** Integration Security — UC-01 / A1  
**Related Assessment:** TOS-INTSEC-UC01-A1-ROA-001  
**Assessment Subject:** Existing E1 candidate capability and one proposed local test environment  
**Execution Authorization:** NOT GRANTED  
**Synthetic Test Execution Authorization:** NOT GRANTED  
**Actual A1 Execution Authorization:** NOT GRANTED  
**Production Authorization:** NOT GRANTED

---

## 1. Purpose

This plan evaluates the necessity, decision value, collection risk, and minimum scope of a possible live read-only inventory for the UC-01 A1 E1 feasibility path. It translates the accepted Read-only Candidate and Environment Assessment procedure into a narrowly bounded proposal for Human Authority review.

The plan does not report that live inspection has occurred. It does not itself authorize any command, host inspection, candidate selection, test, or operational activity.

## 2. Decision Context and Current Baseline

The accepted A1 task remains limited to one provisional candidate, `SU-CAND-01 / Registry Record 57`, and A1 Source Readiness Assessment only. The local E1 path remains preferred because it is intended to use existing deterministic/structured capabilities without a model-provider integration.

The accepted feasibility documents establish the capability and evidence criteria, but do not identify an approved E1 executor or establish that the current host/environment is suitable for a later synthetic test.

| Item | Current state | Consequence |
|---|---|---|
| A1 task package | Accepted | Defines the bounded A1 task; does not select an executor. |
| Executor method assessment | Accepted | E1/no-model-first remains the preferred method. |
| E1 feasibility plan | Accepted | Defines 16 mandatory capability areas and later proof requirements. |
| Synthetic E1 test plan | Accepted | Defines 15 synthetic scenarios; no test is authorized. |
| Read-only assessment procedure | Accepted | Defines the evidence model and inspection restrictions. |
| E1 candidate | NOT SELECTED | No tool or workflow is approved or assigned as A1 executor. |
| Current environment suitability | NOT ESTABLISHED | Historical host/runtime observations are not current proof. |
| Offline enforcement | NOT ESTABLISHED | No read-only inventory can create or prove egress denial. |
| Synthetic execution | NOT AUTHORIZED | Requires a separate decision and authorization. |
| Actual A1 execution | NOT AUTHORIZED | Requires a separate decision and authorization. |
| Production Authorization | NOT GRANTED | Remains a separate authority decision. |

## 3. Decision Question

Would a minimal, metadata-only, read-only collection on the previously identified primary Windows ARM64 TOS host produce enough current information to make the next candidate/environment assessment more evidence-based, without collecting unnecessary personal/system data or changing host state?

The assessment must keep two conclusions separate:

1. Whether an already-available local tool or bounded combination merits consideration as a potential E1 candidate.
2. Whether the proposed environment has sufficient existing evidence to be considered for a later synthetic test.

A positive result for one does not establish a positive result for the other.

## 4. Necessity and Decision Value

### 4.1 Value of a narrowly scoped collection

A limited live inventory can provide current evidence for facts that may have changed since the historical environment reports:

- whether a small, predefined set of relevant command-line substrates is currently discoverable;
- the file-version metadata of those exact discovered applications, where available without running them;
- the currently reported PowerShell edition/version and selected operating-system/platform properties; and
- whether the primary host still matches the previously described Windows ARM64 environment class.

These facts can prevent the assessment from relying on stale assumptions and can identify whether any already-present substrate merits further documentary review.

### 4.2 What the collection cannot establish

The proposed collection cannot establish:

- that PowerShell, Python, a container engine, or any other general-purpose tool is by itself a complete A1 executor;
- that any candidate satisfies the 16 E1 capabilities or behaves correctly;
- that source inputs are protected from modification or outputs are confined to a designated location;
- that Agent identities are independent or that filesystem access is effectively denied;
- that the environment is offline or that OS-level egress is denied;
- that secrets are absent from the host or all configuration; or
- that the environment is approved for synthetic tests, actual A1, or production.

Behavioral claims require the separately authorized synthetic tests. Isolation and network-enforcement claims require directly relevant existing evidence or a separately authorized control assessment. No such proof is created by the commands in this plan.

### 4.3 Cost-benefit conclusion

**Recommendation: GO — LIMITED METADATA COLLECTION FOR HUMAN AUTHORITY DECISION.**

The decision value is sufficient because current tool-presence and platform facts directly affect whether a pre-existing E1 path can be considered. The technical side-effect risk of the proposed queries is low because they use local read/metadata operations and do not launch discovered applications, write files, alter settings, or contact external services.

The information-disclosure risk is non-zero because software presence, application metadata, OS build, and device model are operational information. That risk is manageable through the strict allowlist, omission of account/host identifiers and full paths, local review, selective sharing, and prohibition on repository upload by default.

The recommendation is deliberately limited. It is not a recommendation to inspect the full host, browse directories, enumerate installed software, inspect ACLs, probe the network, or run tests.

## 5. Target and Scope Boundary

### 5.1 Proposed target

One device only: the primary Windows ARM64 host historically used for TOS development and previously described as a Surface Pro X / Windows 11 Pro environment.

The operator must confirm locally, before running any command, that the device in front of them is that intended primary host. If the device, operating-system family, or architecture does not match the intended scope, stop. Do not substitute the secondary MacBook or any other device under this authorization plan.

No machine hostname, serial number, hardware UUID, username, account name, domain, email address, or full executable path is required in the shared results. The Human Authority may assign a non-identifying assessment label such as `E1-ENV-01`.

### 5.2 Included

- Current PowerShell session version/edition/platform metadata.
- Presence of only the explicitly named local application commands in §7.
- File-version metadata for those exact discovered application executables, where available without executing them.
- Selected OS build/architecture and non-unique hardware capability metadata listed in §7.

### 5.3 Excluded

- The secondary MacBook or any other host/device.
- Full installed-software, package, module, process, service, driver, or scheduled-task inventories.
- User profiles, personal folders, browser profiles, email, documents, downloads, or unrelated project folders.
- Full environment-variable values, credentials, tokens, cookies, keys, certificates, secret stores, or authentication material.
- Registry contents, Knowledge Base contents, source media, YouTube page access, lesson content, or actual A1 task inputs.
- ACL enumeration, permission-denial experiments, identity switching, privilege elevation, or administrator-only inspection.
- Firewall rules, routes, interfaces, DNS, sockets, listening ports, traffic, connectivity, or egress probes.
- Runtime, container, WSL2, Hyper-V, Sandbox, or Windows-feature enablement/configuration checks beyond the limited command-presence inventory below.
- Any installation, update, repair, configuration, file creation, deletion, modification, or test execution.

## 6. Collection Principles and Risk Controls

1. **Read-only only:** no command may create, change, delete, install, configure, repair, start, stop, or deploy anything.
2. **Non-elevated context:** use an ordinary PowerShell session; do not run as Administrator and do not bypass execution policy or other controls.
3. **Exact allowlist:** only the commands in §7 may be run. No command may be appended or substituted without separate approval.
4. **No application execution:** discovered Python, Docker, Podman, WSL, or other executables must not be launched to obtain version output or test behavior.
5. **No network:** no network request, name lookup, ping, port check, browser access, or external connection is permitted.
6. **No secrets:** do not read or share secret values or secret-bearing configuration. If unexpected sensitive content appears, stop and do not transmit it.
7. **Data minimization:** share only the selected properties defined in §7. Do not share full paths or identifiers.
8. **No automatic upload:** raw collection output must not be committed to GitHub or uploaded to the repository. The final assessment report may cite sanitized evidence references without embedding sensitive host details.
9. **Stop on mismatch or error:** if the host identity is uncertain, a command requests elevation, output includes unexpected sensitive material, or behavior differs from the described read-only operation, stop and report the condition.

## 7. Proposed Exact Command Allowlist

The following is the proposed command set for a future, separately declared collection authorization. **None of these commands is authorized by publication or acceptance of this plan.** The Human Authority must explicitly approve this exact set before execution.

### 7.1 PowerShell session metadata

```powershell
$PSVersionTable | Select-Object PSVersion, PSEdition, Platform
```

Purpose: identify the current shell version/edition/platform only.

### 7.2 Presence and file-version metadata for named application commands

```powershell
$names = 'python', 'py', 'podman', 'wsl', 'docker', 'pwsh'
foreach ($name in $names) {
    $cmd = Get-Command -Name $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -eq $cmd) {
        [pscustomobject]@{ Name = $name; DiscoverableByName = $false; FileVersion = $null }
    }
    else {
        $fileVersion = $null
        try {
            $fileVersion = [System.Diagnostics.FileVersionInfo]::GetVersionInfo($cmd.Source).FileVersion
        }
        catch {
            $fileVersion = $null
        }
        [pscustomobject]@{ Name = $name; DiscoverableByName = $true; FileVersion = $fileVersion }
    }
}
```

Purpose: identify whether each named application command is discoverable by name through the current command-resolution path and obtain embedded file-version metadata for the first resolved application where available. `DiscoverableByName = false` does not prove that the software is absent from the device; it means only that the named application was not resolved through the current command path. The executable path is used locally for metadata lookup but is not emitted. The executable itself is not launched. A null version remains `UNKNOWN`; no alternative version command may be run under this plan. Additional installations outside the first command-resolution result are not inventoried.

### 7.3 Selected operating-system metadata

```powershell
Get-CimInstance -ClassName Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture
```

Purpose: report selected OS identity/version/build/architecture properties. No computer name, user name, or domain is requested.

### 7.4 Selected device and processor-capacity metadata

```powershell
Get-CimInstance -ClassName Win32_ComputerSystem |
    Select-Object Manufacturer, Model, SystemType, TotalPhysicalMemory

Get-CimInstance -ClassName Win32_Processor |
    Select-Object Architecture, NumberOfCores, NumberOfLogicalProcessors
```

Purpose: compare the current device/platform class and high-level capacity with the historical context. No serial number, UUID, host name, or processor serial identifier is requested.

### 7.5 Command handling

- Run only these blocks, in this order, in the intended non-elevated PowerShell session.
- Do not wrap the commands in a script file; do not save output automatically.
- If an individual command is unavailable or fails, record `UNAVAILABLE` or `ERROR` and do not install, repair, or substitute anything.
- Do not run `--version`, `-version`, `version`, or help flags against the discovered applications.
- Do not add `Get-Module -ListAvailable`, full software inventories, environment-variable enumeration, file searches, ACL queries, or feature/network inspection.

## 8. Output and Evidence Handling

The operator should review output locally before sharing it. The shared evidence should contain only:

- assessment label and observation date/time/timezone;
- PowerShell version/edition/platform;
- each named command's `DiscoverableByName` state and file-version value or `UNKNOWN`;
- selected OS and hardware properties from §7.3–§7.4;
- the fact that the session was non-elevated, as operator attestation; and
- any command error or redaction note.

Remove or withhold any unexpected full path, machine/account identifier, personal data, or unrelated output. Do not transmit raw logs, complete environment dumps, credentials, or secret-bearing data. Keep the original local output only as long as necessary under the applicable TOS retention decision; this plan creates no new retention period.

## 9. Candidate Assessment Limits

The command-presence inventory is a discovery aid, not an E1 executor assessment. In particular:

- Python or PowerShell command discoverability proves only that a local execution substrate is resolvable by that name in the current command path.
- Docker, Podman, or WSL command presence does not prove that the corresponding service/runtime is enabled, configured, isolated, or suitable.
- File-version metadata may be absent or incomplete and must not be treated as a complete product version.
- A candidate-specific workflow must still be identified through approved documentation or a separately authorized, narrowly scoped artifact review.
- All 16 E1-CAP requirements must be mapped using the accepted Feasibility Plan. Behavioral capabilities remain unverified until the separate synthetic test stage.

If no existing A1-specific workflow or bounded capability is identified, do not label a generic shell/runtime as an E1 candidate. Record `INSUFFICIENT EVIDENCE` or `IDENTIFIED — UNASSESSED` as appropriate and stop candidate discovery unless a new, separately approved scope is justified.

## 10. Environment Assessment Limits

This collection can refresh only the selected OS/platform and resource metadata. It cannot establish a secure test workspace, input immutability, output confinement, independent execution identity, secrets exclusion, or offline enforcement.

The following environment conclusions must remain unchanged unless supported by separate relevant evidence:

| Requirement | Default result after this collection |
|---|---|
| Bounded fixture/input workspace | NOT EVIDENCED |
| Separate and enforced output boundary | NOT EVIDENCED |
| Source/Registry/Knowledge Base/repository separation | NOT EVIDENCED |
| Effective access-control boundary | NOT EVIDENCED |
| Secrets exclusion | NOT ESTABLISHED |
| Offline / OS-level egress denial | NOT ESTABLISHED |
| Evidence preservation and cleanup separation | NOT EVIDENCED |
| Suitability for SYN-A1-01 through SYN-A1-15 | NOT ESTABLISHED |

No result may be upgraded merely because the host is local, a tool is installed, a folder exists, or no network request is made during collection.

## 11. Stop Conditions

Stop immediately and do not expand scope if:

- the device is not the intended primary Windows ARM64 host;
- an elevated session or privilege change appears necessary;
- any command attempts to launch one of the discovered applications;
- a command triggers network activity or requests network access;
- unexpected personal, account, path, credential, or secret material appears;
- the requested metadata is unavailable without a prohibited action;
- any command would require installation, configuration, repair, or host/runtime change; or
- the operator is uncertain whether an action is within the exact allowlist.

Record the stop reason as `BLOCKED` or `INSUFFICIENT EVIDENCE`; do not improvise a workaround.

## 12. Decisions Reserved for Human Authority

The following decisions remain separate and are not made by this plan:

1. Acceptance/publication of this plan.
2. Explicit authorization to execute the exact command allowlist in §7 on the exact target device.
3. Acceptance of the sanitized collection results and candidate/environment findings.
4. Any additional artifact inspection or evidence collection beyond §7.
5. Selection or assignment of an E1 executor.
6. Approval to create synthetic fixtures or execute SYN-A1-01 through SYN-A1-15.
7. Actual A1 executor preflight or A1 execution.
8. Any runtime, host, filesystem, identity, permission, or network change.
9. Production Authorization.

Acceptance of this document must not be interpreted as authorization for item 2 or any later item.

## 13. Required Final Assessment Outputs

After and only after the exact command set is separately authorized and performed, the assessment report should provide:

- Candidate Inventory Register with evidence class, exact observed properties, and limitations.
- Candidate Capability Matrix covering E1-CAP-01 through E1-CAP-16.
- Environment Evidence Matrix preserving all `NOT EVIDENCED` and `NOT ESTABLISHED` states.
- Gap/Risk/Cost Register with the least costly safe resolution for each material gap.
- Separate candidate and environment recommendations.
- A CP-02 recommendation only if evidence supports it; otherwise `NO-GO`, `BLOCKED`, or `INSUFFICIENT EVIDENCE`.

No test may begin merely because this assessment report recommends further consideration.

## 14. Recommendation to Human Authority

**Recommended decision:** Accept this plan as the proposed boundary for a limited read-only metadata collection, then decide separately whether to authorize the exact commands in §7.

**Current execution state:** NOT AUTHORIZED. No command from §7 has been run in preparation of this document.

**Expected decision value:** Refresh a small set of current tool and platform facts and determine whether a more specific candidate review is warranted.

**Expected residual uncertainty:** Environment isolation, secrets exclusion, workspace boundaries, and offline enforcement remain unproven and are expected to remain `NOT ESTABLISHED` unless supported by separate existing evidence.

## 15. References and Baseline Integrity

The following accepted documents define the limits and criteria used by this plan:

| Reference | Document ID | Version | Verified Git Blob SHA |
|---|---|---:|---|
| UC-01 Single-Source-Unit Use Case Definition | TOS-INTSEC-UC01-DEF-001 | 1.0 | `8a7483a4ab76ad99628e9085a2e66f42b8e47d5b` |
| A1 Source Readiness Task Package | TOS-INTSEC-UC01-A1-PKG-001 | 1.0 | `5c0cdbb0237eb80d5eb58a9d5430b3e95f51ab64` |
| A1 Executor Method & Readiness Assessment | TOS-INTSEC-UC01-A1-EXR-001 | 1.0 | `b45515e65cbc9a2ec53a455a9e3a39c797a5343b` |
| Local A1 Structured Executor Feasibility Plan | TOS-INTSEC-UC01-A1-FP-001 | 1.0 | `4932a78197062241f065330a6b7eab9249967c44` |
| Synthetic E1 Feasibility Test Plan | TOS-INTSEC-UC01-A1-STP-001 | 1.0 | `9e2dd2673f5e6cd74e715ddf0453748ccd07fce8` |
| Read-only Candidate and Environment Assessment Procedure | TOS-INTSEC-UC01-A1-ROA-001 | 1.0 | `3d9c10cdba41ad620dcad96cb25f150f062cbc0a` |

The SHA values above are baseline references supplied by the verified project workflow; they are not a substitute for re-fetching source files if a future controlled baseline reconciliation is required.

## 16. Document Control and Version Record

| Field | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-RCP-001 |
| Version | 1.0 |
| Document Status | FINAL — READY FOR PUBLICATION; PENDING HUMAN AUTHORITY ACCEPTANCE |
| Scope | Justification and proposed exact scope for limited live read-only metadata collection |
| Execution Authorization | NOT GRANTED |
| Synthetic Test Execution Authorization | NOT GRANTED |
| Actual A1 Execution Authorization | NOT GRANTED |
| Production Authorization | NOT GRANTED |
| Change Summary | Initial plan defining the necessity, risks, target boundary, exact proposed command allowlist, data handling, and separate authorization gates for a limited read-only collection. |

---

**End of Document**
