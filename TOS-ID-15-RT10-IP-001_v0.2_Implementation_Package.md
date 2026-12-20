# TOS — ID-15 / RT-10 — Harness Implementation Package

**Document ID:** TOS-ID-15-RT10-IP-001  
**Version:** 0.2  
**Status:** ACCEPTED — DOCUMENTARY PACKAGE BASELINE ONLY — IMPLEMENTATION NOT AUTHORIZED  
**Project / Workstream:** TOS — ID-15 / RT-10 / Gate 12  
**Prepared:** 2026-12-17; HA decision reconciliation: 2026-12-20  
**Baseline design:** TOS-ID-15-RT10-HD-001 v0.4  
**Controlling specifications:** RT-10 v0.5; ID-15N v1.0  
**Repository:** Sadeghsaadat7/T.OS-project-  
**Latest main HEAD re-verified:** 02f720a672d77f14c49c9f8c6a0793003f8123c6 (2026-12-20)  
**Implementation state:** NO HARNESS SOURCE CODE CREATED  
**Execution state:** NOT EXECUTED
**Revision basis:** Claude independent security review received 2026-12-17; findings reconciled in §16; Human Authority `LAUNCH_UNKNOWN` Option B disposition recorded in §6.6 on 2026-12-20

---

## 1. Purpose and decision requested

This package converts the accepted v0.4 Harness design into a bounded, implementation-oriented proposal. It identifies a recommended language/toolchain, component boundaries, API contracts, candidate data structures, timeout values, test boundaries, and unresolved decisions that must be closed before source implementation can safely begin.

It is a planning artifact only. It does not amend or supersede RT-10 v0.5, ID-15N v1.0, or Harness Design v0.4. It does not prove host feasibility, Gate 12 readiness, ARM64 toolchain availability, account provisioning feasibility, or effective access to any host object.

**Decision requested from Human Authority:** review the recommendations and decide which proposed implementation choices may become binding. In particular, the credential handoff and Resource Ledger access model require an explicit decision because the current authorization prohibits ACL changes.

## 2. Authority and scope

The current bounded authorization permits work in the GitHub repository to prepare the implementation package and, after any required approval, implement the Harness source package.

The following remain outside scope and are not authorized:

- Any change to the Windows host, its configuration, policies, services, user rights, accounts, directories, files, or persistent state.
- Any ACL/DACL change, including a security-descriptor change to an existing host object. This package conservatively treats assigning a custom DACL to a newly created IPC object as an ACL operation too; no such code is authorized under the present boundary.
- Installation or modification of a compiler, SDK, runtime, package, driver, or other host component.
- Creation of accounts, generation or transfer of credentials, creation of pipes or test directories on the host, process launch, token inspection against live test processes, cleanup, or any RT-10 / RT-11 execution.
- Merge to `main`, publication as an accepted implementation, or declaration of Gate 12 passage.
- Any fallback that uses `SeDebugPrivilege`, PID-only process reopening, `DuplicateHandle`, or an unreviewed launch API.

All implementation source code must remain inert until a separate execution authorization defines the exact host, package version/hash, Run ID, privilege contexts, and permitted state-changing operations.

## 3. Baseline evidence and reconciliation

The following sources were fetched from GitHub `main` for this package:

| Source | Version | Git blob SHA |
| --- | --- | --- |
| Harness Minimal Design | v0.4 | `d848b413d77edd178b2abc63c472c5e645329496` |
| RT-10 Windows OS Identity Enforcement Test Specification | v0.5 | `a716a8c1764d970512a85f6cdf6557b95a450dd4` |
| ID-15N Minimum Runtime Isolation Test Plan | v1.0 | `e457ba34a7d556526e495f2534dff6d874860f58` |

At the time of the original package preparation, the repository main HEAD was `438103ae1d15f04b1cf829ff6fc6196206634b36`; the AOG/Registry conflict described in the historical preparation record is superseded. Current reconciliation on 2026-12-20 re-fetched `main` at `02f720a672d77f14c49c9f8c6a0793003f8123c6`. AOG-001 v0.0.8 is the accepted current governing guide (blob `8b024bf078e803e72a5fae6a2a9398801d59d289`); DPCS-001 v1.2 is the accepted current cross-project standard (blob `fa8ffe9cd4616402c3dcf33fcf9b1480eda74317`). The three controlling RT-10 source files were re-fetched from current `main` and their blob SHAs remain: HD-001 v0.4 `d848b413d77edd178b2abc63c472c5e645329496`, RT-10 v0.5 `a716a8c1764d970512a85f6cdf6557b95a450dd4`, and ID-15N v1.0 `e457ba34a7d556526e495f2534dff6d874860f58`. The current IP-001 v0.2 branch HEAD before this P0 decision update was `a7df4ac3c5c78fcef9ab69d672e17e4bc8454eb8`; comparison with `main` is diverged, 11 commits ahead / 8 behind. No rebase, merge, or main-branch write was performed. This package remains documentary only and contains no source implementation or RT-10/RT-11 execution evidence.

Historical commit and policy descriptions elsewhere in this document remain time-bound records. They do not override the current source pointers above.

