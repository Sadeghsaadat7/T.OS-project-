# Focused Independent Review: RT-10 Lifecycle Containment with Windows Job Objects (D-S1)

**Workstream:** TOS ID-15 / RT-10 / Gate 12
**Date:** 2026-12-22
**Scope:** documentary lifecycle-containment analysis only. The Human Authority did not authorize RT-12 testing, implementation, host action, or acceptance of any termination policy.
**Standing status, unchanged:** Gate 12 BLOCKED — NOT PROVEN. Collector NOT APPROVED. RT-10 / RT-11 NOT EXECUTED. RT-12 DEFERRED. Implementation and production authorization NOT GRANTED.

**Convention.**
- **[Documented]**: a Microsoft page I retrieved in this pass.
- **[Source]**: TOS repository or Notion text.
- **[Inference]**: my reasoning, not stated by an authoritative source.
- **[Not verified]**: not retrieved, or not determinable from documentation.

**Corrections to my previous supplementary report.**
1. I labeled atomic `JOB_LIST` assignment through `CreateProcessWithLogonW` (CPWLW) **UNSUPPORTED**. After reading the full function and structure pages, **NOT ESTABLISHED** is the accurate label. No Microsoft page states that CPWLW rejects the flag. The documentation is silent and mutually inconsistent. The planning consequence is unchanged.
2. I said no non-destructive check exists for suspension. `ResumeThread`'s return value (the previous suspend count) gives post-hoc evidence of whether the thread was actually suspended (§4.2).
3. I implied a job's session comes from its creator. The current `CreateJobObjectW` page says it comes from the first process assigned (§4.3).

---

## 1. Executive Verdict

| Question | Label | Basis |
|---|---|---|
| CPWLW accepts `CREATE_SUSPENDED` | **CONDITIONALLY FEASIBLE** | The generic flags page lists CPWLW as an API that uses the flag set. The CPWLW page defers to that page and never describes the flag itself. |
| Suspended primary thread executes no user-mode code until `ResumeThread` | **DOCUMENTED** | This is the flag's documented semantics, assuming CPWLW honors it. |
| Loader initialization cannot proceed before external containment | **CONDITIONALLY FEASIBLE** | Inference from the thread not having started. No page states it. |
| Returned handles carry the rights the sequence needs | **DOCUMENTED** | CPWLW documents full access on the process and thread handles. |
| Post-creation `AssignProcessToJobObject` | **DOCUMENTED** (contract), **CONDITIONALLY FEASIBLE** (this sequence) | Session, pre-existing job, and child-job-inheritance behavior for CPWLW children are not documented. |
| Atomic assignment through CPWLW (`EXTENDED_STARTUPINFO_PRESENT` + `PROC_THREAD_ATTRIBUTE_JOB_LIST`) | **NOT ESTABLISHED** | Documentation conflict, detailed in §3. It is not usable as a design basis. |
| Launcher crash between creation and assignment | **FUNDAMENTAL LIMITATION** | Dormant orphan, no documented recovery. |
| `KILL_ON_JOB_CLOSE` as Launcher-failure fallback | **DOCUMENTED** semantics, **CONDITIONALLY FEASIBLE**, **REQUIRES HUMAN AUTHORITY DECISION** | Works only after assignment, under sole-handle ownership. |
| Any job mechanism bounding a CPWLW call that has not returned | **FUNDAMENTAL LIMITATION** | See §7.1. |
| Lifecycle-only use stays outside RT-12 | **REQUIRES HUMAN AUTHORITY DECISION** | Wording and sequencing conflicts in §7.4. |

---

## 2. Verification and Microsoft API-Contract Evidence Matrix

### 2.1 Repository and checkpoint verification

| Item | Expected | Observed |
|---|---|---|
| `main` HEAD | `02f720a672d77f14c49c9f8c6a0793003f8123c6` | Match, re-queried this pass. |
| IP-001 branch HEAD | `e00761c604db0d12f9717e95559cdb82e30de367` | Match, re-queried this pass. |
| IP-001 v0.2 blob (branch) | `841336f28ddc4c9be71fffe9e78e9c076fae071b` | Match on fetch. |
| ID-15N v1.0 blob (`main`) | `e457ba34a7d556526e495f2534dff6d874860f58` | Match on fetch. |
| RT-10 v0.5 blob (`main`) | `a716a8c1764d970512a85f6cdf6557b95a450dd4` | Match on fetch. |
| HD-001 v0.4 blob (`main`) | `d848b413d77edd178b2abc63c472c5e645329496` | Match on fetch. |

