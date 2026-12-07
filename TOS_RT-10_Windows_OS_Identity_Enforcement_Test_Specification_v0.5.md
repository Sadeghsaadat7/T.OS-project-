# TOS — ID-15 — RT-10 Windows OS Identity Enforcement Test Specification

**Document ID:** `TOS-ID-15-RT10-TS-001`  
**Version:** 0.5  
**Status:** FINAL — ACCEPTED BY HUMAN AUTHORITY  
**Project:** TOS — Trading Operations System  
**Repository:** `Sadeghsaadat7/T.OS-project-`  
**Branch:** `main`  
**Controlling Reference:** `TOS_ID-15N_Minimum_Runtime_Isolation_Test_Plan_v1.0_FINAL.md`  
**Controlling Git Blob SHA-1:** `e457ba34a7d556526e495f2534dff6d874860f58`  
**Supersedes:** RT-10 v0.4  
**Execution Status:** NOT EXECUTED  
**Execution Authorization:** NOT GRANTED

---

## 1. Purpose

This specification defines a bounded test to determine whether two separately provisioned, ordinary local Windows accounts execute processes under distinct operating-system security identities.

RT-10 addresses GAP-01 — Independent OS Identity — identified in ID-15N.

The test uses Windows account SIDs and independently collected process primary-token evidence. It does not rely on account-name display, command-line text, environment variables, or identity assertions made by the test program.

This specification defines a test design only. It does not authorize account creation, directory or file creation, ACL modification, process launch, host modification, or test execution.

### 1.1 Limitations and interpretation

An RT-10 PASS is limited to the two tested local accounts, their tested process instances, and the Windows token properties actually collected.

It does not prove:

- Kernel isolation.
- Protection against a privileged administrator or other sufficiently privileged host process.
- Secure credential storage or the absence of credential material from operating-system memory.
- Complete enforcement of TOS Agent permissions.
- Isolation between virtual machines.
- A separate kernel or strong runtime security boundary.
- Isolation of all host paths, processes, accounts, or future runtime configurations.

Credential material may transiently or residually exist in operating-system or API-managed copies, process memory, LSASS or Secondary Logon (`seclogon`) memory, the pagefile, hibernation data, or crash dumps. Requiring mutable zeroable application buffers does not prove that all such copies are erased.

An RT-10 PASS does not automatically close GAP-01. Broader TOS identity enforcement, runtime integration, independent enforcement, audit, and QC require separate evidence and acceptance under the controlling project architecture.

The final RT-10 report must reproduce these limitations and identify any evidence that could not be collected.

## 2. Scope and boundaries

### 2.1 In scope

Subject to separate explicit Human Authority authorization for each state-changing operation:

- Read-only host, account-policy, service, and security preflight.
- Creation of a new dedicated disposable test root at an approved path.
- Creation or staging of the approved test executable and required synthetic files.
- Capture of initial ACL/security descriptors before any ACL change.
- Application of minimal ACLs only where separately authorized.
- Initialization of the resource ledger in a pre-existing, verified evidence parent and creation of a Run-ID evidence subdirectory within it, outside the test root, disposable profiles, and TOS repository/workspace.
- Creation of two disposable standard local accounts.
- Launch of one bounded test process under each account.
- Independent inspection of each process's primary token.
- Comparison of account SIDs and relevant token properties.
- Resource-ledger maintenance, evidence preservation, cleanup, and residual-state verification.

### 2.2 Out of scope

- RT-11 filesystem access-denial testing.
- RT-12 resource controls.
- Treating thread impersonation checks as a substitute for RT-11.
- Network communication, credential extraction, persistence, lateral movement, privilege escalation, or access to personal/TOS data.
- Changes to Windows password policy, local security policy, group policy, logon rights, service configuration, system features, firmware, or servicing state.
- Enabling `SeDebugPrivilege` or any other unapproved privilege.
- Modifying pre-existing user, system, repository, or project paths.
- Any operation not explicitly included in the approved execution package and authorization record.

### 2.3 Controlling requirements

ID-15N v1.0 controls where this specification is silent or conflicts with a lower-level implementation proposal.

In particular:

- Elevated actions are limited to those expressly permitted by ID-15N §7.2.
- Process launch remains non-elevated; it is not silently treated as an elevated action.
- Account provisioning, approved ACL configuration, evidence inspection, and cleanup retain their distinct authorization categories.
- Directory creation, account creation, process launch, ACL changes, and other state-changing operations remain NOT AUTHORIZED until explicitly included in the applicable execution authorization.
- Unauthorized privileged-group membership or privilege is a failure and a stop condition.
- Incomplete or technically invalid evidence may be repeated once only with explicit Human Authority authorization.
- RT-11 remains a filesystem access-denial test.
- Document approval is not execution authorization.

## 3. Roles and process model

### 3.1 Provisioning component

The provisioning component creates the two disposable local accounts using the account-management API defined in Section 6.

Provisioning may use elevated rights only within the provisioning category permitted by ID-15N §7.2 and the exact execution authorization.

It must not change password policy, logon rights, service configuration, group policy, or unrelated account settings.

### 3.2 Non-elevated launcher and handle owner

A non-elevated launcher starts each test process under its respective disposable account.

The launcher owns and retains the `PROCESS_INFORMATION.hProcess` handle returned for each launched process throughout the inspection window.

The launcher must not elevate itself or enable privileges beyond the approved Privilege Boundary Table in Section 4.5.

A PID alone is never sufficient to identify, reopen, or inspect a target process.

### 3.3 Inspector

The inspector obtains and examines the target process's primary token using a handle bound to the process instance launched by the non-elevated launcher.

The preferred design is inspection within the process that owns the original process handle.

If cross-account token inspection is denied by the process-token access check, that result is a possible technical outcome. It must be recorded as an inspection limitation and classified INCONCLUSIVE unless an already approved inspection path succeeds. The design must not treat access denial as proof that the process identity is wrong.

If a separately elevated inspector is proposed, it requires a separately documented and independently reviewed `DuplicateHandle` design. That design must specify:

- Source and target process contexts and which process initiates duplication.
- Exact source and target handle access rights.
- The direction of handle duplication.
- Source and destination handle ownership.
- How the target process handle is transferred without PID-only reopening.
- How process creation time and executable identity are verified.
- How the inspector obtains the token handle and which token access rights it requests.
- How duplicated handles are closed on success, error, timeout, and shutdown.
- How the design stays within ID-15N §7.2's evidence-inspection boundary.

The design must include a documented feasibility basis for the proposed direction and access rights. No direction is presumed feasible merely because `DuplicateHandle` exists.

If the handle-transfer and inspection design cannot be independently reviewed and shown to remain within the approved boundary, the test must not use it. The affected inspection remains INCONCLUSIVE.