## 4. Recommended implementation technology

### 4.1 Recommendation: native C++20 / Win32, ARM64 target

**Recommended candidate:** native C++20 console applications using the Windows SDK and Microsoft C++ (MSVC) toolchain, targeting ARM64.

Reasons:

1. The required operations are direct Win32 / Windows security API calls. Native C++ avoids an additional managed runtime dependency and allows explicit ownership of Win32 handles and mutable credential buffers.
2. Windows on Arm supports native C/C++ Win32 applications and native ARM64 development toolchains. Microsoft documents native Arm64 Visual Studio support and ARM64 targeting.
3. The Windows CNG API provides `BCryptGenRandom`; Microsoft security guidance recommends `SecureZeroMemory` for clearing secret buffers.
4. RAII wrappers can make process, thread, token, pipe, timer, and file-handle ownership explicit, while preserving direct access to raw API return values and error codes.

This is a technology recommendation, not proof that a suitable compiler/SDK is installed or available on the target device. No host inspection or installation is included in this package.

**Candidate build baseline:** C++20, Unicode (`UNICODE` / `_UNICODE`), Windows SDK headers and libraries, MSVC ARM64 target. For native ARM64 development, Microsoft documents Visual Studio 2022 17.4 or later; the precise supported SDK/toolset version must be frozen in the build manifest before implementation. If cross-compiling from x64, the toolchain version and ARM64 target configuration must be independently pinned.

### 4.2 Rejected as primary implementation choices

| Candidate | Disposition | Reason |
| --- | --- | --- |
| PowerShell 7 | Not recommended for the Harness core | Convenient for orchestration, but managed string/buffer behavior and implicit runtime semantics complicate strict credential lifetime and handle ownership. Existing PowerShell availability is not a substitute for API-level evidence. |
| Python | Not recommended for the Harness core | Adds interpreter/runtime and FFI dependencies; secret handling and exact native handle ownership become less direct. Existing Python availability does not establish an appropriate Windows ARM64 deployment package. |
| C# / .NET | Viable alternative, not selected as first choice | .NET supports native ARM64, but the ID-15N servicing caveat records a .NET rollup as InstallPending. A managed-runtime dependency would require a separate servicing disposition and runtime baseline. |
| Rust | Not selected | Can provide strong ownership abstractions, but introduces a separate toolchain and dependency/version review. No evidence establishes that it reduces this particular Win32/API integration risk over native C++. |

### 4.3 Build reproducibility requirements

Before implementation acceptance, record:

- Exact Visual Studio / MSVC toolset version and Windows SDK version.
- Compiler target architecture and binary machine type (ARM64).
- C++ language standard and compiler/linker flags.
- Source revision, dependency inventory (preferably zero third-party runtime dependencies), and build command.
- Debug/release configuration and reproducible build limitations.
- SHA-256 for every produced executable.
- Static analysis and compiler warning policy.
- Evidence that no unsupported or emulated binary was accidentally selected.

No build command is executed as part of this package.

## 5. Proposed component layout

The preferred logical separation from v0.4 is retained. The first implementation should use separate executables for distinct trust roles; Inspector remains in-process with Launcher.

| Component | Proposed artifact | Execution context | Responsibility |
| --- | --- | --- | --- |
| Provisioner | `tos_rt10_provisioner.exe` | Elevated only during a separately authorized run | Create and later remove only the two Run-ID-scoped disposable accounts; produce credentials; record account/SID facts. Never launch the payload. |
| Launcher + Inspector | `tos_rt10_launcher.exe` | Standard, non-elevated | Receive the approved credential handoff, call `CreateProcessWithLogonW`, retain original process/thread handles, query token/process evidence, coordinate bounded inspection. |
| Payload | `tos_rt10_payload.exe` | Standard, non-elevated target account | Harmless console process; no network, persistence, privilege change, unrelated file access, or configuration change; independent bounded self-exit. |
| Watchdog | `tos_rt10_watchdog.exe` | Standard, non-elevated; independent of Launcher lifetime | Verify the intended process instance using PID plus creation time; perform only the explicitly approved bounded recovery/reporting action. No identity inspection and no privilege escalation. |
| Shared native library | `tos_rt10_common.lib` | Linked into the above | RAII handle wrappers, typed API results, Run-ID validation, serialization, hashing, redaction, and common error classification. |

A component may not silently inherit another component's authority. The Provisioner must not launch the Payload. The Launcher must not elevate itself. Inspector must remain in-process and use the retained original process handle. A separate elevated Inspector and `DuplicateHandle` path remain excluded.

## 6. Win32 API contracts proposed for implementation

The following contracts translate v0.4 §§6–7 and RT-10 v0.5 into candidate implementation details. Exact SDK declarations and access requirements must be checked against the pinned SDK during implementation review.

### 6.1 Account provisioning and cleanup