I read all four sources in full this pass.

**Notion checkpoint** "ID-15 — Technical Runtime Readiness Checkpoint — Current (2026-12-19)". Its Gate 8 row is the candidate you described: bounded self-exit plus a `KILL_ON_JOB_CLOSE` job, process created suspended, assigned, then resumed. It also says "Assignment failure stops before workload execution" and "Host job nesting/assignment feasibility remains unverified". I treat it as a candidate only, not a baseline.

The checkpoint records the host as Windows 11 Pro ARM64, build 26300 (user-supplied). The documented minimum versions (Windows 8 for nested jobs, Windows 10 for `JOB_LIST`) are therefore met on paper. That is not proof of behavior.

**Repository sources contain no Job Object lifecycle text.** A repository search found "Job Object" only in ID-15N (RT-12) and the ID-15N Results Report. HD-001, RT-10 and IP-001 never mention jobs, `CREATE_SUSPENDED`, or `ResumeThread`.

### 2.2 Microsoft evidence matrix

Findings are paraphrased from fully fetched pages unless marked.

| ID | Page and URL | Verified contract |
|---|---|---|
| M1 | CreateProcessWithLogonW. https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw | The startup parameter is typed as a plain Unicode startup-info pointer (`LPSTARTUPINFOW`) and described as a pointer to a STARTUPINFO structure; the page does not mention STARTUPINFOEX or an attribute list. The creation-flags parameter refers the reader to the Process Creation Flags page for its values. The function body never describes `CREATE_SUSPENDED`; the term appears only in page keyword metadata. The new process and thread handles receive full access (PROCESS_ALL_ACCESS and THREAD_ALL_ACCESS), and the function returns before the process finishes initialization. The page says nothing about jobs, job inheritance or sessions. |
| M2 | Process Creation Flags. https://learn.microsoft.com/en-us/windows/win32/procthread/process-creation-flags | The flags are used by CreateProcess, CreateProcessAsUser, CreateProcessWithLogonW and CreateProcessWithTokenW, in any combination except as noted. CREATE_SUSPENDED creates the primary thread suspended until ResumeThread is called; EXTENDED_STARTUPINFO_PRESENT means lpStartupInfo specifies a STARTUPINFOEX structure. The page lists no per-API exceptions for these two flags. |
| M3 | STARTUPINFOEXW. https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-startupinfoexw | The structure is described as used with CreateProcess and CreateProcessAsUser, and it embeds a STARTUPINFO plus an attribute list; cb must be set to the extended size. CPWLW and CreateProcessWithTokenW are not named. |
| M4 | UpdateProcThreadAttribute. https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-updateprocthreadattribute | PROC_THREAD_ATTRIBUTE_JOB_LIST takes a list of job handles to assign to the child in order, on Windows 10 / Server 2016 and newer. The page's only creation-call example uses `CreateProcessW`, and the page never mentions CPWLW. The PARENT_PROCESS attribute states that the child inherits attributes including the job object from the named parent. |
| M5 | AssignProcessToJobObject. https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-assignprocesstojobobject | The job handle needs JOB_OBJECT_ASSIGN_PROCESS and the process handle needs PROCESS_SET_QUOTA and PROCESS_TERMINATE. Since Windows 8, a process already in a job can be assigned only to a job that is empty or in its nested hierarchy and has no UI limits; earlier versions fail with access denied. All processes in a job must be in the same session as the job. If the job's user-mode time limit is exhausted, or an active-process limit would be exceeded, the call fails and the process is terminated. Security limits can also make it fail, and a job with the ONLY_TOKEN security limit requires a process created suspended. The call fails if the job or a parent job is terminating. |
| M6 | CreateJobObjectW. https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-createjobobjectw | With NULL attributes the job gets a default descriptor and a non-inheritable handle; the handle has JOB_OBJECT_ALL_ACCESS. A job is associated with the session of the first process assigned to it. The job is destroyed when its last handle is closed and all processes have exited; with KILL_ON_JOB_CLOSE, closing the last handle terminates all associated processes first. |
| M7 | Job Objects. https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects | Association cannot be broken once made. By default, children created with CreateProcess by a job member are associated with the job. The page never addresses CPWLW children. Only named jobs can be opened by name, and TerminateJobObject terminates all current members. Completion-port notifications (other than limit notifications) are not guaranteed to arrive. |
| M8 | Nested Jobs. https://learn.microsoft.com/en-us/windows/win32/procthread/nested-jobs | Nesting began in Windows 8. A process added to a second job nests only if a valid hierarchy results and neither job sets UI limits. Terminating a job terminates all its child jobs, and the handle needs JOB_OBJECT_TERMINATE. |
| M9 | Job Object Security and Access Rights. https://learn.microsoft.com/en-us/windows/win32/procthread/job-object-security-and-access-rights | The default descriptor's ACLs derive from the creator's token. Job rights include ASSIGN_PROCESS, QUERY, SET_ATTRIBUTES and TERMINATE; OpenJobObject checks requested rights against the descriptor. |
| M10 | ResumeThread. https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread | The handle needs THREAD_SUSPEND_RESUME. The return value is the previous suspend count: 0 means the thread was not suspended, 1 means it was suspended and restarted, above 1 means it is still suspended, and -1 is failure. |
| M11 | IsProcessInJob. https://learn.microsoft.com/en-us/windows/win32/api/jobapi/nf-jobapi-isprocessinjob | With a NULL job handle it tests whether the process is in any job; otherwise it needs PROCESS_QUERY_(LIMITED_)INFORMATION on the process and JOB_OBJECT_QUERY on the job. |
| M12 | SetInformationJobObject; QueryInformationJobObject | **[Not verified]**: not fetched in full in this pass. Rights come from M9. The exact limit-structure fields (including the extended-limit structure that carries `KILL_ON_JOB_CLOSE`) are taken from M6 and M7 only. |

