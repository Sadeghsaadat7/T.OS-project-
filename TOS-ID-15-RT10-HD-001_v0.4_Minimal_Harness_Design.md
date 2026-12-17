**Document ID:** TOS-ID-15-RT10-HD-001
**Version:** 0.4
**Status:** ACCEPTED — DESIGN BASELINE ONLY — NOT PUBLISHED
**Project / Workstream:** TOS — ID-15 / RT-10 / Gate 12
**Prepared:** 2026-12-17
**Prepared by:** GPT — Project Designer / System Architect
**Canonical publication:** GitHub `main`; published file path recorded in §20
**Implementation / execution:** NOT AUTHORIZED

## 1. Purpose and revision provenance

This document defines the minimum proposed Harness architecture and design controls for the separately authorized RT-10 Windows OS Identity Enforcement test. It is a design artifact only. It does not prove host feasibility, establish technical readiness, authorize implementation, authorize a test run, or change any Windows state.

**Revision provenance:** v0.3 was prepared before the complete v0.2 source had been recovered and was therefore a controlled, source-reconciled rewrite rather than a line-by-line revision. The complete v0.2 source was subsequently recovered and durably registered at [TOS-ID-15-RT10-HD-001 v0.2 — Minimal Harness Design](https://app.notion.com/p/4391bbfad5e8817ca6e3d1420cde6d7f). The section-by-section comparison and identified reconciliation gaps were recorded in v0.3 §1.2. This v0.4 is a bounded documentary revision of v0.3, using the recovered v0.2 text as the source for the six explicitly identified reconciliation items and preserving the controlling requirements in RT-10 v0.5 and ID-15N v1.0. It does not retroactively change how v0.3 was originally prepared.

### 1.1 Controlling baseline

- Repository: `Sadeghsaadat7/T.OS-project-`, branch `main`.
- Current main HEAD verified for this draft: `749fe22551107d636469b4f9fc0c9011bff8629b`.
- RT-10: `TOS_RT-10_Windows_OS_Identity_Enforcement_Test_Specification_v0.5.md`, blob `a716a8c1764d970512a85f6cdf6557b95a450dd4`.
- ID-15N: `TOS_ID-15N_Minimum_Runtime_Isolation_Test_Plan_v1.0_FINAL.md`, blob `e457ba34a7d556526e495f2534dff6d874860f58`.
- RT-10 v0.5 and ID-15N v1.0 remain the controlling accepted documents. This draft does not amend or supersede either.
- The Notion ID-15 checkpoint still contains the older `2a12cfa...` repository baseline and an earlier next-action description. The current GitHub baseline above was independently fetched. This draft does not silently rewrite the historical checkpoint facts.

### 1.2 v0.4 bounded documentary changes

This revision addresses the six reconciliation findings identified by the comparison of the recovered v0.2 source with v0.3:

1. Restores the exact required token information classes and supporting fields from v0.2 §7.3, including explicit NOT VERIFIABLE handling.
2. Preserves distinct `LAUNCH_RESULT`, `IDENTITY_VERDICT`, and `LIFECYCLE_RESULT` fields alongside the v0.3 per-process/pair identity model and separate `cleanup_status`; their meanings and value sets are not collapsed.
3. Restores the explicit `WaitForSingleObject` return-state interpretation and the warning that exit code 259 alone does not establish that a process remains active.
4. Defines the maximum Payload lifetime, inspection deadline, watchdog deadline, and required safety-margin relationship as separately specified, bounded deadlines. Numeric values remain unselected.
5. Names the target Window Station `WinSta0` and desktop `Default` explicitly as objects whose account-specific effective access must be verified; their accessibility is not assumed.
6. Removes any implication that ACL configuration is generally permitted. Any ACL operation requires a separate, exact Human Authority authorization identifying the object/path, access mask, and operation. No ACL change is authorized by this document, and a desktop/window-station ACL workaround remains prohibited.

No other architectural expansion is intended by this version. The Provisioner/Launcher/Inspector/Payload/Watchdog roles, credential-transfer candidate, access-right map, resource ledger, evidence structure, gate matrix, stop conditions, and authorization boundaries from v0.3 are retained unless explicitly clarified below.

## 2. Scope and governing constraints

The Harness is intended to support only the bounded RT-10 objective: provision two disposable standard local Windows accounts, launch one harmless bounded process under each, independently inspect each process's primary token, compare the intended account SIDs with the observed token SIDs, and preserve attributable evidence.

The design must preserve all RT-10 v0.5 and ID-15N v1.0 requirements, including:

- Two distinct disposable local accounts and two independently inspected process instances.
- Standard, non-elevated test processes. Elevated authority is confined to separately authorized provisioning, evidence inspection, and cleanup operations. Any ACL operation is excluded unless a separate Human Authority authorization identifies the exact object/path, access mask, and operation; no ACL change is authorized by this document. Desktop/window-station ACL workarounds remain prohibited.
- `CreateProcessWithLogonW` with non-NULL fully qualified `lpApplicationName`, explicit accessible `lpCurrentDirectory`, no `LOGON_NETCREDENTIALS_ONLY`, and `LOGON_WITH_PROFILE` only with documented justification.
- Retention of the original process handle; PID is correlation data only, never the sole process identity.
- OS-backed primary-token inspection, required token fields, pair-level distinct-SID comparison, and strict PASS / FAIL / INCONCLUSIVE / NOT EXECUTED classification.
- No `SeDebugPrivilege`, PID-only reopening, unreviewed fallback, or desktop/window-station ACL workaround.
- A persisted resource ledger initialized as the first state-changing operation after explicit authorization.
- Independent cleanup status, residual-state verification, and evidence preservation.
- Separate Human Authority authorization for implementation and for each applicable state-changing execution operation.

This design does not authorize RT-11, Production, Agent execution, service/policy changes, account creation, process launch, ACL changes, or any other host modification.

## 3. Proposed component architecture

The minimum logical architecture contains four operational roles and one bounded recovery role. Roles may be implemented in fewer binaries only if process and privilege boundaries remain explicit and independently reviewable.

### 3.1 Provisioner — elevated, state-changing role

Responsibilities:

- Perform only the separately authorized account-provisioning and cleanup operations.
- Generate disposable-account passwords using a cryptographically secure source such as `BCryptGenRandom`, with exact parameters and error handling defined in the execution package.
- Act as the credential producer.
- Create and own the proposed one-shot credential-transfer endpoint if the named-pipe candidate is retained.
- Maintain the resource ledger's intent/outcome records for every applicable state-changing operation.
- Record account names, SIDs, account parameters, group membership, and cleanup outcomes.
- Never launch the test workload under an elevated token.

The Provisioner must not change password policy, user-right assignments, service configuration, group policy, unrelated accounts, or unrelated ACLs.

### 3.2 Launcher — non-elevated process and handle owner

Responsibilities:

- Run with a standard, non-elevated token.
- Receive the disposable credentials through the separately reviewed handoff mechanism.
- Call `CreateProcessWithLogonW` using the exact approved parameters.
- Retain the original `PROCESS_INFORMATION.hProcess` and `hThread` handles returned for each launch.
- Bind all process-instance evidence to the retained `hProcess`, creation time, executable path/hash, intended identity, and Run-ID ledger.
- Own the inspection window and process-state checks.
- Never elevate itself, enable additional privileges, or use PID-only reopening.

### 3.3 Inspector — preferred in-process Launcher role

The preferred design places the Inspector within the Launcher process so it can use the original retained process handle without a cross-process handle-transfer mechanism.

The Inspector must:

- Call `OpenProcessToken` against the retained process handle.
- Request only the token access required for the approved queries, with the exact mask documented in the execution package.
- Collect the required RT-10 token fields and supporting fields where available.
- Cross-check `TokenUser` SID against the intended account SID from the resource ledger and post-provisioning account record.
- Record raw API results and parsed interpretation separately.
- Close token handles after capture.

A cross-account access denial is a possible technical result, not an identity mismatch. If the required inspection cannot be completed within the approved privilege boundary, classify the affected process INCONCLUSIVE.

A separate elevated Inspector is not part of this preferred design. It may be considered only through a separately documented and independently reviewed `DuplicateHandle` design. No such fallback is currently approved.

### 3.4 Test Payload — standard, non-elevated, deterministic

The Payload is the same approved harmless console-subsystem executable for both accounts. It must:

- Perform no network communication.
- Access no personal folders, credentials, TOS files, or unrelated system locations.
- Make no system or project configuration changes.
- Create no persistence.
- Perform no privilege changes or impersonation.
- Remain alive only for the bounded inspection interval.
- Exit automatically on its own deadline, independently of the Launcher.

A console-subsystem executable is a design candidate, not a host-verified launch result. The exact executable subsystem, ARM64 compatibility, file hash, and launch viability remain to be established in the execution package.

### 3.5 Independent watchdog / recovery role

RT-10 requires bounded watchdog behavior and a Launcher-crash recovery path. The watchdog must not depend on the Launcher remaining alive. Its exact mechanism, process ownership, authority, interval, and recovery procedure are not yet selected.

The design requirement is:

- The Payload's own bounded self-exit is independent of the Launcher.
- The watchdog is the first external bounded fallback for Launcher/supervisor failure, consistent with RT-10 §13.2.
- Recovery uses the persisted process ledger, including PID and process creation time. PID alone is insufficient.
- The watchdog does not inspect or reinterpret identity and does not gain broad privileges.
- If the process cannot be safely confirmed stopped within the approved boundary, report the residual state and stop. No `SeDebugPrivilege`, PID-only reopening, or unapproved privilege escalation is allowed.

The watchdog mechanism is an OPEN design item until its exact implementation and failure behavior are independently reviewed.

## 4. Privilege and trust boundaries

| Role / operation | Intended context | Allowed scope | Explicit exclusions |
| --- | --- | --- | --- |
| Provisioner | Elevated, only under separate authorization | Disposable-account create/remove; approved credential generation and transfer; ledger/evidence operations expressly authorized | No test workload launch; no policy, service, group-policy, or unrelated account changes |
| Launcher | Standard, non-elevated | Credential receipt; `CreateProcessWithLogonW`; retained-handle process-state and identity inspection | No self-elevation, privilege enabling, PID-only reopen, or unreviewed fallback |
| Inspector | In-process within Launcher, preferred | Primary-token query on the retained process handle | No `SeDebugPrivilege`; no unapproved elevated Inspector |
| Payload | Standard, non-elevated | Bounded harmless lifetime only | No network, personal/TOS access, persistence, configuration change, privilege change, or impersonation |
| Watchdog | Exact context not yet selected | Bounded recovery only, after separate review and authorization | No broad process access, identity inspection, privilege escalation, or unrelated process control |
| Credential pipe endpoint | Created by elevated Provisioner; Launcher is client | One-run, local, one-way transfer candidate | Provisioner must not connect to or trust a pipe endpoint created by the less-trusted Launcher |
| Resource ledger / evidence | Verified pre-existing authorized evidence parent | Run-specific intent/outcome and evidence records | No secrets; no storage only inside disposable profile or removable test root |

The exact privilege boundary table for the selected host and implementation remains OPEN under RT-10 §17.2 item 1.

## 5. Credential producer, consumer, and handoff candidate

### 5.1 Named roles and trust direction

- **Credential producer:** Provisioner, operating in the separately authorized elevated provisioning context.
- **Credential consumer:** Launcher, operating with a standard, non-elevated token.
- **Candidate transport:** a local one-shot named pipe.
- **Trust direction:** the elevated Provisioner creates and owns the named-pipe server endpoint before accepting a connection. The non-elevated Launcher connects as the client. The elevated Provisioner must never connect to or trust an endpoint created by the Launcher.

This defines the proposed direction only. It does not establish that a named pipe is secure or feasible in the target configuration.

### 5.2 Required protocol properties before approval

An independently reviewed handoff design must specify:

- Exact pipe creation API, flags, name construction, local-only enforcement, and first-instance behavior.
- Exact DACL and the principal(s) permitted to connect; no broad default ACL.
- How the Provisioner authenticates the connecting Launcher and verifies the expected client process/token.
- How the Launcher authenticates that it is connected to the Provisioner's intended server endpoint.
- Whether client impersonation is used; if so, exact API, impersonation level, token checks, and immediate reversion behavior.
- One-shot message framing, maximum message size, versioning, error handling, replay prevention, and connection closure.
- Credential lifetime in both components and the exact point at which each mutable buffer is zeroed.
- Behavior for timeout, partial transfer, wrong client, wrong server, pipe collision, disconnect, account-provisioning failure, and Launcher startup failure.
- Evidence proving the pipe operation and closure without recording credential values.
- The pipe creation operation's place in the Privilege Boundary Table and resource ledger.

### 5.3 Credential memory and failure behavior

Password material must be generated using a cryptographically secure generator such as `BCryptGenRandom`, with exact parameters and errors specified. Passwords must be held only in explicitly zeroable mutable buffers supported by the selected language/runtime. Immutable managed strings must not hold password material.

The Provisioner must zero its source buffer after transfer or failure. The Launcher must zero its received buffer immediately after the launch API has consumed it or when launch fails. The implementation must document copy ownership and cleanup.

Passwords must never appear in command-line arguments, command history, scripts, logs, screenshots, evidence, ordinary diagnostics, or persistent files.

Application-buffer zeroing does not prove erasure of OS/API copies, process memory, LSASS / Secondary Logon memory, pagefile, hibernation data, or crash dumps. This residual exposure must be acknowledged in the final report.

**Status:** OPEN — named producer/consumer and pipe trust direction are defined at design level; the protocol, exact ACL, client/server authentication, language/runtime, zeroization proof, and independent review are incomplete. RT-10 §6.4 and §17.2 item 4 remain blockers.

## 6. Launch contract

The only proposed launch mechanism is `CreateProcessWithLogonW`, subject to exact target-host and implementation verification.

The execution package must define every API parameter, structure, flag, buffer lifetime, error path, environment policy, startup information, executable path, and working directory. At minimum:

- `lpApplicationName` must be non-NULL and fully qualified.
- `lpCurrentDirectory` must be explicit and accessible to the target account.
- `LOGON_NETCREDENTIALS_ONLY` is prohibited.
- `LOGON_WITH_PROFILE` may be used only with a documented justification; otherwise it is not requested.
- Selected logon flags and rationale must be recorded.
- “Log on locally” and relevant host policy prerequisites must be checked during read-only preflight.
- Exact logon type and host-specific policy interaction must be verified; no undocumented assumption is permitted.
- No unreviewed fallback API or launch mechanism is permitted.
- The environment-block policy and `STARTUPINFO` / desktop behavior must be explicitly specified and reviewed. No assumption about inherited desktop access is a host proof.

Launch evidence must include the API result/error, intended account, PID, process creation time, executable path, pre-run hash, original handle ownership, and inspection interval.

## 7. Process-instance binding, access rights, and handle lifecycle

### 7.1 Authoritative process reference

The original `hProcess` returned by the launch API is the authoritative reference to the process instance. PID is correlation data only. Do not use `OpenProcess` by PID to replace or re-identify a process for normal inspection.

Record PID, process creation time, executable path, pre-run and post-run cryptographic hashes, launch result, intended identity, handle owner, and inspection timestamps.

### 7.2 Operation-to-access-right map

The implementation package must verify each API contract against the selected Windows version and the actual handle returned by `CreateProcessWithLogonW`. The following is the design-level access-right map; it is not a claim that host feasibility has been proven.

| Operation | API | Documented access requirement / design treatment |
| --- | --- | --- |
| Wait for process state | `WaitForSingleObject(hProcess, 0)` | `SYNCHRONIZE` on the process handle |
| Read process creation time | `GetProcessTimes` | `PROCESS_QUERY_INFORMATION` or `PROCESS_QUERY_LIMITED_INFORMATION` |
| Read executable image path | `QueryFullProcessImageNameW` | `PROCESS_QUERY_LIMITED_INFORMATION` or documented compatible query right |
| Open primary process token | `OpenProcessToken` | Process handle requires `PROCESS_QUERY_LIMITED_INFORMATION`; token desired-access mask must be separately justified |
| Supplemental exit code | `GetExitCodeProcess` | `PROCESS_QUERY_LIMITED_INFORMATION` or documented compatible query right |
| Force termination, only if approved and available | `TerminateProcess` | `PROCESS_TERMINATE`; must be explicitly included in the approved design and boundary |

The preferred design uses the original process handle and does not request new process handles. The implementation must not assume that a desired right is present merely because a handle exists. It must verify the `CreateProcessWithLogonW` handle contract and record any operation that cannot be completed.

Microsoft documents the process-object access requirements for these operations, including `SYNCHRONIZE`, query rights, and `PROCESS_TERMINATE`. These documented API requirements do not establish that the proposed cross-account launch/inspection path will succeed on the host.

### 7.3 Token handle and closure

The Inspector uses `OpenProcessToken` on the retained process handle. It requests only the access needed for `GetTokenInformation` (the execution package must state the exact token access mask, expected to be query-only if sufficient). Token handles are closed after evidence capture.

The Launcher retains the original process handle until token inspection and process-state checks finish. Thread, process, token, pipe, and any duplicated handles must have a named owner and closure point on success, error, timeout, crash, and shutdown paths.

### 7.4 DuplicateHandle status

`DuplicateHandle` is excluded from the preferred in-process Inspector architecture and is not an automatic fallback. If a later design requires a separate Inspector, it must specify source/target process contexts, both process handles' `PROCESS_DUP_HANDLE` rights, duplication direction, exact duplicated access mask, process-instance verification, ownership, transfer, and closure. The design must be independently reviewed and shown to remain inside ID-15N §7.2. Until then, no DuplicateHandle path is authorized.

## 8. Host feasibility and Window Station / Desktop boundary

### 8.1 Evidence classes

The design distinguishes three evidence classes:

1. **Documentary/design assessment before READY:** API requirements, known host configuration, previously collected evidence, and static design review. This can identify likely compatibility or blockers but cannot prove effective access for disposable accounts that do not yet exist.
2. **Read-only host preflight before state changes:** host servicing, policy, service, account prerequisites, and existing-path/security-descriptor facts within the authorized read-only scope. It must not create accounts, directories, files, pipes, or alter configuration.
3. **Post-provisioning, pre-launch effective-access verification:** after separately authorized state-changing setup has created the disposable accounts and staged the approved resources, capture effective access for each exact test account to the executable, working directory, evidence location, Window Station `WinSta0`, and desktop `Default` as applicable, before launching either test process. Verify the actual session/object mapping on the target host; these names identify the intended objects to assess and do not prove that either account can access them. This check may use read-only inspection APIs, but it occurs after state-changing activity and must not be described as a pre-READY or pre-execution read-only proof.

### 8.2 Current known evidence and limitation

Earlier target-account PowerShell, token/group, Window Station/Desktop DACL, and AccessCheck evidence is specific to the inspected account, token, session, object descriptors, and mappings. It does not prove the effective access of the future disposable accounts or the exact launch scenario.

The previous evidence and investigation must not be repeated without a defined missing fact and a new reason. The current project-level Gate 12 conclusion remains BLOCKED — NOT PROVEN.

### 8.3 Required stop rule

The execution sequence must include the RT-10 §9 step 8 effective-access capture and verification for both disposable accounts after provisioning and before process launch.

If either account cannot access the approved executable, working directory, evidence path, or required Window Station/Desktop objects within the approved boundary:

- Do not launch the affected process.
- Do not change any ACL or policy to force success.
- Preserve the evidence and ledger.
- Classify the overall RT-10 identity result INCONCLUSIVE if state-changing activity has occurred, unless a proven FAIL condition already exists.
- Perform only the separately authorized bounded cleanup.
- Return the blocker and evidence to the Human Authority.

A successful access check for the previously inspected account is not a substitute for this account-specific check.

### 8.4 Gate naming distinction

- **ID-15 project-level Gate 12** refers to the broader local runtime/identity feasibility readiness workstream; it remains BLOCKED — NOT PROVEN.
- **RT-10 §17.2 item 12** is the specific pre-execution gate for executable subsystem and launch viability without unauthorized desktop/window-station ACL changes. It also remains OPEN.

These labels must not be conflated in status reports.

## 9. Payload lifetime, watchdog, and crash recovery

The execution package must define four separate time points/deadlines for each launched process. No numeric value is selected in this design draft.

- **T0 — successful process creation:** the timestamp associated with the process instance created by the successful launch call, bound to the retained original process handle and process creation time.
- **Maximum Payload lifetime (****`D_payload`****):** the maximum permitted interval from T0 until the Payload's independent self-exit deadline. The Payload must exit by this deadline even if the Launcher or watchdog fails.
- **Inspection deadline (****`D_inspect`****):** the latest permitted time after T0 by which all required process-state and token inspection must be completed.
- **Watchdog deadline (****`D_watchdog`****):** the latest permitted time after T0 for the independent watchdog to complete its bounded recovery action or report the residual state.

The execution package must select and justify numeric values and enforce the following relationship:

`0 < D_inspect < D_watchdog <= D_payload`

The interval between `D_inspect` and `D_watchdog` is the documented safety margin. Any different relationship requires an explicit rationale, independent review, and Human Authority approval before implementation authorization. No unbounded waiting is permitted.

### 9.1 Required process-state checks

Use `WaitForSingleObject(hProcess, 0)` against the retained original process handle. Interpret its result as follows:

- `WAIT_TIMEOUT`: the process object is not signaled; this indicates that the process has not been observed as exited at the time of the check. It does not replace the remaining identity or lifecycle evidence.
- `WAIT_OBJECT_0`: the process object is signaled; the process has exited.
- `WAIT_FAILED` or any other unexpected result: process-state inspection error. Capture the applicable error immediately, preserve the raw result, and classify the lifecycle evidence as INCONCLUSIVE unless another proven failure condition controls.

`GetExitCodeProcess` is supplemental evidence only. Exit code `259` (`STILL_ACTIVE`) by itself must never be interpreted as proof that the process is still running; correlate it with the retained-handle wait result and the process-instance evidence.

### 9.2 Bounded lifecycle and recovery behavior

- The Payload has an independent self-exit deadline that does not depend on Launcher cleanup.
- The watchdog is the first external bounded fallback for Launcher/supervisor failure, consistent with RT-10 §13.2.
- The process ledger is persisted before launch and binds Run ID, PID, process creation time, executable path/hash, intended account, and handle ownership.
- Recovery verifies the intended process instance using both PID and process creation time. PID alone is insufficient.
- The watchdog's process-query and termination rights, ownership, exact API calls, interval, deadline, and error handling must be specified and independently reviewed.
- If termination is unavailable or not authorized, the independent Payload self-exit remains the bounded fallback; the report must state that limitation explicitly.
- If the process remains active beyond the approved watchdog deadline, stop and report the residual state. Do not use `SeDebugPrivilege`, PID-only reopening, or an unapproved privilege fallback.
- A process that exits before required inspection, fails initialization, or cannot be proven active at the required inspection point is INCONCLUSIVE for lifecycle purposes, unless a proven failure condition requires FAILED.
- No automatic retry or API fallback is permitted.

### 9.3 Lifecycle outcome

Record `LIFECYCLE_RESULT` independently from `LAUNCH_RESULT`, `IDENTITY_VERDICT`, and `cleanup_status`:

- `CLEAN`: the process lifecycle met its approved bounded timing and exit requirements; process state was established through the retained handle; required process/thread/token/pipe handle closure was completed and evidenced.
- `FAILED`: a defined lifecycle failure is proven, such as an exceeded mandatory deadline, failed required termination, or a required process/handle lifecycle condition that was not met.
- `INCONCLUSIVE`: required lifecycle evidence is missing, invalid, ambiguous, or cannot establish CLEAN or FAILED.
- `NOT STARTED`: no process lifecycle began because launch was not attempted or did not create a process.

Resource cleanup beyond the process/handle lifecycle (including account, profile, test-root, evidence, and any separately authorized ACL restoration) is reported separately as `cleanup_status` under §12.5.

**Status:** OPEN — bounded self-exit, ledger-bound recovery, and the deadline relationships are specified at design level; numeric timeouts, watchdog mechanism, process-rights feasibility, crash-path behavior, and independent review remain incomplete.

## 10. Resource ledger and execution sequence

### 10.1 Resource ledger

The resource ledger is the authoritative record for resources created or modified by the current Run ID and for interrupted-run recovery.

- It must be stored in a verified, pre-existing, authorized evidence parent outside disposable profiles, the removable test root, and the TOS repository/workspace.
- After explicit Human Authority authorization, ledger initialization is the first state-changing operation.
- The initial entry identifies the Run ID, authorization reference, exact ledger path, and ledger-initialization operation/outcome.
- Before every later state-changing operation, persist an intent entry; immediately afterward, persist its outcome.
- Entries identify resource type, exact path/account/SID/process/handle, parent/dependency, timestamp, result, actual identifier/creation time, evidence reference, cleanup action, and cleanup verification.
- Planned, created, failed, and uncertain resources must remain distinguishable.
- If ledger writing or integrity fails, stop before any further state-changing operation.

Pipe creation, evidence-subdirectory creation, test-root creation, executable staging, any separately authorized ACL operation (if one is ever authorized), account provisioning, process launch, and cleanup must each be represented where applicable in the ledger and privilege boundary.

### 10.2 Sequence

1. Define Run ID and complete read-only preflight without creating or modifying files/directories or host objects.
2. Assess the known ID-15N §2 servicing caveat and obtain Human Authority disposition before READY.
3. Complete independent review of the privilege boundary, API parameters, handoff, Inspector, watchdog, paths, evidence, and cleanup design.
4. Obtain separate explicit Human Authority authorization listing each applicable state-changing operation.
5. Initialize and verify the resource ledger as the first state-changing operation.
6. Create the Run-ID evidence subdirectory only after its ledger intent is durable and only under its separate authorization.
7. Commit previously collected preflight outputs to the evidence subdirectory; record the write outcome.
8. Create the dedicated test root and stage the approved executable and synthetic files. Do not change ACLs unless a separate Human Authority authorization identifies the exact object/path, access mask, and operation; no such ACL authorization is granted by this design. Capture the required initial and post-setup descriptors/effective-access evidence without treating evidence collection as permission to modify an ACL.
9. Provision both disposable standard accounts, recording intent/outcome for each account operation.
10. Verify account names, SIDs, parameters, local group membership, and required logon prerequisites.
11. Perform the post-provisioning, pre-launch effective-access checks for each account, including executable, working directory, evidence location, Window Station, and Desktop as applicable.
12. If the checks meet the approved design, launch Account A's process through the non-elevated Launcher and record the original handles.
13. Inspect Account A's primary token and process state using the retained handle.
14. Launch Account B's process using the same approved design and record the original handles.
15. Inspect Account B's primary token and process state using the retained handle.
16. Perform the mandatory pair-level distinct-SID comparison and classify the result.
17. Stop on any specified stop condition.
18. Stop remaining processes using only the approved bounded lifecycle path; verify exit through retained handles where available.
19. Close all process, thread, token, pipe, and duplicated handles and record closure.
20. Complete account/profile/test-root/ACL cleanup and residual-state verification from the resource ledger.
21. Preserve raw evidence and submit the complete package for independent review and Human Authority disposition.

No command, code, API call, account creation, process launch, directory creation, ACL operation, or cleanup action is authorized by this design document.

## 11. Evidence package

RT-10 §12 is the mandatory baseline. The execution package must include at least:

- Run ID, test ID, date/time with offset, operator, host identity, Windows version/build/architecture.
- Exact RT-10 and ID-15N versions, repository paths, Git blob identities, and cryptographic file hashes captured for the run.
- Execution package and Harness version/hash; executable path, subsystem, pre-run and post-run hashes.
- Authorization record, exact scope, each state-changing operation, and approved privilege contexts.
- Read-only preflight outputs and servicing/pending-restart assessment, including the ID-15N §2 `InstallPending` .NET rollup caveat and Human Authority disposition.
- Evidence-parent path, Run-ID subdirectory, access-control evidence, and initial/post-setup ACL/security descriptors for relevant paths.
- Resource ledger, including its authorization, initialization, every intent/outcome, and recovery/cleanup entries.
- Account names, SIDs, account parameters, group memberships, and account-name/SID cross-checks.
- Password policy, “Log on locally” user-right, Secondary Logon preflight, and relevant policy results.
- Post-provisioning effective-access results for both accounts, including the exact object/path and access mask assessed; identify Window Station `WinSta0` and desktop `Default` where applicable, and record the actual session/object mapping.
- Launch API parameters/flags (excluding credentials), result/error, PID, creation time, executable path/hash, original process/thread handle ownership, and inspection interval.
- Process state, token-query raw outputs, parsed required token fields, supporting fields, and any NOT VERIFIABLE reasons.
- Required token information classes: `TokenUser`, `TokenGroups`, `TokenPrivileges`, `TokenType`, `TokenIntegrityLevel`, `TokenElevation`, and `TokenElevationType`.
- Supporting token information classes, where obtainable: `TokenSessionId`, `AuthenticationId`, `TokenId`, `TokenIsRestricted`, and `TokenIsAppContainer`. Record each supporting field as NOT VERIFIABLE with its specific reason if it cannot be obtained within the approved boundary; do not silently omit it.
- Any independently approved DuplicateHandle evidence, or explicit statement that it was not used.
- Watchdog/self-exit configuration, observed lifecycle results, termination attempts, and crash-recovery evidence if applicable.
- Handle closure results, stop-condition records, per-process outcomes, overall identity result, and separate `cleanup_status`.
- Profile mapping, logon-session verification or NOT VERIFIABLE disposition, cleanup evidence, residual-state disposition, independent-review findings, and Human Authority decision.
- Limitations and residual credential-exposure statement.

Preserve raw outputs unchanged alongside parsed summaries. Derived interpretation must be stored separately. Never include passwords or other credential material. Any field unavailable within the approved boundary must be recorded as NOT VERIFIABLE with its reason and required disposition; it must not be silently omitted.

## 12. Result classification

The result model preserves four independent dimensions: launch, identity, process lifecycle, and resource cleanup. They must be recorded separately; no one field substitutes for another.

### 12.1 Per-process launch result — `LAUNCH_RESULT`

Record exactly one launch outcome for each intended process:

- `SUCCESS`: the launch API returned success and the original process handle and process-instance binding were captured.
- `FAILED`: the launch API was attempted and returned a proven failure.
- `INCONCLUSIVE`: the launch result or process-instance binding is ambiguous or required launch evidence is incomplete.
- `NOT EXECUTED`: launch was not attempted.

A successful launch does not establish the process identity verdict or lifecycle result.

### 12.2 Per-process identity verdict — `IDENTITY_VERDICT`

For each process that was successfully launched and inspected, record exactly one:

- `PASS`: required per-process evidence is complete; token SID matches the intended account SID; account and token meet the approved standard-user baseline; no unauthorized privileged group or privilege is present.
- `FAIL`: evidence proves unintended identity, unauthorized privileged-group membership, prohibited privilege, or another explicit failure condition in the approved baseline.
- `INCONCLUSIVE`: required evidence is missing, invalid, ambiguous, or insufficient to establish PASS or FAIL, or an unresolved baseline deviation prevents a defensible conclusion.
- `NOT EVALUATED`: no valid identity inspection could be performed because launch did not create a process or inspection was not started.

A proven unauthorized privilege or privileged-group membership must not be downgraded to INCONCLUSIVE because other evidence is incomplete.

### 12.3 Pair-level RT-10 identity verdict

The overall pair-level identity verdict receives exactly one outcome:

- **PASS:** both processes were launched and independently inspected; both per-process identity verdicts are PASS; their `TokenUser` SIDs are different; the post-inspection account SIDs are different; both token SIDs map to their intended accounts; and all required and supporting-field dispositions are complete.
- **FAIL:** the two process tokens have the same `TokenUser` SID; account records resolve to the same SID; either process has an unintended identity; or a proven unauthorized privileged-group membership/prohibited privilege is present.
- **INCONCLUSIVE:** any state-changing activity occurred but the complete two-account test was not completed; required evidence is unavailable or ambiguous; a baseline deviation remains unresolved; or execution stopped before a defensible PASS/FAIL conclusion, unless a proven FAIL condition already requires FAIL.
- **NOT EXECUTED:** no state-changing action for the Run ID occurred.

A one-account or one-process partial run cannot be reported as RT-10 PASS. If only one account is provisioned, only one process is launched, or inspection of either process is incomplete after state-changing activity, the overall result is INCONCLUSIVE unless a proven FAIL condition requires FAIL.

### 12.4 Process lifecycle result — `LIFECYCLE_RESULT`

Record the process lifecycle outcome separately for each process:

- `CLEAN`: bounded self-exit/watchdog requirements were met, process state was established through the retained original handle, and required process/thread/token/pipe handle closure was completed and evidenced.
- `FAILED`: a defined lifecycle failure is proven, including a mandatory deadline breach or a required process/handle lifecycle failure.
- `INCONCLUSIVE`: lifecycle evidence is missing, invalid, ambiguous, or insufficient to establish CLEAN or FAILED.
- `NOT STARTED`: no process lifecycle began because launch was not attempted or did not create a process.

The exact timing interpretation and process-state checks are defined in §9.

### 12.5 Resource cleanup status — `cleanup_status`

Every run records a separate resource-cleanup status:

- **COMPLETE:** all required processes are stopped; applicable handles are closed; run-created accounts and artifacts are removed or verified absent; account/profile/session handling is verified or formally dispositioned; test-root cleanup and any separately authorized ACL restoration are verified; residual-state evidence is preserved.
- **INCOMPLETE:** one or more cleanup actions failed, remain unverified, or require disposition.
- **NOT STARTED:** cleanup has not begun.
- **NOT APPLICABLE:** no state-changing action occurred and no test-created residual state exists.

A valid identity PASS with incomplete cleanup is reported as PASS / INCOMPLETE and is not accepted as completed work until residual state is verified or explicitly dispositioned by the Human Authority. Cleanup status never changes the identity verdict.

### 12.6 Repeat rule

One repeat may be considered only if the first capture was incomplete or technically invalid. A repeat is never pre-authorized and requires explicit Human Authority approval before it begins. A valid PASS must not be repeated to accumulate samples or improve confidence.

## 13. RT-10 §17.2 pre-execution gate matrix

All gate states below are design/readiness states, not test results. No gate is represented as passed by this draft.

| RT-10 §17.2 item | Required outcome | v0.4 disposition |
| --- | --- | --- |
| 1. Privilege Boundary Table | Exact host/implementation boundary | **OPEN** — roles and exclusions are defined; exact host/API rights table and authorization matrix are incomplete |
| 2. Host account/group/privilege/token baseline | Host-specific evidence | **OPEN** — no complete current baseline is established for the two future disposable accounts |
| 3. Password policy, Log on locally, Secondary Logon | Read-only preflight | **OPEN** — checks are listed; current host results and disposition are not established here |
| 4. Credential handoff | Concrete, independently reviewed design | **OPEN** — producer/consumer and pipe trust direction defined; protocol, DACL, authentication, failure path, zeroization proof, and independent review incomplete |
| 5. Inspection path / access-denied path | Documented and bounded; actual feasibility determined under authorization | **OPEN** — in-process Inspector selected as preferred; exact rights and cross-account feasibility remain unproven |
| 6. DuplicateHandle, if required | Feasible direction/access/ownership/closure and review | **CONDITIONALLY NOT REQUIRED** — excluded by preferred in-process Inspector; any separate Inspector proposal reopens this gate and requires independent review |
| 7. Runtime and buffer zeroization | Language/runtime selected; zeroization proof | **OPEN** — language/runtime not selected; ARM64 compatibility and memory-clearing design not proven |
| 8. Watchdog, timeout, crash recovery | Complete bounded behavior | **OPEN** — self-exit and ledger requirements defined; watchdog mechanism, numeric intervals, and crash path incomplete |
| 9. Paths, evidence parent, Run-ID directory, ACLs/effective access | Exact paths and verification plan | **OPEN** — path values, initial ACL capture, and exact effective-access method remain to be specified |
| 10. Account provisioning/cleanup APIs | Exact API levels, structures, parameters, flags, errors | **OPEN** — `NetUserAdd` / `NetUserDel` are candidates; exact supported workstation parameters and error handling not defined |
| 11. Resource ledger and recovery | Implemented/reviewed design; first state-changing operation | **OPEN** — required ledger semantics defined; exact durable format, integrity mechanism, and recovery implementation not defined |
| 12. Executable subsystem and launch viability | Feasible without unauthorized desktop/window-station ACL change | **OPEN** — console-subsystem is a candidate; account-dependent access must be verified after authorized provisioning and before launch |
| 13. Servicing/pending-restart assessment | Current assessment and Human Authority disposition | **OPEN** — ID-15N §2 records the .NET rollup package as `InstallPending`; current assessment and Human Authority disposition are not evidenced here |

**Gate 6 interpretation:** The current preferred architecture keeps inspection inside the Launcher and uses the original process handle. DuplicateHandle is not a fallback. If this architecture cannot work within the approved boundary, stop and return to Human Authority rather than silently switching designs.

**Gate 12 sequencing interpretation:** Static/design evidence before READY can assess likely viability but cannot prove effective access for disposable accounts that do not yet exist. The actual per-account effective-access verification belongs after separately authorized provisioning and before launch. A failure at that point occurs after state-changing activity and must be classified under §12.2, followed by authorized cleanup.

## 14. Review-finding disposition from the v0.2 independent review

| Finding | v0.4 treatment | Remaining status |
| --- | --- | --- |
| A. Provisioning component omitted | Adds Provisioner role, account API responsibilities, ledger/cleanup scope, credential producer/consumer, and pipe trust direction | Design treatment added; exact implementation/API and independent handoff review remain OPEN |
| B. Account-dependent feasibility | Separates documentary, read-only preflight, and post-provisioning/pre-launch effective-access evidence; defines stop and INCONCLUSIVE rule | Sequencing clarified; host feasibility remains NOT PROVEN |
| C. Lifecycle / handle rights | Adds API-to-access-right map, independent Payload self-exit, watchdog role, persisted process ledger recovery, and no-fallback boundary | Rights and recovery mechanism require implementation-specific verification and independent review |
| D. Result classification | Aligns per-process and pair-level PASS/FAIL/INCONCLUSIVE/NOT EXECUTED; includes partial-run rule and separate cleanup\_status | Design classification aligned to RT-10; execution evidence does not exist |
| E. Evidence model | Declares RT-10 §12 baseline and adds pre/post executable hashes, resource ledger, ACL/effective-access, account/preflight, servicing disposition, raw output, logon-session NOT VERIFIABLE, review and cleanup evidence | Evidence requirements specified; no evidence package has been generated |

These dispositions mean the draft text addresses the documentary review findings. They do not mean the associated technical gates are closed or that Claude has independently reviewed v0.4.

## 15. Servicing and host-specific caveats

ID-15N §2 records the Surface Pro X as Windows 11 Pro ARM64 and records unresolved servicing state: DISM reported the component store repairable and the .NET rollup package `Package_for_DotNetRollup_481~31bf3856ad364e35~arm64~~10.0.10009.1` as `InstallPending` in the latest supplied output. No causal link to Sandbox or Hyper-V was established.

This draft does not infer that servicing state has changed, does not claim a restart is pending or completed beyond the cited source, and does not select a language/runtime. Gate 13 remains OPEN until a current assessment and explicit Human Authority disposition exist. Runtime selection must account for the ARM64 host and the servicing caveat; no compatibility assumption is accepted without evidence.

## 16. Stop conditions

Stop and preserve evidence if:

- Any account has unauthorized administrative/privileged group membership or privilege.
- A process token is elevated, has an unintended SID, or cannot be bound to the intended process instance.
- Required token inspection is denied or incomplete within the approved boundary.
- Either account lacks required executable, working-directory, evidence, Window Station, or Desktop access.
- Launch requires an unauthorized ACL, policy, service, or privilege change.
- Credential transfer is partial, ambiguous, unauthenticated, or exposes secrets.
- The resource ledger cannot be initialized, written, or integrity-checked.
- A process exits before required inspection, watchdog behavior fails, or Launcher crash recovery cannot be established.
- A path resolves outside the authorized test root or evidence parent.
- Servicing activity, host instability, loss of operator control, or evidence integrity failure occurs.
- Any action would broaden the approved privilege or state-changing boundary.

Do not improvise a workaround. Record the exact state, stop, and return to Human Authority.

## 17. Authorization and lifecycle boundaries

| Action | Current status |
| --- | --- |
| Documentary review and design drafting | AUTHORIZED by current user approval |
| Read-only review of accepted specifications and prior evidence | AUTHORIZED within current scope |
| Create/modify Harness source code | NOT AUTHORIZED |
| Select or install a language/runtime | NOT AUTHORIZED |
| Create accounts or generate test credentials | NOT AUTHORIZED |
| Create a pipe, ledger, directory, file, or test root on the host | NOT AUTHORIZED |
| Launch either test process | NOT AUTHORIZED |
| Inspect or change host ACLs, policies, services, or user rights | NOT AUTHORIZED |
| Execute RT-10 or RT-11 | NOT AUTHORIZED |
| Publish accepted v0.4 design baseline to GitHub | AUTHORIZED by separate Human Authority approval on 2026-12-17; publication does not authorize implementation or execution |
| Register this draft in Notion Agent Documents for durable preservation | PERFORMED as document-control preservation; this is not technical acceptance or GitHub publication |

A later implementation authorization must identify the exact source package/version/hash, host, scope, runtime, and permitted changes. A separate execution authorization must identify the Run ID, exact host, package/version/hash, privilege boundary, and each applicable state-changing operation. Approval of this design or a review verdict does not grant either authorization.

## 18. Current state and one next action

**Document state:** ACCEPTED — DESIGN BASELINE ONLY — PUBLISHED.
**Technical readiness:** NOT READY.
**ID-15 project-level Gate 12:** BLOCKED — NOT PROVEN.
**RT-10 §17.2:** No gate is declared passed by this document; see §13.
**RT-10 / RT-11 execution:** NOT EXECUTED.
**Implementation / execution authorization:** NOT GRANTED.
**GitHub publication:** AUTHORIZED BY HUMAN AUTHORITY AND PUBLISHED TO MAIN; see §20.
**Notion durable registration:** Complete v0.4 document registered and read back. The 20-section body and six correction elements were present; Notion native verification property remains unverified.

**One next action:** Human Authority may issue a separate, bounded implementation authorization if implementation is desired. Until then, no implementation, host modification, ACL operation, or RT-10/RT-11 execution is authorized.

## 19. References

### Controlling TOS documents

- RT-10 v0.5: [TOS\_RT-10\_Windows\_OS\_Identity\_Enforcement\_Test\_Specification\_v0.5.md](https://github.com/Sadeghsaadat7/T.OS-project-/blob/749fe22551107d636469b4f9fc0c9011bff8629b/TOS_RT-10_Windows_OS_Identity_Enforcement_Test_Specification_v0.5.md)
- ID-15N v1.0: [TOS\_ID-15N\_Minimum\_Runtime\_Isolation\_Test\_Plan\_v1.0\_FINAL.md](https://github.com/Sadeghsaadat7/T.OS-project-/blob/749fe22551107d636469b4f9fc0c9011bff8629b/TOS_ID-15N_Minimum_Runtime_Isolation_Test_Plan_v1.0_FINAL.md)

### Microsoft API references

- [Process Security and Access Rights](https://learn.microsoft.com/en-us/windows/win32/procthread/process-security-and-access-rights)
- [WaitForSingleObject](https://learn.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-waitforsingleobject)
- [OpenProcessToken](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocesstoken)
- [GetProcessTimes](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getprocesstimes)
- [TerminateProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess)
- [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw)
- [BCryptGenRandom](https://learn.microsoft.com/en-us/windows/win32/api/bcrypt/nf-bcrypt-bcryptgenrandom)
- [NetUserAdd](https://learn.microsoft.com/en-us/windows/win32/api/lmaccess/nf-lmaccess-netuseradd)
- [NetUserDel](https://learn.microsoft.com/en-us/windows/win32/api/lmaccess/nf-lmaccess-netuserdel)
- [GetTokenInformation](https://learn.microsoft.com/en-us/windows/win32/api/securitybaseapi/nf-securitybaseapi-gettokeninformation)
- [DuplicateHandle](https://learn.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-duplicatehandle)
- [CloseHandle](https://learn.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-closehandle)

---

## 20. Version and registration record

- **v0.4 — 2026-12-17:** bounded documentary correction of v0.3 against the recovered complete v0.2 source. Restores the explicit token information-class inventory; separates launch, identity, lifecycle, and cleanup results; restores wait-result semantics and the exit-code 259 caution; defines the maximum Payload lifetime and deadline relationship; names `WinSta0` and `Default`; and removes ambiguity about ACL authorization.
- **Predecessor:** v0.3 remains preserved at [TOS-ID-15-RT10-HD-001 v0.3 — Minimal Harness Design](https://app.notion.com/p/4391bbfad5e88112a3f7fd669111785a).
- **Recovered comparison source:** v0.2 remains preserved at [TOS-ID-15-RT10-HD-001 v0.2 — Minimal Harness Design](https://app.notion.com/p/4391bbfad5e8817ca6e3d1420cde6d7f).
- **Readback and content comparison — 2026-12-17:** the saved page was fetched in full (55,421 characters; no truncation reported). The 20-section inventory and all six correction elements were present. Unchanged sections 3–7 and 15–17 matched v0.3 exactly; sections 10, 13, 14 and 19 matched after the documented ACL wording, version-label, review-note, and end-marker changes. The Notion native verification property remains unverified; no native verification badge is claimed.
- **GitHub publication:** PUBLISHED — `main` — `TOS-ID-15-RT10-HD-001_v0.4_Minimal_Harness_Design.md`; publication authorization was separately granted by Human Authority on 2026-12-17.
- **Technical status:** DESIGN ONLY. No implementation, host modification, RT-10/RT-11 execution, or technical gate passage is claimed.

## 21. Human Authority acceptance record — 2026-12-17

Human Authority explicitly accepted v0.4 as the design baseline. At acceptance time, that decision did not authorize GitHub publication, implementation, host modification, ACL changes, RT-10 execution, RT-11 execution, or any other technical operation. A subsequent, separate Human Authority authorization on 2026-12-17 permitted publication of this accepted design baseline to GitHub only. It did not authorize implementation, host modification, ACL changes, RT-10 execution, RT-11 execution, or any other technical operation. RT-10 v0.5 and ID-15N v1.0 remain the controlling accepted specifications. Gate 12 remains BLOCKED — NOT PROVEN. The native Notion verification property remains unverified; this acceptance record is not a claim of native Notion verification.

**End of Document — TOS-ID-15-RT10-HD-001 v0.4**