- Candidate create API: `NetUserAdd`, local server name `NULL`, information level 1 (`USER_INFO_1`), privilege `USER_PRIV_USER`.
- Candidate delete API: `NetUserDel`, restricted to the exact Run-ID-created account names and verified SIDs.
- Candidate group inspection: `NetUserGetLocalGroups` / `NetLocalGroupGetMembers` or equivalent read-only account/group APIs.
- Do not add accounts to Administrators or any other privileged group.
- Do not modify password policy, local security policy, user rights, services, group policy, unrelated accounts, or ACLs.
- Do not assume default group membership: capture and validate the actual group membership after provisioning. Any deviation from the approved standard-user baseline is a stop condition.
- Capture the resulting SID and independently resolve the account name/SID mapping before any process launch.
- Exact account flags, password policy compatibility, name construction, error mapping, and cleanup idempotency remain to be frozen against RT-10 and the target Windows version.

The APIs above are candidates only. No account API is called by this package.

### 6.2 Credential generation and lifetime

- Candidate generator: `BCryptGenRandom(NULL, buffer, length, BCRYPT_USE_SYSTEM_PREFERRED_RNG)`.
- Use a fixed-size mutable byte/UTF-16 buffer with documented capacity and ownership. Generate bytes first, then map to an approved password character set using unbiased rejection sampling; do not use modulo reduction without bias analysis.
- Password length and character-set policy must be compatible with the read-only host password-policy preflight. No password-policy change is permitted.
- Use `SecureZeroMemory` on every owned secret buffer on success and every failure path.
- Do not convert secrets to immutable managed strings, command-line arguments, environment variables, files, logs, crash diagnostics, screenshots, or evidence.
- Application-buffer zeroization does not prove erasure of OS/API copies, LSASS/Secondary Logon memory, paging, hibernation, or crash dumps.
- **Named-pipe residual:** application zeroization cannot erase bytes already copied into the kernel-managed pipe buffer or other OS/API-internal copies. The protocol must minimize credential residence time and document this residual exposure; no claim of complete credential erasure is permitted.

The APIs above are candidates only. No account API is called by this package.

### 6.3 Launch

Candidate API: `CreateProcessWithLogonW`.

Proposed parameter constraints:

- `lpApplicationName`: non-NULL, fully qualified path to the approved Payload.
- `lpCurrentDirectory`: explicit fully qualified working directory; must be verified accessible to the target account before launch.
- `dwLogonFlags`: proposed `0`; do not set `LOGON_NETCREDENTIALS_ONLY`. Do not set `LOGON_WITH_PROFILE` unless an independently justified requirement and Human Authority decision establish its necessity.
- `lpCommandLine`: mutable buffer containing only non-secret Run-ID and bounded-deadline metadata; never a password.
- `lpEnvironment`: NULL unless a separately reviewed explicit environment-block policy requires otherwise.
- `STARTUPINFO`: initialize `cb`; do not pass inherited standard handles unless each handle and inheritance flag is explicitly justified and reviewed. The desktop/window-station behavior must remain consistent with v0.4 §8.
- Preserve the returned original `hProcess` and `hThread`; record PID and process creation time. Close handles through one owner-controlled cleanup path.
- Capture the BOOL result and `GetLastError()` immediately on failure. A successful API return is launch evidence only, not an identity PASS.

The official API documentation notes that `CreateProcessWithLogonW` returns before process initialization necessarily completes, and that the application must ensure the target account can access the applicable window station and desktop. This reinforces the v0.4 requirement for per-account effective-access verification before launch.

### 6.4 Process and token inspection

- Use the retained original process handle for normal inspection.
- `GetProcessTimes`: bind creation time to the process instance.
- `QueryFullProcessImageNameW`: capture the actual image path.
- `WaitForSingleObject(hProcess, 0)`: interpret `WAIT_TIMEOUT`, `WAIT_OBJECT_0`, `WAIT_FAILED`, and unexpected values exactly as v0.4 §9.1 specifies.
- `GetExitCodeProcess`: supplemental only; exit code 259 alone is not proof that the process remains active.
- `OpenProcessToken(hProcess, TOKEN_QUERY, ...)`: proposed query-only token access. Do not request token modification, duplication, or assignment rights.
- `GetTokenInformation`: collect required classes `TokenUser`, `TokenGroups`, `TokenPrivileges`, `TokenType`, `TokenIntegrityLevel`, `TokenElevation`, and `TokenElevationType`; collect supporting classes from v0.4 §11 where available.
- Use the documented two-call buffer-sizing pattern where applicable; record raw API result, returned byte count, error, and parsed interpretation separately.
- Close token handles immediately after capture. Do not reopen the process by PID for normal inspection.

### 6.5 Watchdog, Launcher failure, and bounded recovery

The v0.4 design requires a watchdog independent of Launcher lifetime. Claude's review identified that a watchdog which receives PID and creation time only after `CreateProcessWithLogonW` returns cannot supervise a call that has not returned, and cannot act on a Payload whose process-instance record was never durably bound.

**Candidate watchdog model — NOT APPROVED:**