---

## 3. CPWLW / STARTUPINFOEX / JOB_LIST Compatibility Conclusion

**Question 1: does the generic statement establish `EXTENDED_STARTUPINFO_PRESENT` through CPWLW? No.** M2 establishes that CPWLW is among the APIs that use the flag set. It does not state that every flag is operative in every API. For this flag, the effect depends on `lpStartupInfo` being a STARTUPINFOEX, and M1 describes CPWLW's parameter as a plain STARTUPINFO.

**Question 2: does `LPSTARTUPINFOW` permit a STARTUPINFOEXW? Undocumented.**
- [Documented] M3's structure embeds a STARTUPINFOW first, and M4's example casts a STARTUPINFOEXW pointer to `LPSTARTUPINFOW` for `CreateProcessW`, so a cast compiles.
- That says nothing about whether CPWLW reads `cb` or the attribute list.
- [Source] RT-10 §§1.1, 6.2–6.3 treat CPWLW as going through the Secondary Logon service.
- [Inference] If a service mediates the call, an attribute list containing caller-process pointers and a job handle would need cross-process handling. Nothing retrieved describes how.

**Question 3: does M3 exclude CPWLW or leave it undocumented?** It leaves CPWLW undocumented. M3's wording is descriptive, and it omits both CPWLW and CreateProcessWithTokenW, which M2 lists. The conflict is by omission, not by exclusion.

**Question 4: is `JOB_LIST` supported through CPWLW by an explicit contract? No.** M4 gives an OS-version floor and a handle list. No page connects it to CPWLW.

**Question 5: classification of atomic job assignment at creation: NOT ESTABLISHED.** It is not DOCUMENTED (no contract). It is not CONDITIONALLY FEASIBLE (no stated conditions under which it works). UNSUPPORTED would require a statement that CPWLW rejects it, and none exists.

**Question 6: exact evidence.**
- For: M2 (flag list includes CPWLW; `EXTENDED_STARTUPINFO_PRESENT` described generally).
- Against or silent: M1 (plain startup-info type; no job or extended-startup text), M3 (named users exclude CPWLW), M4 (no CPWLW mention).
- Source constraints: HD-001 §6 and IP-001 §6.3 specify a plain `STARTUPINFO` with `cb` initialized. RT-10 §5.1 and IP-001 §2 prohibit an unreviewed launch API or fallback.

