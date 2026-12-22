# TOS-ID-15-RT10-DR-001 v0.1
## Bounded Dependency-Resolution Analysis — IP-02, IP-03, IP-05 and IP-10

**Date:** 2026-12-22  
**Project / workstream:** TOS — ID-15 / RT-10 / Gate 12  
**Status:** DOCUMENTARY ANALYSIS — READY FOR HUMAN AUTHORITY REVIEW; NOT AN ACCEPTANCE OR IMPLEMENTATION BASELINE  
**Prepared by:** GPT — Project Designer / Coordinator  
**Canonical repository:** \`Sadeghsaadat7/T.OS-project-\`  
**Working branch:** \`docs/rt10-job-object-lifecycle-candidate-v0.1\`  
**Controlling package:** \`TOS-ID-15-RT10-IP-001 v0.2\`, accepted as a documentary package baseline only  
**Related records:** D-S1; D-J1; JR-001 v1.0; DJ-001 v0.1

---

## 1. Purpose and scope

This analysis carries out the next bounded documentary action recorded in IP-001 v0.2 §15 and the ID-15 checkpoint: identify the dependencies, unresolved decision points, safe documentary closure criteria and Human Authority decisions needed for IP-02, IP-03, IP-05 and IP-10.

It uses the already registered IP-001 v0.2, accepted HD-001 v0.4, accepted RT-10 v0.5, accepted ID-15N v1.0, the complete independent review JR-001 v1.0, and the D-J1 disposition. It does not introduce a new implementation proposal, select an unapproved API contract, or perform new external research.

**Explicit exclusions:** no source/code change; build or installation; host inspection or operation; account or credential operation; ACL/DACL change; pipe or ledger creation; process creation, resumption or termination; test or workload; RT-10/RT-11 execution; RT-12 testing; merge, rebase or publication to \`main\`; or amendment of any controlling document.

## 2. Verified baseline and authority boundaries

### 2.1 Repository state

- TOS \`main\` HEAD: \`02f720a672d77f14c49c9f8c6a0793003f8123c6\`.
- IP-001 v0.2 branch: \`docs/rt10-implementation-package-v0.2\`; comparison with main is **DIVERGED — 12 ahead / 8 behind**. No merge or rebase is proposed.
- IP-001 v0.2 blob: \`841336f28ddc4c9be71fffe9e78e9c076fae071b\`; branch commit verified: \`e00761c604db0d12f9717e95559cdb82e30de367\`.
- Lifecycle documentary branch: \`docs/rt10-job-object-lifecycle-candidate-v0.1\`; comparison with main is **AHEAD — 4 / BEHIND 0** before this analysis is added. Its base is the verified main HEAD above.
- HD-001 v0.4 blob: \`d848b413d77edd178b2abc63c472c5e645329496\`.
- RT-10 v0.5 blob: \`a716a8c1764d970512a85f6cdf6557b95a450dd4\`.
- ID-15N v1.0 blob: \`e457ba34a7d556526e495f2534dff6d874860f58\`.
- JR-001 v1.0 blob: \`9431fba6fa347c24b5415e199dc8dc6e902b8b5a\`.
- DJ-001 v0.1 blob: \`7df84e9e9eab99759aa7f2260867774209a14971\`.

### 2.2 Binding decisions

**D-S1:** documentary Job Object lifecycle review within RT-10 only was authorized. No execution, implementation or RT-12 testing.

**D-J1:** Alternative A was accepted conditionally as a **Documented Design Candidate only**:

\`CreateProcessWithLogonW + CREATE_SUSPENDED → AssignProcessToJobObject → establish and durably record process binding → ResumeThread\`

D-J1 did not approve a final architecture, implementation baseline, API contract, termination policy, assignment-failure policy, pre-assignment orphan policy, T0 change, timeout change, \`LAUNCH_UNKNOWN\` change, RT-12 change, or IP-001 amendment.

Alternative B (\`STARTUPINFOEX\` / \`PROC_THREAD_ATTRIBUTE_JOB_LIST\` through CPWLW) remains **NOT ESTABLISHED** and is not a design basis. Alternative C (no Job Object) remains the current baseline for comparison.

### 2.3 Current gate state

- Gate 12: **BLOCKED — NOT PROVEN**.
- Collector: **NOT APPROVED**.
- RT-10 / RT-11: **NOT EXECUTED**.
- RT-12: **DEFERRED**.
- Implementation / production authorization: **NOT GRANTED**.
- No P0 blocker is closed by D-J1 or this analysis.

## 3. Dependency overview

| Blocker | Core question | Relationship to D-J1 Alternative A | Can this analysis close it? |
|---|---|---|---|
| IP-02 — credential handoff | How can Provisioner transfer credentials to Launcher within the authorized security boundary? | Mostly orthogonal: credentials are consumed by CPWLW; Job assignment occurs only after CPWLW returns. Watchdog-owned/named-job variants could introduce separate handle/DACL issues. | **No.** Option C remains the blocker; no transport or ACL is authorized. |
| IP-03 — Resource Ledger | Can intent/outcome and process-instance binding be made durable and recoverable across crashes and security contexts? | Alternative A creates a useful pre-resume persistence point, but leaves pre-assignment and post-assignment/pre-binding crash windows. | **Partially clarify only.** Conceptual two-phase model remains accepted; durability, access and recovery remain open. |
| IP-05 — Watchdog | What can the independent Watchdog supervise, with what rights, ownership and failure behavior? | Job ownership changes which process can observe/control the Job; Launcher-only ownership avoids Watchdog process rights but does not solve every crash/stall state. | **No.** Watchdog remains report-only unless a separately approved control mechanism is established. |
| IP-10 — bounded launch | Can a synchronous CPWLW call be bounded, including a late-created Payload and loader-initialization stall? | Alternative A may leave a late-created process suspended if CPWLW returns, but cannot assign a Job before a process handle exists and does not bound the call itself. | **No.** IP-10 remains BLOCKED. |

The four blockers are related but are not one indivisible decision. In particular, selecting a credential transport does not solve launch-call boundedness; selecting a Job Object candidate does not resolve credential handoff; and making the ledger durable after process creation does not recover an unrecorded pre-assignment process.

## 4. IP-02 — Credential handoff

### 4.1 Current controlling position

IP-001 v0.2 §8 retains temporary **Option C** as a blocker. No credential transport, named pipe, default/custom DACL, ACL exception, alternative channel or credential operation is selected or authorized.

The existing documentary findings remain:

- A named pipe always has a security descriptor; a NULL security-attributes pointer selects a default descriptor and is not a no-ACL solution.
- The reviewed default descriptor is not acceptable for the proposed credential channel.
- A custom DACL appears necessary for a defensible named-pipe design, but the current authorization excludes ACL changes.
- A DACL does not distinguish separate processes sharing the same user SID. Same-user malware inclusion/exclusion remains an explicit threat-model question.
- Exact principal selection, individual access rights, Logon-SID relationship, integrity-label behavior, cross-session behavior, peer verification and protocol/error handling remain unresolved.
- Application-buffer zeroization does not prove erasure of kernel pipe buffers or operating-system/API copies.

### 4.2 Dependency on the Job Object candidate

The credential transfer is needed before/during CPWLW. The D-J1 Job Object assignment sequence begins only after CPWLW returns a process handle. Therefore, the basic credential channel does not depend on whether Alternative A or C is used.

A secondary coupling exists only if the Watchdog is assigned ownership of a named Job or receives a Job handle through cross-process transfer. Such a design could introduce additional handle-access, DACL or handle-duplication requirements. Those are not approved and must not be smuggled into IP-02 as if they were already solved.

### 4.3 Documentary closure criteria

IP-02 cannot be closed by this lifecycle analysis. It requires a separate, exact Human Authority disposition of a credential-channel design, including:
1. selected transport and security principal(s);
2. whether a new-object DACL/ACL operation is permitted, with exact object, rights, lifetime and cleanup scope;
3. same-user threat boundary and residual risk;
4. peer authentication, framing, replay/error handling and zeroization limits;
5. independent security review against the exact proposed protocol.

Until then, Option C remains **OPEN / BLOCKED**. No pipe, file, environment, registry, DPAPI, RPC, ALPC or other alternative may be assumed selected.

## 5. IP-03 — Resource Ledger and crash windows

### 5.1 Accepted concept and unresolved implementation facts

IP-001 v0.2 §9 conceptually separates:
- a durable pre-operation **intent** record; and
- a post-operation **outcome** record containing actual results.

For process launch, the intent record cannot truthfully contain a PID or process creation time that does not yet exist. Those values can only be bound after CPWLW returns and the original process handle is available.

Still unresolved:
- single-writer or serialized multi-writer model;
- whether elevated Provisioner and non-elevated Launcher can access the same pre-existing evidence parent;
- durable flush and recovery semantics;
- corruption detection and interrupted-write handling;
- process binding and recovery after a crash;
- exact path and effective access, which are not established by this documentary work.

### 5.2 Alternative A state sequence

| State | Event | Ledger status / risk |
|---|---|---|
| S0 | No process created | Pre-launch intent can be durable. |
| S1 | CPWLW returned; process created suspended, not assigned | Process exists but no Job containment or durable process binding is yet established. A crash here can leave a dormant, unassigned orphan. |
| S2 | Job assignment succeeded; process still suspended; binding not durable | Job association exists, but ledger still has intent only. A crash here leaves a process-instance record gap. |
| S3 | Process assigned; PID, creation time and original handle binding durably recorded; still suspended | This is the useful new pre-execution persistence point. |
| S4 | ResumeThread succeeds | Workload can begin only after S3 is durable. |

Alternative A can eliminate the **post-resume / pre-binding** window if resume is strictly conditional on successful durable binding. It does not eliminate S1 or S2. It does not establish how to discover or safely recover a process whose binding was never durably recorded.

### 5.3 Job-handle policy is not implicit

The S2/S3/S4 consequences depend materially on Job-handle ownership and whether \`JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE\` is enabled. The flag's documented last-handle behavior does not itself authorize using it.

Without an approved automatic or explicit termination policy, no safe cleanup or recovery action can be inferred from the fact that a process is assigned to a Job. Conversely, enabling kill-on-close would make ordinary Launcher exit and crash behavior an automatic termination trigger, including after resume; that is a material policy decision, not a neutral resource-management detail.

### 5.4 Documentary closure criteria

IP-03 requires a separately reviewed record protocol that specifies:
1. exact intent/outcome schema and state transitions;
2. one-writer or explicit serialization model;
3. durable commit/flush boundary before resume;
4. process-handle ownership and binding data;
5. behavior for S1, S2, S3 and S4 interruption;
6. recovery behavior that does not use PID-only discovery or assume cross-account process reopening;
7. authorized evidence-parent access model and exact path, established only through separately authorized read-only preflight.

The two-phase conceptual model remains **CONDITIONALLY ACCEPTED**. IP-03 remains **OPEN / BLOCKED**; no host ledger, directory or evidence file is authorized.

## 6. IP-05 — Watchdog supervision and Job ownership

### 6.1 Baseline limitation

A Watchdog that receives PID and creation time only after CPWLW returns cannot supervise a call that has not returned. It also cannot safely supervise a Payload whose process-instance binding is not durable. A Payload-only Watchdog therefore does not close the pre-return or unbound-process windows.

### 6.2 Ownership alternatives and constraints

| Ownership model | Potential benefit | Unresolved / prohibited dependency |
|---|---|---|
| Launcher owns an unnamed Job | Avoids a Watchdog needing direct Payload access or a named Job DACL. | Launcher failure/exit behavior depends on a termination policy that HA has not approved. Without kill-on-close, Job association alone is not an established recovery action. |
| Watchdog owns the Job | Watchdog could retain a control handle independently of Launcher. | Requires a supported handle-transfer/creation model. \`DuplicateHandle\` is excluded from the current baseline; a named Job with a DACL would be an ACL operation and is not authorized. |
| Watchdog remains report-only | Avoids unapproved process-control rights and ACL/handle transfer. | Does not terminate, resume or recover a suspended/active Payload and cannot bound a CPWLW call. |

Alternative A does not by itself select one of these models. D-J6 remains a Human Authority decision. No Watchdog termination right, Job termination right, handle transfer, named Job DACL or process-control action is approved.

### 6.3 Documentary closure criteria

IP-05 requires:
1. explicit supervision target(s) for pre-return, post-return and post-binding states;
2. exact Watchdog lifetime, ownership, rights and failure behavior;
3. a documented relationship to the Resource Ledger states;
4. explicit treatment of Launcher crash, Launcher alive-but-stuck, Watchdog crash and Payload stall;
5. a separate Human Authority decision for every termination right or automatic termination behavior;
6. no reliance on PID-only reopening, undocumented cross-account access, unapproved handle duplication or ACL changes.

IP-05 remains **OPEN / BLOCKED**. A report-only Watchdog is the only non-control posture that avoids assuming unapproved rights; it is not a solution to the bounded-recovery requirement.

## 7. IP-10 — Synchronous launch-call boundedness

### 7.1 What Alternative A changes

If CPWLW returns successfully, \`CREATE_SUSPENDED\` can conditionally keep the primary thread from executing user-mode code until a later ResumeThread call. The process handle then allows post-creation Job assignment. This may reduce the consequences of a late return by keeping the returned Payload suspended until assignment and durable binding are complete.

### 7.2 What Alternative A does not change

- If CPWLW has not returned, the Launcher has no returned process handle for \`AssignProcessToJobObject\`.
- A Job cannot be assigned through the post-creation API sequence before the call returns.
- The pre-assignment S1 orphan window remains if the process was created but the Launcher crashes before assignment.
- A suspended process may remain dormant indefinitely if the Launcher stalls before resume; the Job does not itself make progress or prove recovery.
- A late-created Payload may not reach its own startup/self-exit logic if loader initialization stalls.
- The worker-thread / bounded-wait candidate does not prove cancellation of service-side process creation.
- Alternative B's atomic JOB_LIST path through CPWLW remains NOT ESTABLISHED.

Therefore, Alternative A is a partial lifecycle mitigation, not a bounded-call solution. The terminal \`LAUNCH_UNKNOWN\` classification accepted on 2026-12-20 remains terminal and non-recoverable within the same Run ID; no retry, cleanup or PASS is allowed. Whether a late return may be passively recorded is still D-J7 and is not decided here.

### 7.3 T0 and deadline origin

HD-001 v0.4 defines T0 as successful process creation. Under suspended creation, that point precedes first execution. The existing T0 definition is preserved in this analysis.

- Creation-anchored T0: the suspended interval, assignment and durable ledger binding consume the existing deadline budget.
- Resume-anchored T0: would change the accepted definition and requires a Human Authority decision.
- Dual anchors: would introduce an additional deadline and also requires a Human Authority decision.

The proposed 15/30/45-second values remain **NOT APPROVED** and unmeasured. No deadline or timeout is selected or changed here.

### 7.4 Documentary closure criteria

IP-10 cannot be closed by Job Object selection. It requires an independently reviewed design that establishes bounded behavior for:
1. CPWLW that does not return;
2. CPWLW that returns after the caller's guard point;
3. late-created but unobserved process;
4. loader-initialization stall before Payload self-exit logic;
5. Launcher crash and Launcher alive-but-stuck;
6. the terminal \`LAUNCH_UNKNOWN\` state and any separately approved late-return handling;
7. a valid deadline origin and measured/approved values.

No current candidate meets all these conditions. IP-10 remains **BLOCKED**.

## 8. Cross-blocker dependency graph

\`\`\`text
IP-02 Credential handoff
  └─ independent upstream gate for integrated Provisioner → Launcher → CPWLW path
     └─ secondary coupling only if Watchdog/Job design adds handle transfer or a named-Job DACL

IP-10 CPWLW boundedness
  ├─ cannot be solved by post-return AssignProcessToJobObject
  ├─ controls whether a process handle exists for the later lifecycle steps
  └─ remains terminal LAUNCH_UNKNOWN when the call is unresolved

IP-03 Resource Ledger
  ├─ requires intent before CPWLW
  ├─ requires returned process binding after CPWLW
  ├─ Alternative A adds assign → durable bind → resume
  └─ still has S1/S2 crash windows requiring a recovery policy

IP-05 Watchdog
  ├─ depends on a durable process binding for Payload supervision
  ├─ cannot supervise the synchronous call solely from a post-return PID
  └─ Job ownership/termination policy intersects IP-03 and D-J2/D-J6

D-J5 RT-10 vs RT-12 scope decision
  └─ prerequisite before lifecycle Job use can be placed in an RT-10 controlling sequence
\`\`\`

The graph shows design dependencies only. It does not imply permission to perform the actions described.

## 9. Human Authority decisions still required

D-J1 is dispositioned. The following independent decisions remain open:

| Decision | Subject | Required disposition before dependent design can be finalized |
|---|---|---|
| D-J2 | \`KILL_ON_JOB_CLOSE\`, \`TerminateJobObject\`, \`TerminateProcess\` | Permit, prohibit or defer each separately; state trigger, target, scope and failure behavior. No default assumption. |
| D-J3 | Assignment failure and pre-assignment orphan | Decide whether the process is left suspended or a separately authorized termination path exists; address the S1 orphan and S2 assignment/binding window. |
| D-J4 | T0 interpretation | Preserve creation-anchored T0 or explicitly approve a different/dual anchor. No change is presumed. |
| D-J5 | RT-10 / RT-12 boundary | Decide whether lifecycle-only Job use in RT-10 is permitted given ID-15N sequencing and the broad “Job Object test” non-authorization. No RT-12 resource control or test is implied. |
| D-J6 | Job ownership | Decide whether Launcher-only unnamed Job remains the candidate or whether any independent Watchdog ownership is even admissible; handle transfer and DACL requirements remain unapproved. |
| D-J7 | Late return after \`LAUNCH_UNKNOWN\` | Decide whether passive evidence recording is permitted without retry, cleanup, PASS or continuation. No such exception is assumed. |
| IP-02 separate HA disposition | Credential handoff | Decide whether to commission a narrowly scoped documentary comparison of credential-channel options or retain Option C. No channel or ACL action is approved by this analysis. |

**Recommended decision order for future documentary planning (not a decision made here):**
1. D-J5 — establish whether lifecycle-only Job use is admissible within RT-10 at all.
2. D-J2 and D-J3 — decide the termination and orphan/failure policy before relying on Job lifetime as recovery.
3. D-J6 — decide the ownership model within the permitted access boundary.
4. D-J4 and D-J7 — settle deadline origin and late-return evidence semantics.
5. Reconcile IP-03 and IP-05 state/ownership contracts against those decisions.
6. Keep IP-02 as a separately controlled credential-channel blocker; do not couple it to Job Object selection unless a concrete, authorized handle/DACL dependency is demonstrated.

This order is a planning recommendation only. It does not request or imply blanket approval of any listed decision.

## 10. RT-10 / RT-12 boundary

The documentary lifecycle analysis does not authorize resource limits, resource-control workloads, measurements, or RT-12 evidence. The existing RT-12 sequence remains after RT-10 and RT-11 in ID-15N v1.0.

However, ID-15N §14's wording “Job Object test” is broader than “resource-limiting workload”, and RT-10 v0.5 excludes RT-12 resource controls without expressly resolving lifecycle-only Job use. This is a genuine documentary scope ambiguity, not permission to proceed.

D-J5 must be resolved before Alternative A can be treated as an RT-10 sequence or incorporated into a controlling design. Until then, Alternative A remains only the D-J1 documented design candidate for dependency-resolution planning.

## 11. Consolidated status and closure assessment

| Item | Current status | Effect of this analysis |
|---|---|---|
| D-J1 / Alternative A | CONDITIONALLY ACCEPTED — DOCUMENTED DESIGN CANDIDATE | Preserved; not promoted to baseline. |
| IP-02 | OPEN / BLOCKED | No credential channel selected; Option C retained. |
| IP-03 | OPEN / BLOCKED | Two-phase concept retained; access, durability and crash recovery unresolved. |
| IP-05 | OPEN / BLOCKED | Watchdog remains without approved control rights/ownership/recovery policy. |
| IP-10 | BLOCKED | Synchronous CPWLW boundedness remains unsolved. |
| D-J2–D-J7 | OPEN | No decision inferred or made. |
| IP-04 deadline values | NOT APPROVED | 15/30/45 seconds remain proposals only. |
| RT-12 | DEFERRED | No test, workload or measurement. |
| Gate 12 | BLOCKED — NOT PROVEN | No gate credit. |
| Collector | NOT APPROVED | No change. |
| RT-10 / RT-11 | NOT EXECUTED | No execution. |

## 12. One next action and stop condition

**One next action — Human Authority:** review this bounded dependency-resolution analysis and issue only the next specific documentary disposition needed, beginning with D-J5 (RT-10 / RT-12 admissibility). No blanket approval is requested.

After registration, exact readback and Box auxiliary preservation, stop dependent work until the applicable DPCS pointer-integrity requirement is resolved or explicitly excepted by Human Authority. Notion capacity limitations do not make Box a substitute for the Notion Registry/Checkpoint.

---

## 13. Source register

### Canonical TOS sources

- \`TOS-ID-15-RT10-HD-001 v0.4\` — main blob \`d848b413d77edd178b2abc63c472c5e645329496\`.
- \`TOS-ID-15-RT10-TS-001 v0.5\` (RT-10) — main blob \`a716a8c1764d970512a85f6cdf6557b95a450dd4\`.
- \`TOS-ID-15N v1.0\` — main blob \`e457ba34a7d556526e495f2534dff6d874860f58\`.
- \`TOS-ID-15-RT10-IP-001 v0.2\` — branch \`docs/rt10-implementation-package-v0.2\`, commit \`e00761c604db0d12f9717e95559cdb82e30de367\`, blob \`841336f28ddc4c9be71fffe9e78e9c076fae071b\`.

### Lifecycle review and HA disposition

- \`TOS-ID-15-RT10-JR-001 v1.0\` — branch \`docs/rt10-job-object-lifecycle-candidate-v0.1\`, blob \`9431fba6fa347c24b5415e199dc8dc6e902b8b5a\`.
- \`TOS-ID-15-RT10-DJ-001 v0.1\` — same branch, blob \`7df84e9e9eab99759aa7f2260867774209a14971\`.

### Governance sources

- AOG-001 v0.0.8 — main blob \`8b024bf078e803e72a5fae6a2a9398801d59d289\`.
- DPCS-001 v1.2 — main blob \`fa8ffe9cd4616402c3dcf33fcf9b1480eda74317\`.

### Relevant Microsoft documentation already listed in JR-001

- [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw)
- [Process Creation Flags](https://learn.microsoft.com/en-us/windows/win32/procthread/process-creation-flags)
- [AssignProcessToJobObject](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-assignprocesstojobobject)
- [Job Objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
- [Job Object Security and Access Rights](https://learn.microsoft.com/en-us/windows/win32/procthread/job-object-security-and-access-rights)
- [ResumeThread](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread)

---

**Control statement:** This is a bounded documentary analysis only. It does not amend IP-001, HD-001, RT-10 or ID-15N; does not establish implementation readiness; does not close IP-02/IP-03/IP-05/IP-10; does not authorize any termination mechanism; and does not change Gate 12, Collector, RT-10/RT-11 or RT-12 status.