“Independent inspection” means obtaining evidence from Windows APIs and a process handle bound to the intended process instance, not relying on identity values reported by the target program.

### 3.4 Human Authority

The Human Authority retains approval authority for:

- This specification and any amendment.
- The execution package and host-specific baseline.
- The exact account, directory, file, ACL, evidence-location, and privilege operations.
- Any separate inspector or handle-transfer design.
- Execution authorization immediately before state-changing actions.
- Any repeat, exception, baseline amendment, or residual-state disposition.
- Evidence acceptance and the decision to proceed to RT-11.

### 3.5 No implied authorization

Approval of this specification, an independent review, or an execution package does not authorize execution.

A separate explicit Human Authority authorization must identify the exact host, run scope, execution package, state-changing operations, and approved privilege contexts immediately before execution.

## 4. Security model and expected baseline

### 4.1 Test accounts

Two disposable local accounts shall be provisioned for the test. Their names must be unique to the Run ID and recorded in the resource ledger before provisioning is attempted.

Both accounts must:

- Be ordinary local standard-user accounts.
- Have no membership in an administrative or other unauthorized privileged group.
- Have no additional rights or privileges beyond the approved baseline.
- Be used only for this test.
- Be removed through supported account-management mechanisms during cleanup.

Before account removal, the execution package must establish that the account owns no required data and is not being used by another process or service. If that cannot be established, stop and obtain Human Authority disposition rather than deleting the account.

Exact account names, account flags, group membership, API parameters, and error handling must be defined before authorization.

### 4.2 Proposed token baseline

The following are proposed expectations, not verified facts about the target host:

- Token user SID corresponds to the intended disposable account.
- Token type is primary.
- Integrity level matches the approved standard-user expectation for the host and launch configuration.
- Elevation state is consistent with a non-elevated standard-user process.
- No unauthorized administrative or privileged group membership exists.
- No unauthorized privilege exists.
- The process is not running under an unexpected account or service identity.
- Restricted-token and AppContainer status are recorded and assessed against the approved harness design.

The execution package must state the exact expected values and rationale. Host-specific values must be established by read-only preflight and independently reviewed before execution authorization. They must not be assumed from this document or inferred retrospectively from a test result.

### 4.3 Privileged groups and privileges

The execution package must enumerate relevant local groups and classify each as privileged or non-privileged, with a short rationale.

At minimum, the baseline must classify:

- **Administrators:** privileged.
- **Backup Operators:** privileged.
- **Power Users:** privileged for this test baseline because the documented local account-management authority of this group can include account creation.
- Any other local or domain-derived group whose effective membership grants administrative, account-management, backup, restore, security-policy, driver, impersonation, take-ownership, credential, or system-management capability.

The baseline must identify relevant group SIDs, not rely solely on display names.

The following privileges are a prohibited baseline floor and must never be allow-listed for the RT-10 test workload:

- `SeDebugPrivilege`
- `SeTcbPrivilege`
- `SeAssignPrimaryTokenPrivilege`
- `SeImpersonatePrivilege`
- `SeBackupPrivilege`
- `SeRestorePrivilege`
- `SeTakeOwnershipPrivilege`
- `SeLoadDriverPrivilege`

Classification rules:

- A positively identified membership in an unauthorized privileged group is FAIL and triggers the applicable stop condition.
- Presence of any prohibited baseline-floor privilege is FAIL, regardless of whether it is reported enabled or disabled.
- Any other privilege not in the approved allow-list is an unresolved baseline deviation and is INCONCLUSIVE unless the controlling ID-15N requirements or other explicit evidence establish it as unauthorized, in which case it is FAIL.
- Membership in an unlisted non-privileged group is INCONCLUSIVE pending baseline disposition.
- If a group's privilege classification cannot be established, the result is INCONCLUSIVE and the test must stop before treating the membership as acceptable.
- No group or privilege may be retrospectively declared acceptable merely to convert an observed failure into PASS.

### 4.4 Account identity evidence

The primary identity discriminator is the SID returned from the process token's `TokenUser` information class.

Account-name resolution is a supporting cross-check. The execution package may use `LookupAccountNameW` and `NetUserGetInfo` as two documented API paths to cross-check account information. These are not independent identity authorities because both consult Windows account information.

Names and SIDs must be re-resolved after inspection and compared with the resource and launch ledgers.

`AuthenticationId` may be recorded as supporting logon-session information. Different values can support the conclusion that separate logon sessions were created, but they are not the primary identity discriminator.

`TokenId` identifies a token instance, not an account identity. It may be recorded as supporting evidence only.

### 4.5 Privilege Boundary and State-Changing Operations Table

The execution package must complete this table with the exact process context, operation, authorization reference, and evidence. No operation may be inferred to be elevated merely because another operation is permitted to be elevated.

| Operation | Required context and boundary | Authorization requirement |
|---|---|---|
| Read-only host/account/service preflight | Non-elevated where technically possible; no policy or service changes | Read-only scope only |
| Initialize resource ledger in pre-existing evidence parent | Approved operator context; first state-changing operation; record the ledger's own initialization authorization and outcome | Explicit ledger-initialization entry |
| Create dedicated test root | Approved operator context; new unique path only; no pre-existing data | Explicit directory-creation entry |
| Create evidence subdirectory | Approved operator context; within verified evidence parent, outside test root, disposable profiles, and TOS repository/workspace | Explicit evidence-subdirectory creation entry |
| Place or create test executable and synthetic files | Approved operator context; exact files and paths only | Explicit file-creation/staging entry |
| Capture initial ACL/security descriptors | Read-only inspection context | Explicit evidence scope |
| Apply or change ACLs | Elevated only if technically required and expressly authorized | ID-15N §7.2 approved ACL-configuration category; exact paths and descriptors listed |
| Account provisioning | Elevated only as expressly authorized | ID-15N §7.2 provisioning category |
| Process launch | Non-elevated launcher | Explicit process-launch entry; not an elevated action |
| Primary-token inspection | Process owning the original process handle; separate elevated inspector only through a reviewed and authorized design | ID-15N §7.2 evidence-inspection category |
| Logon-session query | Caller context and API access requirements documented; no implied elevation | If unavailable within the approved boundary, record NOT VERIFIABLE |
| Process termination | Retained process handles and approved launcher context | Explicit termination/cleanup scope |
| Account/profile cleanup | Supported cleanup mechanism; elevated only as expressly authorized | ID-15N §7.2 cleanup category |
| Test-root cleanup | Exact dedicated test root only, after evidence preservation | Explicit cleanup entry |
| ACL restoration | Restore only from the captured original descriptor after an unintended change to a pre-existing path; Human Authority review first | Separate explicit restoration authorization |