Establishing the question would need empirical evidence on an authorized host, which this review cannot supply.

---

## 4. CREATE_SUSPENDED and Post-Creation Assignment Verification

### 4.1 Rights

[Documented] M1 gives the Launcher full-access process and thread handles. M5 needs `PROCESS_SET_QUOTA` + `PROCESS_TERMINATE` on the process and `JOB_OBJECT_ASSIGN_PROCESS` on the job. M6 gives the creator a full-access job handle. M10 needs `THREAD_SUSPEND_RESUME`. No privilege is documented as required for the sequence, and the Launcher's own handles suffice.

### 4.2 Suspension guarantee and `ResumeThread` return values

[Documented] M2: the primary thread does not run until resumed. M10: the previous-suspend-count return value. After a single successful resume, a return of 1 shows the thread was suspended; a return of 0 would show it was already running. [Inference] A return of 0 is post-hoc evidence that the flag was not honored. The detection is irreversible, because the thread is already running. A return above 1 means another suspend is outstanding.

### 4.3 Session

[Documented] M5 and M6: jobs are session-bound, and a job's session is that of the first process assigned. The session of a CPWLW-created child is not documented (M1 only says it inherits the caller's window station and desktop when none is named). **NOT ESTABLISHED.** A mismatch would make step 5 fail.

### 4.4 Launcher already in a job

[Documented] M5 and M8: on Windows 8+, assignment is accepted into the caller's nested hierarchy if no UI limits exist. [Documented] M11: `IsProcessInJob(process, NULL)` reveals current membership, and the Launcher can test its own. The host's job situation is unknown (no host inspection authorized).

### 4.5 Do CPWLW children inherit the Launcher's job?

**NOT ESTABLISHED.** M7 documents default inheritance for `CreateProcess` children and states that `Win32_Process.Create` children are not associated. CPWLW is not mentioned. M4's `PARENT_PROCESS` statement concerns that attribute only. This must not be assumed to match `CreateProcess`.

### 4.6 What the sequence does not say

[Documented] M5: assignment termination occurs only under exhausted time or process-count limits, and the sequence configures neither. [Not verified] What happens to the target on other assignment failures (for example session mismatch) is not documented. Nothing says the process is terminated, and nothing says it is not.

---

## 5. Comparison of Alternatives A, B and C

| | **A. CPWLW + `CREATE_SUSPENDED`, assign, bind, resume** | **B. CPWLW + `EXTENDED_STARTUPINFO_PRESENT` + `JOB_LIST`** | **C. No job; current baseline** |
|---|---|---|---|
| Documentation status | Flag via cross-reference (M2); API contracts documented (M5, M10) | NOT ESTABLISHED (§3) | Baseline |
| Establishes containment before first user-mode instruction | Yes, if the flag is honored and assignment succeeds | In principle atomic, but unestablished | No |
| New rights or components | Job handle; `PROCESS_SET_QUOTA`/`PROCESS_TERMINATE` use (held already); thread handle retention; resume step | Same, plus a different startup-info contract | None |
| Conflicts with controlling documents | New launch-sequence steps; new authorization rows (§9) | Also conflicts with RT-10 §5.1 / IP-001 §6.3 / §2 (unreviewed launch contract) | None |
| Orphan risk | Dormant suspended orphan before assignment | None if atomic, but unestablished | Running process bounded only by self-exit |
| Bounds a non-returned call | No | No (only if creation itself is atomic and the late process joins the job, which is unestablished) | No |
| Adds automatic termination | Yes, if `KILL_ON_JOB_CLOSE` is set | Yes, if set | No |
| Evidence needed | Authorized empirical test (not authorized) | Same plus a negative-result record | None |

---

## 6. Lifecycle Failure-Window Matrix

**States used:**
- **S0** not created.
- **S1** created, suspended, unassigned.
- **S2** assigned, unresumed, binding not durable.
- **S3** assigned, unresumed, binding durable.
- **S4** resumed.
- **SU** unknown or unrecorded.

