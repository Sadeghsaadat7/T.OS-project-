# TOS — ID-15 / RT-10 — Job Object Lifecycle Design-Candidate Disposition

**Document ID:** TOS-ID-15-RT10-DJ-001  
**Version:** 0.1  
**Status:** REGISTERED — READBACK VERIFIED ON DOCUMENTATION BRANCH; D-J1 APPROVED; DESIGN BASELINE NOT APPROVED  
**Date:** 2026-12-22  
**Project / Workstream:** TOS — ID-15 / RT-10 / Gate 12  
**Authority:** Human Authority (HA)  
**Repository:** Sadeghsaadat7/T.OS-project-  
**Registration branch:** `docs/rt10-job-object-lifecycle-candidate-v0.1`  
**Base:** main at `02f720a672d77f14c49c9f8c6a0793003f8123c6`

## 1. Purpose and authority

This record preserves the Human Authority's D-J1 decision following the documentary review **Focused Independent Review: RT-10 Lifecycle Containment with Windows Job Objects (D-S1)**, supplied on 2026-12-22 and registered alongside this record.

The only decision recorded here is that Alternative A may be treated as a **documented design candidate** for the dependency-resolution plan covering IP-02, IP-03, IP-05 and IP-10.

**HA decision:** D-J1 — APPROVED on 2026-12-22.

This is not approval of a final architecture, implementation baseline, API contract, termination policy, test procedure, or execution package. It does not amend or supersede HD-001 v0.4, RT-10 v0.5, ID-15N v1.0, or IP-001 v0.2.

## 2. Accepted candidate — Alternative A only

Candidate sequence, for documentary analysis:

`CreateProcessWithLogonW (CPWLW) + CREATE_SUSPENDED → AssignProcessToJobObject → establish and durably record process binding → ResumeThread`

The sequence is a candidate for further dependency-resolution analysis only. The exact API contract and behavior through CPWLW are not established by this decision.

Alternative B — CPWLW with `EXTENDED_STARTUPINFO_PRESENT` / `STARTUPINFOEX` / `PROC_THREAD_ATTRIBUTE_JOB_LIST` — is not admitted as a design basis by D-J1. Its CPWLW compatibility remains **NOT ESTABLISHED** and would require a separate documentary review and separate HA decision.

Alternative C — no Job Object — remains the existing baseline for comparison; D-J1 does not amend the accepted source documents.

## 3. Conditions and non-approvals

D-J1 is strictly limited by the following conditions:

1. Alternative A remains a **candidate**, not a selected or approved implementation design.
2. No termination policy is approved. This includes `KILL_ON_JOB_CLOSE`, `TerminateJobObject`, and `TerminateProcess`. Automatic last-handle termination is treated as a termination policy, not as a neutral cleanup detail.
3. No policy is selected for assignment failure or a Launcher crash before assignment. The possibility of a dormant, unassigned orphan remains open.
4. No change is made to HD-001's T0 definition, any deadline anchor, timeout value, or deadline calculation.
5. No change is made to the accepted `LAUNCH_UNKNOWN` terminal classification or its no-retry/no-cleanup/no-PASS conditions.
6. No P1 API-contract finalization or amendment to IP-001 v0.2 is authorized.
7. No implementation, build, test, host inspection or operation, process creation/resumption/termination, account or credential operation, ACL/DACL change, merge, rebase, or publication to `main` is authorized by D-J1.
8. RT-12 remains deferred. No resource limits, resource-control workload, resource measurement, or RT-12 test is authorized.

## 4. Documentary findings retained from the independent review

The following findings are carried forward as review conclusions, not as empirical host evidence:

| Topic | Review conclusion | Remaining limitation |
|---|---|---|
| CPWLW + `CREATE_SUSPENDED` | CONDITIONALLY FEASIBLE from the generic Process Creation Flags contract | CPWLW-specific behavior has not been empirically verified |
| Suspended primary thread | The generic flag contract documents suspension until `ResumeThread` | This does not establish CPWLW-specific runtime behavior |
| Post-creation Job assignment | `AssignProcessToJobObject` API contract is documented | The proposed sequence remains conditional on session, pre-existing-job and CPWLW-child behavior |
| Atomic `JOB_LIST` assignment through CPWLW | NOT ESTABLISHED | Not usable as a design basis |
| Launcher failure before assignment | FUNDAMENTAL LIMITATION | A dormant unassigned process may remain; no recovery policy is approved |
| Non-returning CPWLW call | FUNDAMENTAL LIMITATION | A Job Object cannot bound a call that has not returned; atomic CPWLW assignment is not established |
| `KILL_ON_JOB_CLOSE` | Documented last-handle semantics | Not approved; requires a separate HA termination-policy decision |

The report also identifies unresolved session, nested-job, job inheritance, handle ownership, and RT-12 sequencing questions. They remain unresolved.

## 5. Dependency impact — no blocker closed

### IP-02 — Credential handoff
No credential transport, handle-transfer, named-job ACL, DACL, or access-control option is selected. A Watchdog-owned Job alternative could introduce handle-transfer or ACL questions; those operations remain unauthorized.

### IP-03 — Resource Ledger
A suspended/assigned/unresumed state could permit a durable process binding before Payload execution and may narrow a post-assignment/pre-resume crash window. It does not remove the pre-assignment window, and the cross-context writer, durability, and crash-recovery questions remain unresolved.

### IP-05 — Watchdog
A Launcher-owned unnamed Job is one candidate ownership arrangement for further documentary analysis. It is not approved. Watchdog supervision boundaries, rights, ownership, recovery behavior, and any handle transfer remain unresolved. The Watchdog remains report-only under the existing baseline unless separately changed by HA.