Directory creation and file staging are state-changing operations even when they do not require elevation. They remain unauthorized unless explicitly listed in the execution authorization.

`LsaGetLogonSessionData` has caller-access requirements that may prevent a non-elevated caller from querying another account's logon session. The execution package must identify the actual caller context and document whether this evidence is obtainable within the approved boundary.

If session information cannot be obtained without expanding the authorized privilege boundary, record it as NOT VERIFIABLE and submit it for Human Authority disposition. Do not silently elevate the launcher or enable additional privileges.

### 4.6 Baseline construction and amendment

The baseline must be established and independently reviewed before an execution authorization is requested.

It must include:

- Expected account type and group memberships.
- Privileged-group classifications, including the minimum floor in §4.3.
- The prohibited privilege floor and remaining privilege allow-list.
- Expected token type and required token properties.
- Expected integrity and elevation characteristics.
- Expected account SIDs and account-name resolution procedure.
- Host-specific prerequisites and any evidence that cannot be collected within the approved privilege boundary.

The baseline must not be created retrospectively from observed test results.

A baseline amendment requires Human Authority approval and independent review. Original evidence and original classification must be preserved. An amendment cannot convert a proven unauthorized privilege or privileged-group membership into PASS.

Any amendment affecting execution expectations requires a new execution authorization before another run.

## 5. Process launch and binding

### 5.1 Launch mechanism and mandatory constraints

The proposed launch API is `CreateProcessWithLogonW`, subject to verification against the target Windows version and the approved execution package.

The execution package must specify the exact API parameters, flags, executable path, working directory, environment policy, logon-right prerequisites, and error handling.

The launch design must:

- Use a non-NULL, fully qualified `lpApplicationName` identifying the approved executable.
- Use an explicit `lpCurrentDirectory` that is accessible to the target account.
- Prohibit `LOGON_NETCREDENTIALS_ONLY`, because it does not establish the intended new local process identity for this test.
- Use `LOGON_WITH_PROFILE` only if the execution package justifies the need to load a profile; otherwise do not request it.
- Record the selected logon flags and the rationale.
- Verify the documented “Log on locally” user-right requirement during read-only preflight.
- Treat the precise logon type and any host-specific policy interaction as requiring verification; do not assume an undocumented logon type.

The launch API must not be replaced by an unreviewed fallback or a mechanism that changes the privilege boundary.

### 5.2 Process-handle binding

The launcher must retain the `hProcess` handle returned by the process-creation operation.

The handle is the authoritative reference to the process instance for inspection. A PID may be recorded for correlation but must never be the sole basis for opening or identifying the process.

Record:

- PID and process creation time.
- Executable path and cryptographic hash.
- Original process-handle ownership.
- Launch result and API error information.
- Intended account identity.
- Inspection start and end times.

### 5.3 Process state

The execution package must use a documented process-state check tied to the retained handle.

`WaitForSingleObject(hProcess, 0)` may be used to distinguish a signaled process from a process that remains active:

- `WAIT_TIMEOUT`: process has not signaled as exited.
- `WAIT_OBJECT_0`: process has exited.
- Any other result: inspection error requiring classification.

`GetExitCodeProcess` may be recorded as supplemental evidence, but the value `259` must not by itself be treated as proof that the process is still running.

### 5.4 Test program behavior and desktop boundary

The execution package must identify the executable subsystem and explain its expected launch viability without changing desktop, window-station, or other ACLs.

A console-subsystem design may be considered, but its viability is a design expectation requiring verification, not a host-verified fact.

The test program must be harmless, deterministic, bounded, and limited to remaining alive long enough for token inspection. It must:

- Perform no network communication.
- Access no personal folders, credentials, TOS files, or unrelated system locations.
- Make no system configuration changes.
- Create no persistence.
- Perform no privilege changes or impersonation.
- Exit automatically after a bounded inspection interval.

A watchdog or equivalent bounded self-exit mechanism must be specified. Its timeout must exceed the expected inspection interval by a documented safety margin.

The watchdog design may be reviewed by source/code inspection before execution. No claim that the watchdog has been behaviorally tested is permitted until an authorized test demonstrates that behavior.

An early exit, initialization failure, or inability to establish the intended process state before inspection is INCONCLUSIVE.

No desktop or window-station ACL workaround is permitted under this specification. Any such change requires a separate Human Authority decision and revised authorization.

### 5.5 Handle closure

The execution package must define closure of all process, thread, process-token, and duplicated handles.

Handles returned in `PROCESS_INFORMATION` must be closed with `CloseHandle` when no longer required. The original process handle must remain open until inspection and process-state checks are complete.

Every success, failure, timeout, and shutdown path must specify which component closes each handle and how closure is recorded in the evidence.

## 6. Account provisioning and credential handling

### 6.1 Provisioning API

The proposed local account provisioning API is `NetUserAdd`. The proposed cleanup API is `NetUserDel`. `NetUserGetInfo` may be used for read-only account inspection.

The execution package must identify before authorization:

- Exact API information level and structure.
- All parameters and flags.
- Local machine target.
- Account naming and account flags.
- Intended group membership and verification method.
- Error handling, including password-policy errors such as `NERR_PasswordTooShort` and other account-creation failures.
- Partial-failure handling and ledger updates.
- Exact cleanup operation and verification procedure.

The execution package must respect documented account-name limits and workstation API-level restrictions. It must not assume server-only information levels are supported on a workstation.

This specification does not assume an unverified information level, flag, or account configuration.

### 6.2 Read-only preflight requirements

Before any account is created, the execution package must define read-only checks for:

- Local password policy, including minimum length and complexity requirements.
- The account's eligibility for the documented “Log on locally” user right.
- Relevant user-right assignments or policy restrictions affecting that logon.
- Secondary Logon service start type and current status.
- Intended default local group membership and any additional membership.
- Whether the selected provisioning and launch APIs are available and suitable on the target host.

If a prerequisite is incompatible, unavailable, or ambiguous, stop before account provisioning. Do not change password policy, logon rights, service start type, or service configuration to make the test proceed.

### 6.3 Password generation, storage, and residual exposure

If passwords are required, generate them using a cryptographically secure random generator such as `BCryptGenRandom`, with exact parameters and error handling specified in the execution package.

The generated password must satisfy the verified host password policy.

Password material must be held only in mutable buffers that the selected implementation can explicitly zero. The execution package must name the harness language and runtime and explain how buffers are securely cleared.

Immutable managed strings or other non-zeroable representations must not hold password material.

Passwords must not be written to logs, command-line arguments, command history, scripts, evidence reports, ordinary diagnostic output, or persistent files.