| Window | A | B (if feasible) | C |
|---|---|---|---|
| 1. CPWLW never returns | S0 as seen by the Launcher. A late-created process, if the flag is honored, would be dormant (S1) and unobservable. FUNDAMENTAL LIMITATION. | NOT ESTABLISHED whether the late process lands in the job. | A late process would start running: SU. |
| 2. CPWLW returns late | Worker receives handles. After the caller stopped waiting, the process is S1 with no recorded binding; under Option B terminal `LAUNCH_UNKNOWN`, any continuation needs a separate HA decision. | Unestablished. | Process already running at return. |
| 3. Launcher crashes before assignment | **S1 dormant orphan**, unrecorded, no documented reaper. FUNDAMENTAL LIMITATION. | Not applicable if atomic. | Not applicable (running; self-exit bounds it). |
| 4. Assignment fails | Launcher holds an S1 process. Whether to leave it or terminate it is an HA policy decision. | Creation either fails or succeeds without the job (unestablished). | Not applicable. |
| 5. Crash after assignment, before durable binding | S2. If the job handle's closure at Launcher exit applies `KILL_ON_JOB_CLOSE`, the process is killed; the ledger holds intent only. | Same. | Running process, unrecorded. |
| 6. Crash after durable binding, before resume | S3. Kill-on-close terminates it, and no surviving component can verify the exit without a cross-account open (NOT ESTABLISHED). | Same. | Not applicable. |
| 7. Crash after resume | S4. Kill-on-close terminates the Payload at Launcher exit, earlier than `D_payload`; evidence collection ends with it. | Same. | Payload runs to self-exit. |
| 8. Job handle closes or stays open | Closing the last handle kills (M6). A duplicated copy keeps the job alive. The default handle is non-inheritable; `DuplicateHandle` is excluded by the baseline. | Same. | Not applicable. |
| 9. Launcher alive but stuck | The job is irrelevant. The process can sit suspended indefinitely if the stall precedes resume. The Watchdog can only report. | Same. | Payload self-exit only. |
| 10. Payload or descendants active | By default, descendants created with `CreateProcess` join the job (M7), so a kill would include them. | Same. | Uncontrolled; Payload design forbids children. |

[Inference] Rows 5–7 rely on kernel teardown closing the Launcher's job handle. M6 documents the closure rule, not the teardown behavior.

---

## 7. Termination and Handle-Ownership Risk Matrix

| Mechanism | Trigger | Right / dependency | Scope | Risk and HA relevance |
|---|---|---|---|---|
| `KILL_ON_JOB_CLOSE` | **Automatic**, on closure of the last job handle (M6, M7) | Set through `SetInformationJobObject` (`JOB_OBJECT_SET_ATTRIBUTES`) | All associated processes, descendants, and child jobs | No explicit call and no operator confirmation. Fires on any Launcher exit, including a normal one. |
| `TerminateJobObject` | **Explicit** API call | `JOB_OBJECT_TERMINATE` (M8, M9) | All current members | Broader than single-process termination. |
| `TerminateProcess` | **Explicit** API call | `PROCESS_TERMINATE` | One process | Already the baseline's unauthorized termination path (HD-001 §7.2, RT-10 §4.5). |
| `PROCESS_TERMINATE` needed for assignment | Not a call: a **right** held on the handle (M5) | Already included in the CPWLW handle (M1) | The target | The sequence requires holding a termination-class right even if it never terminates. A right held is not an action taken. |
| Last-handle lifetime rule | Closure-based | Non-inheritable default handle (M6) | n/a | A duplicated or inherited copy defeats `KILL_ON_JOB_CLOSE`. |
| Assignment-failure termination | Automatic, only under time or process-count limits (M5) | Not configured in this sequence | The target | Not triggered unless limits are set. |

Which are automatic versus explicit: only `KILL_ON_JOB_CLOSE` is automatic. The other four items in the termination rows are explicit calls or rights.

I make no recommendation of any termination policy. Closing the Launcher's job handle is a termination act even if no function named "terminate" is called, so I treat it as such for authorization purposes.

---

## 8. Impact on IP-03, IP-05 and IP-10

### 8.1 IP-03: Resource Ledger windows