1. Start the watchdog before the launch-call guard point, so it can observe the Launcher lifecycle independently of the launch result.
2. Make the Launcher process the first watchdog supervision target for a hung or failed launch call. This avoids assuming that a standard-user watchdog can open or terminate a process running under a different test account.
3. Any watchdog action requiring `PROCESS_TERMINATE` against Launcher is a separate privilege-boundary decision and is not authorized by this package. No `TerminateProcess` operation may be implemented or performed unless Human Authority separately approves the exact target, right, trigger, and failure behavior.
4. If the launch call returns successfully, bind the returned original process handle, PID, and `GetProcessTimes` creation time to the Run record before normal Payload supervision. PID alone is never sufficient.
5. If the call does not return by its guard deadline, record `LAUNCH_RESULT = INCONCLUSIVE (call not returned)` as `LAUNCH_UNKNOWN`. Under the Human Authority decision recorded 2026-12-20, this is a terminal, non-recoverable state within the same Run ID: do not retry, perform cleanup, record PASS, or continue that Run ID. Any actual occurrence requires a separate Human Authority disposition. Do not use `TerminateThread`.
6. A worker-thread + bounded main-thread wait is only a candidate containment structure. Terminating the worker thread is prohibited. Terminating the whole Launcher would not, on current evidence, prove cancellation of any service-side process creation; therefore it is not yet an accepted resolution.
7. A late-created Payload might not enter its own startup code, or could remain blocked in loader initialization before checking its absolute deadline. This residual case is not proven bounded by a self-exit check.
8. If the intended Payload process cannot be independently identified and safely supervised after a launch-call timeout, report the residual state and stop. No PID-only discovery, `SeDebugPrivilege`, `DuplicateHandle`, cross-account reopen assumption, or unreviewed launch API is allowed.

**Current conclusion:** no complete, evidence-supported strategy has yet been established that both bounds the synchronous launch call and accounts for every possible late-created Payload. IP-10 therefore remains BLOCKED. The watchdog model above is a candidate for P1/P2 design work, not a solved design and not implementation permission.

The watchdog's exact start order, ownership, rights, crash behavior, process-instance binding, and recovery target remain open. No recovery termination action is authorized.

### 6.6 Human Authority disposition of `LAUNCH_UNKNOWN` — 2026-12-20

Human Authority accepted **Option B — Conditional Acceptance of `LAUNCH_UNKNOWN` as a terminal INCONCLUSIVE state**, limited to documentary/flow-control classification and subject to these binding conditions:

1. `LAUNCH_UNKNOWN` is terminal and non-recoverable within the same Run ID.
2. It prohibits retry, cleanup, and PASS.
3. It does not resolve IP-10 and contributes no evidence toward Gate 12.
4. Any actual occurrence requires a separate Human Authority disposition.

This classification does not prove that no Payload process exists or may appear later, contain uncontrolled execution, resolve synchronous launch-call boundedness, authorize continuation, or constitute a security-risk acceptance. It is not an IP-10 solution. Gate 12 remains BLOCKED — NOT PROVEN. No retry, cleanup, PASS, implementation, account operation, ACL change, process launch, test, or other technical action is authorized by this disposition.

**Terminology boundary:** This Option B concerns only the classification of `LAUNCH_UNKNOWN`. It does not select or alter any credential-handoff option in §8; the temporary Option C credential-handoff blocker remains separate and unchanged.

## 7. Proposed deadline values — for Human Authority decision

v0.4 requires numeric values but does not select them. This package continues to propose, but does not approve:

| Deadline | Proposed value | Rationale |
| --- | ---: | --- |
| `D_inspect` | 15 seconds | Candidate bound for launch initialization, process binding, token query and evidence capture. |
| `D_watchdog` | 30 seconds | Candidate further interval for watchdog verification/reporting or a separately authorized recovery action. |
| `D_payload` | 45 seconds | Candidate independent Payload self-exit limit. |

Relationship: `0 < D_inspect < D_watchdog <= D_payload`.

These are engineering proposals, not measured host timings or validated thresholds. They must not become binding until Human Authority approval and independent review.

**Clock-origin issue:** v0.4 defines T0 as successful process creation. The earlier `T0_guard` sample (QPC immediately before entering `CreateProcessWithLogonW`) is not equivalent to v0.4 T0; adopting it changes the deadline semantics, although conservatively. It must be treated as an explicit proposed amendment and cannot be silently implemented as if v0.4 already allowed it. Keep actual process-creation FILETIME and QPC samples separate; never compare FILETIME directly with QPC ticks.

**Launch-call boundedness remains unresolved:** `CreateProcessWithLogonW` is synchronous. The v0.4 deadlines do not bound a call that has not returned because no successful-process-creation T0 exists yet. A worker thread, timeout wait, Launcher termination, or Payload self-exit does not by itself prove that a late server-side process creation cannot occur or that a late Payload will reach its self-exit code. No unbounded wait, automatic retry, arbitrary thread termination, or unreviewed fallback is permitted. IP-10 remains a blocker pending an independently reviewed failure-path design and Human Authority disposition.

## 8. Credential handoff — blocking design decision

v0.4 names an elevated Provisioner as credential producer, a non-elevated Launcher as consumer, and a local one-shot named pipe as the candidate transport. The required pipe DACL, client/server authentication, framing, replay prevention, error handling, and zeroization remain open.

