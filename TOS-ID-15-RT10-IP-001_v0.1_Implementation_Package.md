# TOS — ID-15 / RT-10 — Harness Implementation Package

**Document ID:** TOS-ID-15-RT10-IP-001  
**Version:** 0.1  
**Status:** DRAFT — HUMAN AUTHORITY REVIEW — NOT AN IMPLEMENTATION AUTHORIZATION  
**Project / Workstream:** TOS — ID-15 / RT-10 / Gate 12  
**Prepared:** 2026-12-17  
**Baseline design:** TOS-ID-15-RT10-HD-001 v0.4  
**Controlling specifications:** RT-10 v0.5; ID-15N v1.0  
**Repository:** Sadeghsaadat7/T.OS-project-  
**Base commit verified:** 256053597de8b11374e9ef459421325f9b63aa6a  
**Implementation state:** NO HARNESS SOURCE CODE CREATED  
**Execution state:** NOT EXECUTED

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

The `main` HEAD observed when this package work began was `256053597de8b11374e9ef459421325f9b63aa6a`. The latest two commits at that point were the v0.4 publication and metadata-alignment commits. During package preparation, `main` subsequently advanced to `b5c84fbb051da2d01c34ec889b69ac7e8a8dab83` through an unrelated AOG-001 v0.0.8 draft-publication commit. The RT-10 source files were not changed by that commit. This package branch remains isolated; no rebase, merge, or main-branch write was performed. This package contains no source implementation and no RT-10/RT-11 execution evidence.

The Notion Registry's Source URL property and some older checkpoint metadata still point to the prior `749fe225...` baseline, while their latest embedded RT-10 publication entry records `256053597...`. The repository is authoritative for the current branch/head. This package does not silently rewrite those historical metadata fields; the existing Registry and Checkpoint require a bounded document-control correction when this package is registered.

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
- State explicitly that application-buffer zeroization does not prove erasure of OS/API copies, LSASS/Secondary Logon memory, paging, hibernation, or crash dumps.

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

### 6.5 Watchdog and bounded recovery

The watchdog must be independent of Launcher lifetime and must not inspect identity. It receives or reads only the Run-ID process reference, PID, creation time, and approved timing metadata.

Proposed recovery verification:

1. Open the candidate process using only the minimum query/synchronize rights needed for the approved action.
2. Immediately call `GetProcessTimes` and compare creation time with the persisted process instance record.
3. If PID is reused or creation time does not match, do not act on that process; record a recovery identity mismatch.
4. If the intended process cannot be opened or verified within the boundary, report the raw error and residual uncertainty.
5. Do not request `SeDebugPrivilege`, do not use PID alone, and do not switch to an unreviewed termination path.
6. A `TerminateProcess` path is not included in this package as an approved action. It requires explicit inclusion in the reviewed privilege boundary and later execution authorization. The Payload's independent self-exit remains the bounded fallback if termination is not authorized or available.

The exact Watchdog startup/ownership arrangement, process access rights, crash behavior, and durable handoff are OPEN until independently reviewed.

## 7. Proposed deadline values — for Human Authority decision

v0.4 requires numeric values but does not select them. This package proposes:

| Deadline | Proposed value | Rationale |
| --- | ---: | --- |
| `D_inspect` | 15 seconds | Bounded interval for launch initialization, process binding, token query and evidence capture. |
| `D_watchdog` | 30 seconds | Gives the independent watchdog a further 15-second interval to verify process state and report or perform only an approved recovery action. |
| `D_payload` | 45 seconds | Independent Payload self-exit provides a further 15-second margin after the watchdog deadline. |

Relationship: `0 < 15s < 30s <= 45s`.

These are engineering proposals, not measured host timings or validated thresholds. They must not become binding until Human Authority approval and independent review.

**Clock-origin implementation proposal:** retain the actual process creation FILETIME from `GetProcessTimes` as process-instance evidence. For deadline enforcement, sample `QueryPerformanceCounter` immediately before entering `CreateProcessWithLogonW` and call this earlier sample `T0_guard`. Compute absolute monotonic deadlines from `T0_guard` and pass the Payload's non-secret deadline value in its command line. Because `T0_guard` precedes successful process creation, this is deliberately conservative: it cannot extend the permitted interval beyond the v0.4 T0-relative deadline, and a slow launch consumes part of the available budget. The actual process creation FILETIME and the QPC guard sample must both be recorded; do not compare FILETIME directly to QPC ticks or treat wall-clock time as monotonic. This proposal requires API-level and independent review before implementation.

**Unresolved launch-call bound:** `CreateProcessWithLogonW` is a synchronous call. The v0.4 deadlines begin at successful process creation and do not by themselves bound a call that has not returned. No safe cancellation or thread-termination mechanism is selected here. The implementation contract must explicitly disposition a delayed/hung launch call without terminating an arbitrary thread or allowing a late, untracked process creation. Until that failure path is reviewed, launch-call boundedness remains an implementation blocker.

No unbounded wait or automatic retry is permitted.

## 8. Credential handoff — blocking design decision

v0.4 names an elevated Provisioner as credential producer, a non-elevated Launcher as consumer, and a local one-shot named pipe as the candidate transport. The required pipe DACL, client/server authentication, framing, replay prevention, error handling, and zeroization remain open.

Microsoft's documented default named-pipe security descriptor grants read access to Everyone and the anonymous account. Therefore, a default-security named pipe is not an acceptable credential channel.

A custom DACL on the transient pipe appears necessary for a defensible named-pipe implementation. However, the current Human Authority scope expressly excludes ACL changes. This package applies the conservative interpretation that assigning a custom DACL to a newly created IPC object is also prohibited until clarified.