Zeroing application buffers does not prove erasure of operating-system or API copies, process memory, LSASS/`seclogon` memory, pagefile, hibernation data, or crash dumps. This residual exposure must be included in the final report and must not be described as eliminated.

### 6.4 Credential handoff blocker

The transfer of credential material between the elevated provisioning context and the non-elevated launcher is not yet defined.

The execution package must identify who generates the password, which component receives it, how that component obtains it, and when each copy is destroyed.

No insecure or undocumented handoff mechanism is implied or authorized.

Before execution, the package must provide a concrete, bounded, independently reviewed handoff design that:

- Does not expose passwords in command-line arguments, logs, persistent files, or shell history.
- Uses explicitly zeroable mutable buffers.
- Defines process ownership, access control, credential lifetime, and cleanup.
- Does not require elevating the process-launch operation.
- Defines a failure path that prevents partial or ambiguous launch.
- Accounts for residual exposure described in §6.3.

Until that design is complete and independently reviewed, credential handoff is a pre-execution BLOCKER. It does not prevent this design document from being reviewed and accepted with the blocker explicitly retained.

## 7. Token inspection

### 7.1 Required inspection method

The inspector must obtain the primary process token using `OpenProcessToken` on the process handle bound to the launched process.

The execution package must list and justify the exact process-handle and token access rights requested.

A cross-account token access check may deny the requested access. This is a possible inspection outcome, not proof of an identity mismatch. Do not use `SeDebugPrivilege`, PID-only reopening, or an unapproved privilege fallback.

If token inspection cannot be completed within the approved boundary, classify the affected process as INCONCLUSIVE.

### 7.2 Required token evidence

The required identity and security-baseline fields are:

- `TokenUser` and the complete user SID.
- `TokenGroups` and group SIDs/attributes.
- `TokenPrivileges` and privilege names/attributes.
- `TokenType`.
- `TokenIntegrityLevel`.
- `TokenElevation`.
- `TokenElevationType`.

The following are supporting fields where obtainable:

- `TokenSessionId`.
- `AuthenticationId`.
- `TokenId`.
- `TokenIsRestricted`.
- `TokenIsAppContainer`.

The execution package must distinguish required fields from supporting fields. Failure to obtain a required field makes the affected process INCONCLUSIVE. An unavailable supporting field must be recorded as NOT VERIFIABLE, with its reason, and assessed against the approved baseline; it must not silently disappear from the report.

`TokenSource` is not required. Do not request `TOKEN_QUERY_SOURCE` solely to collect it.

### 7.3 Handle and identity consistency

The inspector must verify that:

- The process handle is the retained original handle or a separately authorized duplicate.
- Process creation time matches the launch ledger.
- Executable path and hash match the approved test program.
- The process has not exited before required inspection completes.
- Token SID matches the intended account identity recorded in the resource ledger.
- Account-name and SID cross-checks are consistent.

A PID match without handle and process-instance validation is insufficient.

### 7.4 Two-account comparison

The two processes must be inspected independently.

The pair-level comparison must establish whether:

- Account A and Account B have different `TokenUser` SIDs.
- Account A and Account B have different account SIDs from the post-inspection account cross-check.
- Each token SID resolves to its intended disposable account.
- Neither account has unauthorized privileged-group membership.
- Neither token contains an unauthorized privilege.
- Required token properties match the approved baseline.

The distinct-SID comparison is a mandatory overall PASS discriminator, not merely an observation.

Different `AuthenticationId` values may support separate logon sessions but cannot replace the SID comparison.

### 7.5 Thread impersonation boundary

RT-10 evaluates the process primary token. It does not use a thread-token check as a substitute for RT-11.

Any thread-impersonation condition required by the controlling ID-15N plan remains a separate safety/stop-condition consideration. RT-11 remains the filesystem access-denial test defined by ID-15N.

## 8. Preflight, setup, and readiness

### 8.1 Read-only preflight

The execution package must define read-only preflight covering:

- Host identity and Windows version/build/architecture.
- Current user and execution context.
- Relevant account and group policy.
- Password policy and “Log on locally” user-right prerequisites.
- Secondary Logon service configuration and status.
- Availability of required APIs and harness dependencies.
- Intended test-root path and confirmation that it does not already contain user or project data.
- Intended pre-existing evidence parent and confirmation that it is outside disposable profiles, the test root, and the TOS repository/workspace.
- Initial ACL/security descriptors for any path that might be modified.
- Test executable path, hash, subsystem, and read/execute permissions.
- PowerShell script-block logging/transcription state, where applicable.
- Process-creation auditing state, where applicable.
- Evidence storage availability.
- Approved privilege boundary and inspector design.
- Read-only inspection of pending-restart indicators and active Windows installation, update, or servicing activity.
- The known pending servicing/restart state documented in ID-15N §2, with its current status and any available supporting evidence.

The preflight record must explicitly distinguish:

- Active installation, servicing, or update activity.
- A required restart.
- A known pending servicing/restart state that is not currently shown to be active.
- No detected pending or active servicing condition.

A known pending state documented in ID-15N must not be silently treated as resolved merely because an indicator is absent or a later read-only check does not reproduce it. Its status and caveat must be carried into the run record and submitted for Human Authority disposition before READY is declared.

Active servicing or a required restart prohibits execution. A known pending state whose current disposition cannot be established must result in NOT READY or INCONCLUSIVE pending Human Authority disposition.

Logging and auditing state must be recorded read-only. This specification does not authorize enabling or reconfiguring auditing, PowerShell logging, or other host policy.

No preflight step may change the host.

### 8.2 Test-root, executable, and evidence setup

The execution package must define exact paths and operations for setup. Sequencing is governed by §9.

The setup design must:

1. Select a new, unique, dedicated test-root path outside system directories and outside the TOS repository/workspace.
2. Confirm through read-only inspection that the selected path does not already contain user or project data.
3. Capture the initial security descriptor/ACL of the selected path and relevant parent paths before any ACL modification.
4. Create the dedicated test root only under an explicit directory-creation authorization.
5. Create or stage only the approved test executable and synthetic files under an explicit file-creation authorization.
6. Create the Run-ID evidence subdirectory within the verified evidence parent, after ledger initialization, under its explicit evidence-subdirectory creation authorization.
7. Capture the relevant ACLs and effective access after setup.
8. Apply minimal ACLs only where expressly authorized, and only to the dedicated disposable paths.
9. Ensure the test accounts have only the read/execute and parent-directory traversal access necessary for the approved executable.
10. Ensure the test accounts have no write, delete, or permission-change access to the executable or its parent directories.
11. Hash the executable before launch and again after the test.

If no ACL modification is required because the selected new path already provides the approved access, do not change it merely to follow a template.