**Security framing:** every named pipe has a security descriptor. Passing a NULL security-attributes pointer selects the system default descriptor; it does not create a descriptor-free or "no ACL" pipe. The Microsoft documentation reviewed by Claude states that the default descriptor grants read access to Everyone and the anonymous account. Therefore, a default-security named pipe is not an acceptable credential channel.

A custom DACL on the transient pipe appears necessary for a defensible named-pipe implementation. The current Human Authority scope excludes ACL changes, and this package continues to apply the conservative interpretation that assigning a custom DACL to a newly created IPC object is an ACL operation. No pipe implementation or use is authorized.

**Claude review findings requiring P1 contract work if Option A is later considered:**

- A DACL can exclude other accounts but cannot distinguish separate processes that share the same user SID. The same-user malware threat must be explicitly included or excluded; if it remains in scope, the reviewed Option A design may be insufficient.
- The pipe DACL must use individual access rights. Avoid `FILE_GENERIC_WRITE` because the review identifies the `FILE_APPEND_DATA` / `FILE_CREATE_PIPE_INSTANCE` mapping as a risk requiring exact access-mask design.
- Candidate hardening controls include first-instance creation, local-only client rejection, a single-instance bound, and peer verification using both process ID and process creation time. These are design candidates, not a complete authentication proof.
- Logon-SID relationship between elevated and standard tokens, mandatory integrity-label behavior, exact principal selection, and cross-session behavior remain unresolved and must not be assumed.
- The server must not impersonate the client. Client SQOS/identification-level behavior requires exact API documentation and independent review.
- Application buffer zeroization cannot erase kernel pipe buffers or OS/API copies; minimize exposure duration and state this limitation.

**Stop condition:** do not implement or use the named-pipe credential transport under the current authorization. Do not substitute a default-DACL pipe, file, environment variable, command line, or undocumented channel.

**Current working disposition:** Option C is retained temporarily for the credential-handoff decision only: defer the integrated Provisioner/Launcher credential path while the design is corrected. This is not a permanent rejection of credential-handoff Option A and does not grant an ACL exception. Human Authority has not approved any pipe DACL, principal, access mask, or ACL operation. This credential-handoff Option C is distinct from the separately accepted Option B classification for `LAUNCH_UNKNOWN` in §6.6.

If Option A is later considered, it requires a separate, exact Human Authority decision limited to the new transient pipe object, naming the operation, exact principal(s), individual access rights, lifetime, cleanup, and residual same-user threat boundary. It does not authorize changes to any pre-existing filesystem, Window Station, desktop, or other host ACL.

Option B is not presumed safer. Candidate alternatives involving files, registry, environment, DPAPI storage, sections, mailslots, RPC, or ALPC also require a security-descriptor/access-control decision or add unreviewed machinery. Human-mediated entry would change the credential-generation and operator-risk model and requires its own design and explicit approval. No alternative is selected.

## 9. Resource Ledger — blocking access-model decision

v0.4 requires the Resource Ledger to be initialized as the first state-changing operation, stored in a pre-existing authorized evidence parent outside disposable profiles, the test root, and the repository. It must record intent before every state-changing operation and outcome immediately afterward.

**Record-model clarification:** the ledger must distinguish a pre-operation intent record from a post-operation outcome record. For launch, the pre-call record can record Run ID, approved executable identity/hash, intended account/SID, guard timestamp/deadline metadata, and operation intent; it cannot truthfully contain a PID or process creation time that does not yet exist. Only after a successful return can the Launcher append the returned PID and the actual process creation FILETIME obtained from the retained process handle.

**Unresolved crash window:** if process creation succeeds but the Launcher crashes or loses control before the post-launch binding record is durably committed, the ledger will contain intent without a process-instance binding. The current design does not establish a safe recovery method for this case. Do not infer the process from PID alone, scan for a likely process, or assume the watchdog can open a cross-account process. The crash window remains an explicit blocker.

A JSON Lines record format with monotonically increasing sequence numbers and a SHA-256 previous-record hash remains a candidate. It is tamper-evident against accidental corruption, not cryptographic proof against an actor able to rewrite the whole file. The design still needs a single-writer or explicitly serialized append model, durable flush semantics, corruption detection, and crash recovery.

A cross-account access problem remains: the elevated Provisioner and non-elevated Launcher may need to append to the same ledger, but the exact pre-existing evidence-parent permissions and authorized access model have not been established. No shared directory creation or ACL modification is authorized.

**Stop condition:** do not create a ledger, directory, or evidence file on the host. Do not assume both security contexts can write to the selected path. The exact pre-existing evidence parent and write model must be established through a separately authorized read-only preflight and Human Authority disposition. The ledger design is not implementation-ready.

## 10. Paths, payload and evidence contract

No host path is selected or verified in this package. The execution package must later bind:

- Fully qualified Payload executable path.
- Explicit working directory.
- Existing evidence parent and Run-ID child path.
- Approved staging source and destination.
- Expected file hashes and ARM64 machine type.
- Exact path-access checks for both disposable accounts.
- Window Station/desktop mapping and effective-access evidence.

Payload behavior is deliberately minimal: initialize, record only permitted non-secret diagnostic state, wait until the absolute bounded self-exit deadline, and exit. It must not access network, personal folders, credentials, TOS files, unrelated system locations, or create persistence.