### IP-10 — Launch boundedness
Alternative A does not bound a CPWLW call that has not returned. IP-10 remains BLOCKED. D-J1 gives no Gate 12 evidence and does not permit continuation after a terminal `LAUNCH_UNKNOWN` result.

## 6. RT-10 / RT-12 boundary

ID-15N v1.0 sequences RT-12 after RT-10 and RT-11, describes RT-12 as resource-control feasibility using Job Objects or an equivalent mechanism, and its authorization table does not authorize a Job Object test. RT-10 v0.5 excludes RT-12 resource controls and operations not explicitly included in the approved execution package.

D-J1 permits only the **documentary candidate designation** recorded here. It does not decide whether any future lifecycle-only Job Object use inside RT-10 is permitted by ID-15N's broader wording, does not change test sequencing, and does not authorize a Job Object test. That boundary remains for a separate HA decision.

## 7. Controlling status — unchanged

- Gate 12: **BLOCKED — NOT PROVEN**.
- Collector: **NOT APPROVED**.
- RT-10 / RT-11: **NOT EXECUTED**.
- RT-12: **DEFERRED**.
- Implementation and production authorization: **NOT GRANTED**.
- No P0 blocker is closed by D-J1.

## 8. Source and evidence register

### Independent review report

- **Title:** Focused Independent Review: RT-10 Lifecycle Containment with Windows Job Objects (D-S1).
- **Registered path:** `TOS-ID-15-RT10-JR-001_v1.0_Focused_Independent_Review_Job_Object_Lifecycle.md` on `docs/rt10-job-object-lifecycle-candidate-v0.1`.
- The report is preserved as supplied; its findings are advisory and do not replace HA decisions or controlling project documents.

### Controlling repository sources verified before registration

Repository main HEAD: `02f720a672d77f14c49c9f8c6a0793003f8123c6`.

| Source | Branch | Blob SHA |
|---|---|---|
| AOG-001 v0.0.8 | main | `8b024bf078e803e72a5fae6a2a9398801d59d289` |
| DPCS-001 v1.2 | main | `fa8ffe9cd4616402c3dcf33fcf9b1480eda74317` |
| HD-001 v0.4 | main | `d848b413d77edd178b2abc63c472c5e645329496` |
| RT-10 v0.5 | main | `a716a8c1764d970512a85f6cdf6557b95a450dd4` |
| ID-15N v1.0 | main | `e457ba34a7d556526e495f2534dff6d874860f58` |
| IP-001 v0.2 | docs/rt10-implementation-package-v0.2 | `841336f28ddc4c9be71fffe9e78e9c076fae071b` |

### Relevant Microsoft documentation reviewed in the independent report

- [CreateProcessWithLogonW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithlogonw)
- [Process Creation Flags](https://learn.microsoft.com/en-us/windows/win32/procthread/process-creation-flags)
- [STARTUPINFOEXW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-startupinfoexw)
- [UpdateProcThreadAttribute](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-updateprocthreadattribute)
- [AssignProcessToJobObject](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-assignprocesstojobobject)
- [CreateJobObjectW](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-createjobobjectw)
- [Job Objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
- [Nested Jobs](https://learn.microsoft.com/en-us/windows/win32/procthread/nested-jobs)
- [Job Object Security and Access Rights](https://learn.microsoft.com/en-us/windows/win32/procthread/job-object-security-and-access-rights)
- [ResumeThread](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-resumethread)
- [IsProcessInJob](https://learn.microsoft.com/en-us/windows/win32/api/jobapi/nf-jobapi-isprocessinjob)

## 9. Document-control state

- G0 — Authority and destination: **PASS** (HA authorized GitHub registration; isolated documentation branch created from verified main).
- G1 — Complete durable registration: **PASS**; both complete files are committed to the documentation branch.
- G2 — Readback/content integrity: **PASS**; exact GitHub readback matched the supplied reviewer report and the submitted decision-record text byte-for-text at the UTF-8 text level.
- G3 — Registry/Checkpoint pointer integrity: **NOT DONE / BLOCKED**; no Notion write was authorized in this action.
- G4 — Independent receiver retrieval: **NOT APPLICABLE** at registration; no receiving-agent handoff has occurred.
- G5 — GitHub registration evidence: **PASS for the named repository branch**; repository, branch, paths, commits and blob SHAs are recorded below. Publication to `main`, merge and rebase were not performed or authorized.

This document records D-J1; it does not constitute approval of the candidate design or any execution.

### Post-registration readback evidence (2026-12-22)

| Artifact | Path | Commit | Blob SHA | Exact readback |
|---|---|---|---|---|
| Independent review report | `TOS-ID-15-RT10-JR-001_v1.0_Focused_Independent_Review_Job_Object_Lifecycle.md` | `a16e0d3a04e22f2ac7effd96013afa469c4817e5` | `9431fba6fa347c24b5415e199dc8dc6e902b8b5a` | PASS — exact match to supplied attachment |
| D-J1 decision record | `TOS-ID-15-RT10-DJ-001_v0.1_Job_Object_Lifecycle_Candidate_Disposition.md` | Current branch HEAD / blob are reported in the handoff; self-reference intentionally omitted | Current branch HEAD / blob are reported in the handoff; self-reference intentionally omitted | PASS — exact GitHub readback verified after the metadata update |

The report and decision record are both present on the named branch. This verification does not establish Notion pointer integrity or publication to `main`.

## 10. Next action

Prepare the next bounded documentary dependency-resolution analysis for IP-02, IP-03, IP-05 and IP-10, preserving every open decision and the RT-12 boundary. Do not amend controlling documents or perform technical actions without separate authorization.