Any ACL change must be separately listed in the authorization record and must have a preserved pre-change descriptor and reviewed rollback method.

If a pre-existing path is modified by mistake, stop immediately. Do not improvise restoration. Preserve the captured descriptor and obtain Human Authority review and explicit restoration authorization before restoring it.

### 8.3 Evidence location

The execution package must identify a pre-existing, approved evidence parent outside:

- The disposable test root.
- The disposable user profiles.
- The TOS repository and workspace.
- Any personal or unrelated data location.

The exact evidence parent must be verified during read-only preflight before any state-changing operation.

The resource ledger must be initialized in this verified pre-existing evidence parent as the first state-changing operation, after explicit authorization for ledger initialization. Its initial contents must record the Run ID, authorization reference, intended ledger location, and the authorized ledger-initialization operation itself.

The Run-ID evidence subdirectory may be created only after the ledger is initialized. Its creation requires a separate explicit authorization and a ledger intent entry written before the creation attempt, followed by an outcome entry immediately afterward.

Preflight outputs may be held non-persistently until the authorized Run-ID evidence subdirectory has been created. They must then be committed to that subdirectory and associated with the Run ID.

The execution package must identify the exact evidence parent, access control, retention requirements, and authorized cleanup or retention decision.

The resource ledger and raw evidence must remain available if the test root is removed or a supervisor crashes.

### 8.4 Readiness outcome

Preflight must result in one of:

- **READY:** all prerequisites are verified, the execution package is complete, the evidence parent is verified, the servicing state and known pending caveats are explicitly dispositioned, and the required authorization can be requested.
- **NOT READY:** a prerequisite is absent or incompatible, active servicing is detected, a restart is required, or a known pending state has not received the required disposition.
- **INCONCLUSIVE:** a prerequisite cannot be established from available evidence.

Only READY permits submission of a separate execution-authorization request. READY is not authorization to execute.

## 9. Execution sequence

The execution package must specify exact commands or API operations, parameters, expected outputs, error handling, and resource-ledger updates. No command is authorized by this specification.

The planned sequence is:

1. Assign a unique Run ID. Complete the read-only preflight in §8.1, including verification that the pre-existing evidence parent is outside the test root, disposable profiles, and TOS repository/workspace. Hold outputs non-persistently; create or modify nothing. No files or directories may be created or modified during this step.
2. Confirm that the read-only preflight has resulted in READY, including the servicing-state assessment and disposition of the known ID-15N §2 caveat.
3. Confirm that the Privilege Boundary Table, host-specific baseline, account parameters, credential-handoff design, inspector design, setup paths, and cleanup plan have passed independent review.
4. Obtain explicit Human Authority authorization immediately before state-changing actions. The authorization must separately list resource-ledger initialization, evidence-subdirectory creation, directory creation, file staging, ACL configuration, account provisioning, process launch, evidence handling, and cleanup as applicable operations.
5. Initialize and persist the resource ledger in the verified pre-existing evidence parent. This is the first state-changing operation. The ledger's initial record must identify its own authorized initialization operation, Run ID, authorization reference, intended path, and initialization outcome. If initialization fails or its integrity cannot be established, stop before any further state-changing operation.
6. Before creating the Run-ID evidence subdirectory, write and preserve its ledger intent entry. Create the subdirectory only under its separate explicit authorization, then immediately record the outcome.
7. Commit the previously collected read-only preflight outputs into the Run-ID evidence subdirectory. Record the evidence-write outcome in the ledger.
8. Before each subsequent resource creation or modification, write and preserve a ledger intent entry. Create the dedicated test root, stage the approved executable and synthetic files, configure only expressly authorized ACLs, capture effective access, and record the outcome for each operation.
9. Record the executable hash and relevant ACL/security descriptors.
10. Provision the two disposable standard local accounts within the authorized provisioning boundary, recording intent before each account-creation attempt and outcome immediately afterward.
11. Verify account identities, local group memberships, and required logon prerequisites.
12. Launch the first bounded process under Account A using the non-elevated launcher; record the launch outcome and handle ownership.
13. Inspect its primary token using the retained process handle and approved inspector design.
14. Launch the second bounded process under Account B using the same approved design; record the launch outcome and handle ownership.
15. Inspect its primary token using the retained process handle and approved inspector design.
16. Compare the evidence against the pre-approved baseline, including the mandatory pair-level distinct-SID check.
17. Stop the test if any stop condition is encountered.
18. Terminate remaining test processes using retained handles and the approved process context.
19. Close process, thread, token, and duplicated handles according to §5.5.
20. Complete cleanup and residual-state verification using the resource ledger.
21. Preserve the evidence package and submit it for independent review and Human Authority disposition.

No step may silently broaden the approved scope or privilege boundary.

## 10. Stop conditions

Execution must stop immediately if any of the following occurs:

- An account is created with unintended administrative or privileged membership.
- An unexpected SID, account identity, elevation state, or privileged token property is observed.
- An unauthorized privilege or privileged-group membership is identified.
- The effective process or thread identity is unknown where it affects the safety boundary.
- A process cannot be bound to its original retained handle and creation-time evidence.
- An inspector requires an unapproved privilege, `SeDebugPrivilege`, or an unapproved handle-reopen path.
- Credential material is exposed, mishandled, or cannot be securely cleared from the application's mutable buffers.
- A password-policy, logon-right, or Secondary Logon prerequisite would require a configuration change.
- A required directory, file, or evidence path is outside the authorized scope.
- Any unexpected cross-workspace or out-of-root access occurs.
- ACL state is ambiguous or changes unexpectedly.
- A test account gains write, delete, or permission-change access to the executable or its parent directories.
- The test executable hash changes unexpectedly.
- Evidence capture or resource-ledger persistence fails.
- Windows instability, active servicing activity, or unexpected system behavior occurs.
- The test requires enabling a feature, installing unapproved software, changing firmware, repairing servicing, or modifying unrelated system state.
- Operator control is lost, or the operator cannot reliably stop or supervise the authorized procedure.
- Any activity exceeds the approved scope or execution package.

No fallback privilege escalation is permitted.

## 11. Result classification

### 11.1 Per-process outcomes

Each process that was launched must receive exactly one outcome:

- **PASS:** Required per-process evidence is complete; the process token SID matches the intended account; account and token conform to the approved standard-user baseline; and no unauthorized privileged group or privilege is present.
- **FAIL:** Evidence proves an unintended identity, unauthorized privileged-group membership, prohibited privilege, or another explicit failure condition in the approved baseline.
- **INCONCLUSIVE:** Required evidence is missing, technically invalid, ambiguous, or insufficient to establish PASS or FAIL; or an unresolved baseline deviation prevents a defensible conclusion.