Evidence must preserve raw API return values and errors separately from parsed results. No password, credential buffer, or secret-derived value may appear in the ledger or evidence. Hashes, SIDs, account names, timestamps, process IDs, creation times, executable paths, and token fields are recorded only as required by RT-10 and under the approved evidence boundary.

## 11. Proposed repository layout

No source files are created by this package. Once all blockers are dispositioned and implementation is separately authorized, the proposed source layout is:

```text
rt10-harness/
  CMakeLists.txt
  README.md
  build/
    toolchain-manifest.md
  include/
    rt10/
      api_result.hpp
      handle.hpp
      run_context.hpp
      ledger.hpp
      evidence.hpp
  src/
    common/
    provisioner/
    launcher/
    inspector/
    payload/
    watchdog/
  tests/
    unit/
    api-contract/
  docs/
    implementation-package.md
```

Tests must use mocked API boundaries for unit-level behavior. No test may create local accounts, change ACLs, create host directories/pipes, launch the actual Payload, inspect live cross-account tokens, or perform cleanup unless a separate execution authorization explicitly permits the exact operation. A passing mock/unit test cannot prove Windows host feasibility or Gate 12.

## 12. Implementation sequence and acceptance gates

| Stage | Work | Entry condition | Exit evidence |
| --- | --- | --- | --- |
| P0 — Package decision | Human Authority reviews language, architecture, timing, credential handoff, ledger model, and review-derived blockers | This package v0.2 | Recorded HA disposition for every blocking decision |
| P1 — Detailed API contract | Freeze structures, flags, access masks, peer verification, error mapping, resource ownership, serialization, and crash paths | P0 decisions accepted | Reviewed API contract and privilege-boundary table; IP-02/IP-03/IP-05/IP-10 remain gated |
| P2 — Independent design review | Independently review credential handoff, watchdog, launch-call failure path, ledger crash window, buffer lifecycle, and process-instance binding | P1 complete | Independent review findings and disposition; no unresolved critical security finding |
| P3 — Source implementation | Implement only the accepted package; no host execution | Separate explicit implementation authorization naming package/version/branch | Source diff, code review, static analysis and unit-test evidence |
| P4 — Build verification | Build the exact ARM64 artifacts in an approved build environment | P3 source complete; build environment authorized | Toolchain manifest, build logs, binary machine-type evidence and SHA-256 hashes |
| P5 — Execution readiness | Complete read-only preflight, servicing disposition, path and account feasibility plan | P4 accepted; all v0.4 gates dispositioned | Readiness report; no automatic transition to execution |
| P6 — RT-10 execution | Run only the exact authorized Run ID and operations | Separate explicit execution authorization | Raw evidence, outcome classification, cleanup and HA disposition |

A stage does not pass by drafting alone. No stage implies permission for the next stage.

## 13. Open decisions and blockers

| ID | Decision / blocker | Current state | Required owner/action |
| --- | --- | --- | --- |
| IP-01 | Language/toolchain | C++20/MSVC ARM64 conditionally accepted as an architecture direction only; exact toolchain/SDK versions and host availability remain unverified; no installation or build authorized | Later documentary version pinning and evidence; no host inspection/install under current scope |
| IP-02 | Credential handoff | Option C temporarily retained; default pipe is unsafe; any pipe has a descriptor; same-user threat and exact DACL remain unresolved | Human Authority decides whether to consider a precisely scoped Option A exception; no ACL action now |
| IP-03 | Resource Ledger cross-context access and crash window | Pre-launch intent cannot contain future PID/creation time; post-launch append leaves a crash window; shared writer model/path unverified | Define durable two-phase record/recovery model and separately authorize read-only path preflight; no host changes |
| IP-04 | Deadline values | Proposed 15s / 30s / 45s values NOT APPROVED; unmeasured and non-binding | Retain as unapproved proposals; any future values require separate evidence and independent review |
| IP-05 | Watchdog recovery rights / Launcher supervision | Payload-only watchdog cannot supervise a launch call that has not returned; Launcher-target model is only a candidate; exact rights and termination boundary unresolved | P1/P2 review; separate HA authorization for any termination right/action |
| IP-06 | Account API details | NetUserAdd/NetUserDel candidates; exact flags, group baseline and cleanup semantics open | Freeze against RT-10 and SDK documentation |
| IP-07 | ARM64 build toolchain | Availability/version unknown | No host inspection/install under current scope; define approved build environment |
| IP-08 | Servicing caveat | ID-15N records .NET rollup InstallPending; current disposition not evidenced in this package | Human Authority disposition before READY, even if C++ removes runtime dependency |
| IP-09 | Path/effective access | No exact paths or per-account effective-access evidence | Later read-only preflight and post-provisioning checks under separate authorization |
| IP-10 | Launch-call boundedness / deadline origin | Synchronous call; T0_guard differs from v0.4 T0; late process creation and loader-init hangs remain unresolved. `LAUNCH_UNKNOWN` is terminal INCONCLUSIVE under §6.6 but does not solve this blocker | Independent failure-path design and explicit HA disposition; no arbitrary thread termination or automatic retry |