| Window | Effect of Alternative A |
|---|---|
| Pre-assignment | Unchanged and unresolved (the process is dormant but exists). A durable binding can be written only after the call returns. |
| Post-assignment, pre-resume | Binding can be made durable **before** the Payload runs. This narrows the crash window. |
| Post-resume, pre-persistence | Eliminated as a window if resume is made conditional on a durable binding record. |

### 8.2 IP-05: Watchdog

If the Launcher alone owns an unnamed job, Launcher failure after assignment is handled without any Watchdog right over the Payload. The Watchdog stays report-only. A Watchdog-owned job reverses the failure direction and needs a handle transfer (`DuplicateHandle`, excluded) or a named job with a DACL (an ACL operation, not authorized).

### 8.3 IP-10: can any job mechanism bound a CPWLW call that has not returned?

**No.** `AssignProcessToJobObject` requires a process handle, which exists only after the call returns. `JOB_LIST` (Alternative B) acts only inside the creation call, and its availability through CPWLW is NOT ESTABLISHED. A job-based design therefore changes what a late-created process can do. It does not bound the call. **FUNDAMENTAL LIMITATION.**

### 8.4 T0 interpretations (not selected)

HD-001 §9 defines T0 as successful process creation. Under suspended creation that point precedes first execution.
- **I-1, T0 as defined:** deadlines run from creation. The suspended interval, assignment and ledger writes consume `D_inspect` and `D_payload` budget. A Payload could compute its deadline from its own creation time. The accepted definition is preserved.
- **I-2, T0 as resume:** deadlines run from resume. This changes the accepted definition. The Payload cannot observe the resume instant, so it would need its own start sample.
- **I-3, two anchors:** keep creation as T0 for an outer bound and add a separate resume-anchored inner bound. This adds a new deadline.

[Inference] Under any interpretation, a prior-report suggestion (F-10.7) that the Payload derive its deadline from its creation time does not give the inspection window a fixed length if the interval between creation and resume is unbounded. The choice is left open for the Human Authority.

### 8.5 IP-02

No direct dependency exists beyond one point: any Watchdog handle-transfer or named-job design would raise handle-access and ACL questions. Credential zeroization timing (HD-001 §5.3) is unaffected, because credentials are consumed by the CPWLW call and not by the later job steps.

### 8.6 RT-10 versus RT-12 scope boundary

The lifecycle-only analysis can stay outside RT-12's resource-control scope only if all of the following hold:
- No limits other than the lifecycle flag are used.
- No workload or resource measurement is run.
- The job is not reported as RT-12 evidence.

Conflicts requiring a later Human Authority decision:
1. ID-15N §3 and §4 sequence RT-12 after RT-10 and RT-11. Using a job inside RT-10 inverts that order.
2. ID-15N §14's authorization table lists "Execute resource-limiting workload / Job Object test" as NOT AUTHORIZED. The wording "Job Object test" is broader than "resource-limiting workload".
3. ID-15N §9.2 names Job Objects as RT-12's candidate mechanism. `KILL_ON_JOB_CLOSE` is a limit flag in Win32 terms, though not a resource control.
4. RT-10 §2.2 excludes "RT-12 resource controls" but is silent on lifecycle-only job use. RT-10 §2.2 also excludes "any operation not explicitly included in the approved execution package".
5. ID-15N §9.4 requires that resource limiting and isolation remain separate claims. Job behavior seen during RT-10 must not be credited to RT-12, and RT-12 stays DEFERRED.

---

## 9. Unresolved Human Authority Decisions

1. **D-J1:** whether Alternative A may become a documented design candidate for the IP-05 / IP-10 dependency-resolution plan. Alternative B stays excluded unless separately reviewed.
2. **D-J2:** whether `KILL_ON_JOB_CLOSE` (automatic), `TerminateJobObject` and `TerminateProcess` (explicit) are each permitted, prohibited, or deferred. Each needs its own decision.
3. **D-J3:** the failure policy for an assignment failure and for a pre-assignment orphan: leave suspended, or terminate. Also whether the assignment-failure handling in the Notion Gate 8 candidate ("stops before workload execution") is accepted as written, given that it leaves a dormant process.
4. **D-J4:** the T0 interpretation (§8.4). I do not choose among them.
5. **D-J5:** the RT-12 boundary: whether lifecycle-only job use is "Job Object test" for ID-15N §14 purposes, and the sequencing conflict with RT-12.
6. **D-J6:** ownership: Launcher-only unnamed job with default descriptor and no Watchdog handle transfer, versus any alternative that needs an ACL operation or handle duplication.
7. **D-J7:** whether a late return after `LAUNCH_UNKNOWN` may be passively recorded, given Option B's terminal conditions.