**Stop condition:** do not implement or use the named-pipe credential transport under the current authorization. Do not substitute a default-DACL pipe, file, environment variable, command line, or undocumented channel.

Human Authority must choose one of the following before the Provisioner/Launcher credential path can be implemented:

- **Option A — separate narrow exception:** explicitly authorize only the security descriptor/DACL assignment for a newly created, uniquely named, local-only, one-shot pipe, with exact principal(s), access mask, lifetime, and cleanup. This would not authorize changes to any pre-existing filesystem, Window Station, desktop, or other host ACL.
- **Option B — redesign:** require a different human-mediated or OS-supported credential handoff that does not require an ACL operation, then obtain independent security review before implementation.
- **Option C — retain blocker:** defer the Provisioner/Launcher integrated flow and do not implement a partial credential path.

No option is selected by this package.

## 9. Resource Ledger — blocking access-model decision

v0.4 requires the Resource Ledger to be initialized as the first state-changing operation, stored in a pre-existing authorized evidence parent outside disposable profiles, the test root, and the repository. It must record intent before every state-changing operation and outcome immediately afterward.

The implementation needs a single-writer or safely serialized append model, durable flush semantics, corruption detection, and crash recovery. A JSON Lines record format with monotonically increasing sequence numbers and a SHA-256 previous-record hash is a candidate; this is tamper-evident against accidental corruption, not a cryptographic proof against an actor able to rewrite the whole file.

A cross-account access problem remains: the elevated Provisioner and non-elevated Launcher may need to append to the same ledger, but the exact pre-existing evidence-parent permissions and authorized access model have not been established. Creating a shared directory or changing its ACL is outside the current scope.

**Stop condition:** do not create a ledger, directory, or evidence file on the host. Do not assume the elevated and standard contexts can both write to the selected path. The exact pre-existing evidence parent and write model must be established through authorized read-only preflight and Human Authority disposition.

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
| P0 — Package decision | Human Authority reviews language, architecture, timeout proposals, credential handoff, and ledger model | This package v0.1 | Recorded HA disposition for every blocking decision |
| P1 — Detailed API contract | Freeze structures, flags, access masks, error mapping, resource ownership, serialization, and crash paths | P0 decisions accepted | Reviewed API contract and privilege-boundary table |
| P2 — Independent design review | Review credential handoff, watchdog, ledger, buffer lifecycle, and process-instance binding | P1 complete | Independent review findings and disposition; no unresolved critical security finding |
| P3 — Source implementation | Implement only the accepted package; no host execution | Separate explicit implementation authorization naming package/version/branch | Source diff, code review, static analysis and unit-test evidence |
| P4 — Build verification | Build the exact ARM64 artifacts in an approved build environment | P3 source complete; build environment authorized | Toolchain manifest, build logs, binary machine-type evidence and SHA-256 hashes |
| P5 — Execution readiness | Complete read-only preflight, servicing disposition, path and account feasibility plan | P4 accepted; all v0.4 gates dispositioned | Readiness report; no automatic transition to execution |
| P6 — RT-10 execution | Run only the exact authorized Run ID and operations | Separate explicit execution authorization | Raw evidence, outcome classification, cleanup and HA disposition |

A stage does not pass by drafting alone. No stage implies permission for the next stage.

## 13. Open decisions and blockers

| ID | Decision / blocker | Current state | Required owner/action |
| --- | --- | --- | --- |
| IP-01 | Language/toolchain | C++20/MSVC ARM64 recommended; not accepted or host-verified | Human Authority disposition |
| IP-02 | Credential handoff | Named pipe requires explicit security design; custom DACL conflicts with current no-ACL boundary | Human Authority chooses A/B/C in §8 |
| IP-03 | Resource Ledger cross-context access | No verified pre-existing parent/write model | Human Authority to authorize read-only preflight later; no host changes |
| IP-04 | Deadline values | 15s / 30s / 45s proposed; unmeasured | Human Authority approval plus independent review |
| IP-05 | Watchdog recovery rights | Exact open/query/terminate rights and ownership unresolved | API contract and independent review; no termination authorization |
| IP-06 | Account API details | NetUserAdd/NetUserDel candidates; exact flags, group baseline and cleanup semantics open | Freeze against RT-10 and SDK documentation |
| IP-07 | ARM64 build toolchain | Availability/version unknown | No host inspection/install under current scope; define approved build environment |
| IP-08 | Servicing caveat | ID-15N records .NET rollup InstallPending; current disposition not evidenced in this package | Human Authority disposition before READY, even if C++ removes runtime dependency |
| IP-09 | Path/effective access | No exact paths or per-account effective-access evidence | Later read-only preflight and post-provisioning checks under separate authorization |
| IP-10 | Launch-call boundedness / deadline origin | CreateProcessWithLogonW is synchronous; no safe cancellation path selected | Review conservative QPC guard origin and delayed/hung API-call disposition before implementation |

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

**Package status:** DRAFT — awaiting Human Authority review.

| Item | Proposed disposition | Human Authority decision |
| --- | --- | --- |
| C++20 / MSVC / ARM64 | Recommended | PENDING |
| Component split in §5 | Recommended | PENDING |
| API contracts in §6 | Candidate for detailed contract | PENDING |
| D_inspect 15s / D_watchdog 30s / D_payload 45s | Proposed only | PENDING |
| Credential handoff Option A / B / C | No option selected | PENDING |
| Resource Ledger model | Open | PENDING |
| Independent review before source implementation | Required | PENDING |

**Next authorized action:** Human Authority reviews this package and issues a bounded disposition. Until then, do not create Harness source code, perform host operations, change ACLs, execute RT-10/RT-11, or merge this draft to `main`.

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