A process that was not launched must be recorded as NOT EXECUTED, not as a per-process PASS.

An identified unauthorized privilege or privileged-group membership must not be downgraded to INCONCLUSIVE merely because other evidence is incomplete.

### 11.2 Overall RT-10 identity outcomes

The overall RT-10 identity result must receive exactly one outcome:

- **PASS:** Both processes were launched and independently inspected; both per-process outcomes are PASS; the two `TokenUser` SIDs are different; the two account SIDs from the account cross-check are different; and all required identity and token evidence is complete.
- **FAIL:** The two process tokens have the same `TokenUser` SID; the two account records resolve to the same account SID; either process has an unintended identity; or a proven unauthorized privileged-group membership or prohibited privilege is present.
- **INCONCLUSIVE:** State-changing activity occurred but the complete two-account test could not be completed; required evidence is unavailable or ambiguous; a baseline deviation remains unresolved; or the test stopped before a defensible PASS/FAIL conclusion.
- **NOT EXECUTED:** No state-changing action for this run occurred.

The overall identity result must not be derived by simply selecting the least severe per-process result. Pair-level identity comparison and partial-run rules take precedence.

The identity result and `cleanup_status` are reported as separate fields. A valid identity PASS with INCOMPLETE cleanup is reported as **PASS / INCOMPLETE**. It is not accepted as completed work until the residual state is verified or dispositioned by the Human Authority under §§13.6 and 15.

### 11.3 Partial execution and provisioning failures

If execution stops before any state-changing action, the overall identity result is NOT EXECUTED.

If any state-changing action has occurred and either process has not completed the required inspection, the overall identity result is INCONCLUSIVE unless a proven failure condition already requires FAIL.

This rule applies even if:

- Only one account was provisioned.
- Only one process was launched.
- One process passed inspection but the second process was never launched.
- Provisioning partially succeeded.
- Inspection was interrupted.
- Cleanup remains incomplete.

Incomplete cleanup does not change the identity classification. It is recorded separately in `cleanup_status` and affects completion and acceptance as specified in §§13.6 and 15.

No one-account substitute test may be reported as an RT-10 PASS.

Partial provisioning must be reconciled against the resource ledger. Remove only resources proven by the ledger to have been created by the current Run ID, using the approved cleanup procedure. If identity or ownership of a resource is ambiguous, stop and obtain Human Authority disposition.

### 11.4 Baseline deviations

An unlisted non-privileged group or unlisted non-dangerous privilege is an unresolved baseline deviation and is INCONCLUSIVE unless the controlling ID-15N requirements or explicit evidence establish an unauthorized condition, in which case it is FAIL.

A baseline amendment requires independent review and Human Authority approval, must preserve the original evidence and classification, and cannot convert a proven unauthorized privilege or privileged-group membership into PASS.

A new execution requires new authorization.

### 11.5 Repeat rule

Consistent with ID-15N §7.3.7, one repeat may be considered only when the first capture was incomplete or technically invalid.

A repeat is not pre-authorized. It requires explicit Human Authority approval before it begins.

A valid PASS must not be repeated merely to obtain additional evidence or improve confidence.

## 12. Evidence requirements

The evidence package must contain, at minimum:

- Unique Run ID.
- Test ID: `TOS-ID-15-RT10-TS-001`.
- Run date and time, including time zone or offset.
- Operator identity or approved operator identifier.
- Host identity and Windows version/build/architecture.
- ID-15N and RT-10 specification versions and hashes.
- Execution-package and harness versions and hashes.
- Authorization record, exact scope, and approved privilege contexts.
- Read-only preflight results.
- Servicing caveat, including the known pending servicing/restart state recorded in ID-15N §2, its current assessment, and Human Authority disposition.
- Active servicing and required-restart findings.
- Read-only PowerShell script-block/transcription and process-creation auditing state, where applicable.
- Evidence-parent and Run-ID evidence-subdirectory paths and access-control evidence.
- Resource ledger, including its initialization authorization, intent, and outcome entries.
- Initial and post-setup test-root, parent-path, executable, and evidence-location ACL/security descriptors as applicable.
- Effective-access evidence for both test accounts.
- Executable path, subsystem, pre-run and post-run hashes.
- Account names, SIDs, account parameters, and group memberships.
- Relevant password-policy, “Log on locally” user-right, and Secondary Logon preflight results.
- Process IDs, creation times, executable paths, and process-handle ownership.
- Any approved handle-duplication evidence, including direction, access rights, ownership, and closure.
- Raw token-query outputs and parsed token evidence.
- Token user SIDs, groups, privileges, token type, integrity, elevation, and supporting fields.
- Account-name/SID cross-check results.
- Process-state and termination evidence.
- Handle-closure evidence.
- Per-process identity classifications and overall identity result, with reasons.
- Separate `cleanup_status` and supporting cleanup evidence.
- Stop-condition records, if any.
- Cleanup evidence, profile mapping, logon-session verification or NOT VERIFIABLE disposition, and residual-state disposition.
- Independent-review findings and Human Authority disposition.
- Limitations and residual credential-exposure statement from §1.1 and §6.3.

Raw outputs must be preserved in addition to parsed summaries. Evidence must be attributable to the run and must not contain passwords or other credential material.

Evidence must be stored outside disposable profiles, the test root that will be removed, and the TOS repository/workspace.

Any field that cannot be collected within the approved privilege boundary must be marked NOT VERIFIABLE, with the reason and Human Authority disposition recorded. It must not be silently omitted or represented as verified.

## 13. Cleanup and residual-state verification

### 13.1 Resource ledger

The resource ledger is the authoritative record for identifying resources created or modified by the current Run ID and for supporting interrupted-run recovery.

The ledger must be initialized and stored in the verified, pre-existing, authorized evidence parent as the first state-changing operation, after explicit Human Authority authorization for ledger initialization. Its initial record must identify the Run ID, authorization reference, exact ledger path, and the authorized ledger-initialization operation itself.

The ledger must be persisted before any subsequent state-changing operation. The Run-ID evidence subdirectory must not be created until the ledger is initialized and its integrity is established.

For each subsequent resource or state-changing operation, record an intent entry before the operation and an outcome entry immediately afterward.

Each entry must include, as applicable:

- Run ID and unique ledger entry ID.
- Resource type and intended operation.
- Exact path, account name, SID, process identifier, or other resource identifier.
- Parent resource or dependency.
- Planned creation or modification.
- Timestamp of intent.
- Result: created, modified, not created, failed, or uncertain.
- Actual identifier and creation time, where available.
- Process/handle association, where applicable.
- Evidence reference.
- Required cleanup action.
- Cleanup attempt, result, timestamp, and verification evidence.