## 14. Explicit non-claims

This package does not claim:

- That the proposed C++ toolchain exists on the user's host.
- That any ARM64 binary has been built or run.
- That any API call has been executed on the host.
- That the named-pipe credential channel or Resource Ledger access model is secure or feasible.
- That the two disposable accounts can access the Payload, evidence path, Window Station, or desktop.
- That RT-10 is READY, that Gate 12 has passed, or that RT-10 / RT-11 has been executed.
- That any source code, tests, or build artifacts have been created.

## 15. Human Authority disposition record

**Package status:** ACCEPTED — DOCUMENTARY PACKAGE BASELINE ONLY — Human Authority decision 2026-12-20. The decisions below are the Human Authority's bounded P0 dispositions recorded on 2026-12-20. They do not establish implementation readiness or authorize source implementation, host activity, or RT-10/RT-11 execution.

| Item | Proposed disposition | Human Authority decision — 2026-12-20 |
| --- | --- | --- |
| C++20 / MSVC / ARM64 | Recommended | **CONDITIONALLY ACCEPTED — ARCHITECTURE DIRECTION ONLY.** This is not approval of exact compiler/SDK versions, host availability, installation, build, or execution. |
| Component split in §5 | Recommended | **ACCEPTED AT LOGICAL ARCHITECTURE LEVEL.** Provisioner, Launcher/Inspector, Payload, and Watchdog separation is accepted as the design structure; Watchdog mechanism, authority, rights, and failure behavior remain unresolved under IP-05/IP-10. |
| API contracts in §6 | Candidate for detailed contract | **NOT APPROVED FOR DETAILED CONTRACT FINALIZATION.** It may be considered as P1 documentary work only after the remaining blockers and dependencies are resolved and the next scope is explicitly authorized. |
| D_inspect 15s / D_watchdog 30s / D_payload 45s | Proposed only | **NOT APPROVED.** Values remain unmeasured proposals and are not binding deadlines. |
| Credential handoff | Option C temporarily retained as the current working blocker; no permanent option selected | **OPTION C RETAINED AS A BLOCKER.** No credential transport, pipe, DACL, ACL exception, alternative channel, or credential operation is selected or authorized. IP-02 remains OPEN / BLOCKED. |
| Resource Ledger model | Two-phase intent/outcome distinction clarified; cross-context writer and crash recovery remain open | **CONDITIONALLY ACCEPTED AT CONCEPTUAL MODEL LEVEL ONLY.** Preserve separate pre-operation intent and post-operation outcome records. No implementation or host ledger creation is approved; cross-context writer, durable persistence, and crash recovery remain unresolved under IP-03. |
| Independent review before source implementation | Required; Claude review received, with limitations and unresolved items in §16 | **ACCEPTED AS A MANDATORY PRE-IMPLEMENTATION GATE.** A complete independent review of the controlling design and unresolved failure/security paths is required before any source implementation authorization. Prior Claude review limitations in §16 remain applicable and must not be represented as full clearance. |

**Decision interpretation and retained blockers — 2026-12-20:**

- **IP-01:** C++20/MSVC/ARM64 is accepted only as the architecture direction. Exact toolchain selection, SDK/compiler version pinning, availability and host compatibility remain unverified.
- **IP-02:** Credential handoff remains BLOCKED under temporary Option C. No named pipe, default/custom DACL, ACL exception, file/environment/registry/other transport, or credential handling is authorized.
- **IP-03:** The conceptual two-phase Resource Ledger record model is accepted; cross-context access, single-writer/serialization, durable flush, and the post-launch/pre-binding crash window remain unresolved. No host ledger, directory, or evidence file may be created under this decision.
- **IP-04:** The proposed 15/30/45-second values are not approved and must not be treated as selected deadlines.
- **IP-05:** The logical component split is accepted, but Watchdog mechanism, process rights, supervision boundary, and recovery behavior remain unresolved. No termination right or action is authorized.
- **IP-10:** Remains BLOCKED. The terminal `LAUNCH_UNKNOWN` classification in §6.6 is not a bounded-launch solution and provides no Gate 12 evidence.
- **P1 boundary:** Detailed API-contract work is not approved to begin now. It may be proposed only after the remaining P0 blockers/dependencies have been resolved and a separate bounded scope is authorized.

**Global non-authorization boundary:** These documentary decisions do not authorize source implementation, code changes beyond this bounded document update, build/install, host inspection or modification, ACL/account operations, credential generation/transfer, process launch, tests, cleanup, RT-10/RT-11 execution, Collector approval, Gate 12 passage, branch merge/rebase, or publication to `main`.

**Current gate state:** Gate 12 remains BLOCKED — NOT PROVEN; Collector NOT APPROVED; RT-10/RT-11 NOT EXECUTED.

**One next action — Project Designer / Coordinator:** prepare a bounded dependency-resolution plan for IP-02, IP-03, IP-05 and IP-10, without beginning implementation or P1 API-contract finalization. Any independent Claude review or further technical/documentary scope remains subject to Human Authority authorization.

## 16. Independent security review reconciliation — 2026-12-17