Empirical confirmation of CPWLW behavior under any alternative requires separate authorization; none is requested here.

---

## 10. Minimal Documentary Change Recommendations (no edits made)

| Document | Section(s) | Minimal change if D-J1 is accepted |
|---|---|---|
| HD-001 v0.4 | §3.5 / §4 | Note that the Watchdog does not own the job. |
| | §7.2 access-right map | Add `PROCESS_SET_QUOTA`, `THREAD_SUSPEND_RESUME`, and job rights `JOB_OBJECT_ASSIGN_PROCESS` / `JOB_OBJECT_SET_ATTRIBUTES`. |
| | §9 | Record the chosen T0 interpretation (D-J4) and the suspended interval. |
| | §9.2 (second bullet) | Correct the impossible "persisted before launch... binds PID" wording (S-1 from the prior review). |
| | §10.2 steps 12–15; §12.1, §12.4 | Add the suspended/assign/verify/bind/resume steps and states; map `LAUNCH_UNKNOWN`. |
| | §13 gate 8; §17 | Update gate 8; add authorization rows for job creation, assignment, resume and termination policy. |
| RT-10 v0.5 | §2.2 | Clarify lifecycle-only job use versus RT-12. |
| | §3.2, §4.5 | Launcher owns the job handle; add rows for job creation, assignment and resume. |
| | §5.1–5.3 | Record `CREATE_SUSPENDED` in creation flags (plain `STARTUPINFO` retained), thread-handle retention and suspended-state process checks. |
| | §9 steps 12–18; §10; §13.1–13.2; §17.2 item 8; §17.3 | Insert job steps, stop conditions, ledger states, watchdog/job relationship, and authorization entries. |
| ID-15N v1.0 (accepted) | §3, §4, §9, §14 | Any wording change needs Human Authority action. Candidate topics: RT-12 sequencing and the "Job Object test" row. |
| IP-001 v0.2 | §2, §5, §6.3 | Add job and suspended creation to scope text, components and launch constraints (extended startup info stays out). |
| | §6.5, §6.6, §7 | Revisit items 3, 6, 7 of §6.5; add job interaction with `LAUNCH_UNKNOWN`; align T0 text. |
| | §9, §13, §15 | Ledger states for suspended/assigned; IP-05 / IP-10 rows; disposition table rows. |

---

## 11. Final Verdict

- **DOCUMENTED:** `CREATE_SUSPENDED` semantics (generic page); full-access CPWLW handles; `AssignProcessToJobObject`, `ResumeThread`, `IsProcessInJob` and job-rights contracts; `KILL_ON_JOB_CLOSE` and last-handle semantics.
- **CONDITIONALLY FEASIBLE:** Alternative A, subject to CPWLW honoring the flag and to session, pre-existing-job and inheritance behavior.
- **NOT ESTABLISHED:** atomic `JOB_LIST` assignment through CPWLW; CPWLW child session and job inheritance; `SetInformationJobObject` and `QueryInformationJobObject` details (not retrieved).
- **UNSUPPORTED:** none, on documentary evidence alone.
- **FUNDAMENTAL LIMITATION:** the pre-assignment crash window; bounding a CPWLW call that has not returned.
- **REQUIRES HUMAN AUTHORITY DECISION:** D-J1 to D-J7.

Alternative A is a partial mitigation. It narrows what a late or failed launch can do and lets the binding become durable before execution. It adds an automatic termination mechanism and does not close the pre-assignment window or the non-returning call.

**One next action (documentary, within the authorized scope):** the Human Authority decides D-J1, namely whether Alternative A becomes a documented design candidate for the IP-02 / IP-03 / IP-05 / IP-10 dependency-resolution plan, with all termination mechanisms left unapproved. No implementation, host action or test is requested.