The ledger must distinguish planned resources from resources confirmed to have been created. A failed or uncertain creation must not be treated as a confirmed resource.

If the ledger cannot be written or its integrity cannot be established, stop before the next state-changing action.

### 13.2 Process and handle cleanup

Stop all test processes and verify their exit using retained process handles and the process ledger.

Close all process, thread, token, and duplicated handles after their required evidence has been captured. Record closure outcomes.

If the supervisor or launcher crashes, the watchdog is the first bounded fallback. Recovery must use the persisted process ledger, including PID and process creation time, to verify whether the intended process has exited. PID alone is insufficient.

If a process remains active after the watchdog interval, stop and report the condition. Do not use `SeDebugPrivilege`, PID-only reopening, or another unapproved privilege fallback.

### 13.3 Account and logon-session cleanup

Before account removal:

- Re-resolve the account SID.
- Record the SID-to-profile mapping.
- Confirm that the account owns no required data.
- Confirm that the account is not being used by another process or service.
- Confirm that the account is one created for the current Run ID in the resource ledger.

Remove only those disposable accounts using the approved account-management API.

Verify that the intended accounts no longer exist and that no unrelated account was changed.

Where the approved evidence design permits, verify that the corresponding test logon sessions are no longer enumerable. If session enumeration is unavailable within the approved privilege boundary, record NOT VERIFIABLE and obtain Human Authority disposition. Do not elevate or enable privileges merely to obtain this evidence.

### 13.4 Profile cleanup

Inspect profiles associated with the disposable accounts using the recorded SID-to-profile mapping.

If profile removal is required, use supported Windows profile-management mechanisms. Never manually delete profile directories under `C:\Users` or manually remove profile registry entries.

Any residual profile that cannot be safely removed using the approved mechanism must be documented and submitted for Human Authority disposition.

### 13.5 Test-root, evidence, and ACL cleanup

Preserve and verify required evidence before removing the dedicated test root.

Remove only the exact test-root path and artifacts recorded as created by the current Run ID. Do not use broad or recursive deletion against a parent directory or any path outside the dedicated test root.

Evidence retention or cleanup must follow the explicit authorization and evidence-retention decision. The ledger must not be stored only inside a test root that is scheduled for removal.

If an ACL was accidentally applied to a pre-existing path:

1. Stop immediately.
2. Preserve the current state and original captured security descriptor.
3. Identify the exact affected path and ACL entries.
4. Obtain Human Authority review and explicit restoration authorization.
5. Restore only from the captured original descriptor using the approved procedure.
6. Capture post-restoration evidence and verify the resulting descriptor.

Never improvise an ACL restoration or apply a guessed descriptor.

### 13.6 Cleanup status

Every run must record one cleanup status:

- **COMPLETE:** All required processes are stopped; all applicable handles are closed; only disposable accounts and artifacts created for the run have been removed or verified absent; account ownership and profile handling are verified or formally dispositioned; logon-session status is verified or formally dispositioned; test-root cleanup is verified; ACL restoration, if applicable, is verified; and residual-state evidence is preserved.
- **INCOMPLETE:** One or more cleanup actions failed, remain unverified, or require further disposition.
- **NOT STARTED:** No cleanup action has begun.
- **NOT APPLICABLE:** No state-changing action occurred and no test-created residual state exists.

Cleanup may be marked COMPLETE only when every applicable requirement in this section is verified or has an explicit Human Authority disposition that permits completion.

Cleanup status is independent of the identity result. A valid identity PASS may coexist with INCOMPLETE cleanup; such a run is reported as PASS / INCOMPLETE and is not accepted as completed work until the residual state is verified or dispositioned by the Human Authority.

RT-11 must not begin unless RT-10 is PASS and cleanup is COMPLETE, or any residual state has been explicitly dispositioned by the Human Authority, in addition to the other RT-11 authorization requirements.

## 14. Independent review and acceptance

The evidence package must be independently reviewed before Human Authority acceptance.

The reviewer must assess:

- Conformance with ID-15N and this specification.
- Correctness and completeness of the privilege boundary.
- Authorization coverage for ledger initialization, directory creation, file staging, evidence-location creation, ACL configuration, account provisioning, process launch, and cleanup.
- Validity and completeness of the resource ledger.
- Process-handle binding and inspector feasibility.
- Credential handling and account-provisioning controls.
- Baseline completeness and classification consistency.
- Distinct-SID pair-level PASS/FAIL logic.
- Completeness and integrity of raw evidence.
- Correct application of result, partial-run, and stop-condition rules.
- Separate identity result and cleanup status.
- Cleanup status and residual-state disposition.
- Limitations and credential-exposure statements.

Independent review of this specification or source code is not evidence that the test has been executed successfully.

The Human Authority alone determines whether the evidence is accepted and whether RT-10 is complete.

## 15. RT-11 dependency

RT-11 is the separate filesystem access-denial test defined by ID-15N and maps to GAP-02.

RT-11 may be considered for authorization only after:

- RT-10 has an accepted PASS identity result.
- RT-10 cleanup status is COMPLETE, or residual state has been explicitly dispositioned by the Human Authority.
- RT-11's own specification and execution package are independently reviewed.
- A separate explicit Human Authority authorization is issued for RT-11.

RT-10 PASS does not establish filesystem isolation and does not itself authorize RT-11.

## 16. ID-15N traceability and interpretation

| ID-15N requirement | RT-10 treatment |
|---|---|
| §5 — Safety and change control | Dedicated disposable scope, standard accounts, no unrelated data, no escalation, explicit authorization, stop conditions, and pre-change ACL capture |
| §5.4–5.5 — State-changing and ACL controls | Ledger initialization, directory/file/evidence creation, and ACL operations are separately authorized; original descriptors captured before changes; restoration only after review |
| §7.1 — RT-10 objective | Distinct local OS identities and process-token evidence |
| §7.2 — Privilege boundary | Elevated provisioning, approved ACL configuration, evidence inspection, and cleanup only as expressly permitted; process launch remains non-elevated |
| §7.3 — RT-10 procedure | Two accounts, bounded test processes, primary-token inspection, and evidence comparison |
| §7.3.5 and §12 — Thread identity safety | Retained as separate safety/stop-condition considerations; not substituted for RT-11 |
| §7.3.7 — Incomplete capture | One repeat may be considered only with explicit Human Authority authorization |
| §7.4 — Expected results | Different account SIDs; each process token carries its intended SID |
| §7.5 — Classification and limitations | Different SIDs required for PASS; same SID is FAIL; unauthorized privilege/group is FAIL; evidence limitations and interpretation boundaries retained |
| §8.2 — RT-11 prerequisite | RT-10 PASS and accepted evidence, plus cleanup and separate RT-11 authorization |
| §10 — Evidence | Run ID, test ID, date/time, operator, host, plan/harness hashes, authorization, servicing caveat, resource ledger, SIDs, process/token evidence, raw outputs, classification, cleanup proof |
| §11 and §13.5 — Cleanup | Bounded process termination, handle closure, supported account/profile cleanup, session verification/disposition, test-root removal, ACL restoration controls, residual-state verification |
| §12 — Stop conditions | Unexpected identity/privilege, out-of-scope access, ACL ambiguity, servicing/instability, evidence failure, loss of operator control |
| §13 — Acceptance and closure | Execution, independent evidence review, Human Authority acceptance, and final reporting are separate from document approval |
| §14 — Authorization | No account, process, directory, file, ACL, service, feature, or host changes authorized by this specification |
| §16 — Gap mapping | RT-10: GAP-01 independent OS identity; RT-11: GAP-02 direct filesystem isolation; RT-12: GAP-03 Runtime/resource isolation (limited sub-scope) |