**Review source:** Claude — *TOS ID-15 / RT-10: Independent Security Review of Credential Handoff and Launch Failure Handling*, supplied by Human Authority on 2026-12-17. Review was read-only. Claude reviewed IP-001 v0.1, HD-001 v0.4, and selected Microsoft Learn pages. Claude explicitly did not re-read RT-10 v0.5 or ID-15N v1.0 directly, did not re-retrieve several API claims, and performed no tests. The review is independent input, not acceptance or authorization.

### 16.1 Adopted documentary corrections

1. Clarified that every named pipe has a security descriptor; NULL selects the default descriptor, not an ACL-free object.
2. Recorded the default descriptor's Everyone/anonymous read exposure as the reason a default pipe is prohibited.
3. Added the same-user process limitation: a DACL cannot distinguish processes sharing the same user SID.
4. Added the need for individual pipe access rights, peer verification using PID plus creation time, first-instance/local-only/single-instance hardening candidates, and explicit framing/replay/impersonation design.
5. Added the kernel-managed pipe-buffer zeroization limitation.
6. Clarified that v0.4 T0 is successful process creation; T0_guard is a proposed semantic change requiring explicit acceptance.
7. Corrected the Ledger model so pre-operation intent and post-operation outcome are separate records; PID and creation time can only be bound after successful process creation.
8. Recorded the crash window between successful process creation and durable process-instance binding.
9. Added the distinction between a Payload watchdog and a watchdog that supervises Launcher while a synchronous launch call has not returned.

### 16.2 Findings retained as unresolved — not silently accepted as design

- Elevated/standard account relationship and shared logon SID: UNRESOLVED.
- Same-user malware threat boundary: Human Authority decision required.
- Mandatory integrity-label behavior for High-IL/Medium-IL communication: UNRESOLVED.
- Exact SQOS/impersonation defaults and peer-authentication sufficiency: require authoritative API verification.
- A worker-thread + bounded wait + Launcher termination proposal does not prove cancellation of service-side process creation or guarantee that a late Payload reaches its startup self-exit code. IP-10 remains BLOCKED.
- Launcher-target Watchdog is a candidate only. Any PROCESS_TERMINATE right or TerminateProcess action requires separate explicit Human Authority authorization.
- Cross-account process opening, watchdog process access, and crash recovery remain unproven.
- Ledger shared-writer permissions, durable append semantics, and recovery from the launch-return/ledger-write crash window remain unresolved.
- Desktop/window-station access remains a stop condition under HD-001 v0.4; no ACL workaround is permitted.

### 16.3 Review limitations and verification boundary

Claude's report is not a complete review of the controlling RT-10/ID-15N source documents. This revision separately re-fetched those three controlling GitHub files from current `main`; their blob SHAs are listed in §3 and were unchanged. No Windows API behavior was tested on the target host. Claims that Claude marked as not re-retrieved remain proposals or unresolved until checked against authoritative documentation during P1/P2.

### 16.4 Current disposition

**Option C — temporary blocker retention** remains the working disposition for credential handoff only. This does not permanently reject credential-handoff Option A and does not grant an ACL exception. It is separate from the Human Authority's Option B classification of `LAUNCH_UNKNOWN` recorded in §6.6. IP-02, IP-05, IP-10, and the Ledger portion of IP-03 remain blockers. No source implementation, host operation, ACL change, account operation, process launch, test, or RT-10/RT-11 execution is authorized by this revision.


---

## References

1. Microsoft Learn — [Windows on Arm](https://learn.microsoft.com/windows/arm/).
2. Microsoft Learn — [Add support for Arm devices to your Windows app](https://learn.microsoft.com/en-us/windows/arm/add-arm-support).
3. Microsoft Learn — [Configure C++ projects for ARM processors](https://learn.microsoft.com/en-us/cpp/build/configuring-programs-for-arm-processors-visual-cpp).
4. Microsoft Learn — [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw).
5. Microsoft Learn — [BCryptGenRandom](https://learn.microsoft.com/en-us/windows/win32/api/bcrypt/nf-bcrypt-bcryptgenrandom).
6. Microsoft Learn — [Best Practices for the Security APIs](https://learn.microsoft.com/en-us/windows/win32/secbp).
7. Microsoft Learn — [CreateNamedPipeW](https://learn.microsoft.com/en-us/windows/win32/api/namedpipeapi/nf-namedpipeapi-createnamedpipew).
8. Microsoft Learn — [Named Pipe Security and Access Rights](https://learn.microsoft.com/en-us/windows/win32/ipc/named-pipe-security-and-access-rights).
9. Microsoft Learn — [NetUserAdd](https://learn.microsoft.com/en-us/windows/win32/api/lmaccess/nf-lmaccess-netuseradd).
10. Microsoft Learn — [User Functions](https://learn.microsoft.com/en-us/windows/win32/netmgmt/user-functions).
11. Microsoft Learn — [GetExitCodeProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getexitcodeprocess).
12. Claude — Independent Security Review of Credential Handoff and Launch Failure Handling, supplied in the 2026-12-17 review session (read-only; limitations stated in §16).