### 16.1 Required interpretation in the final report

The final report must state that:

- A PASS applies only to the tested accounts, process instances, host configuration, and collected token properties.
- A PASS does not prove kernel isolation, administrator resistance, secure credential storage, complete Agent permission enforcement, or VM isolation.
- A PASS does not automatically close GAP-01.
- Credential copies may remain in operating-system/API-managed memory or related system artifacts as described in §6.3.
- Any NOT VERIFIABLE field, unresolved limitation, or residual state is explicitly listed with its Human Authority disposition.
- Document acceptance, execution authorization, execution result acceptance, and broader ID-15 closure are separate decisions.
- The identity result and cleanup status are separate fields; any PASS / INCOMPLETE condition is explicitly identified and is not represented as completed work.

## 17. Document status and pre-execution blockers

### 17.1 Current document status

This document is RT-10 v0.5. It has been published to the canonical GitHub repository, fetched back and verified, and is ACCEPTED BY HUMAN AUTHORITY as the final v0.5 specification.

This acceptance closes the RT-10 v0.5 document-review and publication stage only. It does not establish technical readiness, resolve the pre-execution gates in §17.2, authorize an RT-10 run, or constitute acceptance of any execution result.

### 17.2 Pre-execution gates

The following are deliberate pre-execution requirements. They do not prevent the specification from being reviewed as a design document, provided they remain explicit and are not represented as resolved:

1. Complete the exact Privilege Boundary Table for the selected host and implementation.
2. Establish the host-specific account, group, privilege, and token baseline.
3. Verify password policy, “Log on locally” user-right requirements, and Secondary Logon service prerequisites through read-only preflight.
4. Complete and independently review the credential-handoff design.
5. Document the basis for the chosen inspection path and the INCONCLUSIVE path on access denial; actual cross-account token-query feasibility is determined only during separately authorized execution.
6. If required, complete and independently review a feasible `DuplicateHandle` direction, access mask, ownership, transfer, and closure design.
7. Identify the harness language/runtime and prove the application-buffer zeroing method by design/code review.
8. Define the watchdog, timeout, and crash-recovery behavior.
9. Define exact setup paths, evidence parent, Run-ID evidence subdirectory, initial ACL capture, and effective-access verification.
10. Define exact API levels, structures, parameters, flags, and error handling for account provisioning and cleanup.
11. Complete the resource-ledger implementation and recovery procedure, including authorized initialization as the first state-changing operation.
12. Confirm the executable subsystem and launch viability without an unauthorized desktop/window-station ACL change.
13. Establish and document the servicing/pending-restart assessment and obtain Human Authority disposition of any known pending state before READY.

If any gate cannot be resolved without broadening ID-15N's authorized boundary, stop and return to the Human Authority. No implementation assumption may silently resolve a blocker.

### 17.3 Execution authorization

Execution remains NOT AUTHORIZED.

A separate written authorization must identify the exact host, Run ID, execution-package version/hash, approved privilege boundary, and each applicable state-changing operation, including:

- Resource-ledger initialization in the verified pre-existing evidence parent.
- Run-ID evidence-subdirectory creation.
- Test-root creation.
- Executable and synthetic-file staging.
- ACL configuration.
- Account provisioning.
- Process launch.
- Evidence inspection.
- Termination and cleanup.
- Any ACL restoration, if separately required.

Authorization for one operation does not imply authorization for another.

## 18. Documentation references

The following Microsoft documentation identifies the relevant Windows APIs and concepts. These references do not establish host-specific behavior or prove test success. The execution package must verify exact API contracts, parameters, access requirements, and behavior applicable to the selected implementation and target Windows version.

- `NetUserAdd`: https://learn.microsoft.com/windows/win32/api/lmaccess/nf-lmaccess-netuseradd
- `NetUserDel`: https://learn.microsoft.com/windows/win32/api/lmaccess/nf-lmaccess-netuserdel
- `NetUserGetInfo`: https://learn.microsoft.com/windows/win32/api/lmaccess/nf-lmaccess-netusergetinfo
- `CreateProcessWithLogonW`: https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw
- `OpenProcessToken`: https://learn.microsoft.com/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocesstoken
- `GetTokenInformation`: https://learn.microsoft.com/windows/win32/api/securitybaseapi/nf-securitybaseapi-gettokeninformation
- `DuplicateHandle`: https://learn.microsoft.com/windows/win32/api/handleapi/nf-handleapi-duplicatehandle
- `CloseHandle`: https://learn.microsoft.com/windows/win32/api/handleapi/nf-handleapi-closehandle
- `LookupAccountNameW`: https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-lookupaccountnamew
- `LsaGetLogonSessionData`: https://learn.microsoft.com/windows/win32/api/ntsecapi/nf-ntsecapi-lsagetlogonsessiondata
- `BCryptGenRandom`: https://learn.microsoft.com/windows/win32/api/bcrypt/nf-bcrypt-bcryptgenrandom
- `WaitForSingleObject`: https://learn.microsoft.com/windows/win32/api/synchapi/nf-synchapi-waitforsingleobject
- `GetExitCodeProcess`: https://learn.microsoft.com/windows/win32/api/processthreadsapi/nf-processthreadsapi-getexitcodeprocess
- `NetUserAdd` return codes and account-management requirements: https://learn.microsoft.com/windows/win32/api/lmaccess/nf-lmaccess-netuseradd
- Windows user rights assignment: https://learn.microsoft.com/windows/security/threat-protection/security-policy-settings/user-rights-assignment
- Windows access tokens: https://learn.microsoft.com/windows/win32/secauthz/access-tokens

---

**End of Document — TOS-ID-15-RT10-TS-001 v0.5**
