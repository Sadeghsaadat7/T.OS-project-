# TOS — Execution Environment Feasibility
## Security Test Progress Report v1.1

**Date:** 2026-11-29
**Document Status:** FINAL — UPLOADED AND VERIFIED ON MAIN; USER ACCEPTANCE PENDING
**Supersedes:** Progress Report v1.0 for the current consolidated status only; v1.0 remains preserved as a historical snapshot
**Scope:** Local Execution Environment — Security and Evidence Infrastructure Feasibility
**Project:** Trading Operations System (TOS)
**Decision Authority:** TOS Human Authority / System Owner

---

## 1. Purpose

This report reconciles the execution-environment feasibility evidence available through the completion and user acceptance of RT-17 on 2026-11-29.

It updates the previous progress snapshot, which predates the ID-15N Podman/WSL2 investigation and RT-13 through RT-17. Its purpose is to:

- Provide one current view of completed tests, results, limitations, and outstanding questions.
- Prevent completed tests from being repeated without a demonstrated reason.
- Separate demonstrated runtime behavior from architecture assumptions and untested capabilities.
- Identify the next decision-worthy feasibility work without automatically authorizing another test.
- Preserve the boundary between synthetic feasibility testing and production authorization.

This report does not select a final TOS runtime, certify production security, authorize TOS Agent execution, or authorize system changes.

## 2. Current Environment Position

### 2.1 Tested candidate

The principal runtime-feasibility candidate tested in RT-13 through RT-17 is:

- Host: Microsoft Surface Pro X, Windows 11 Pro ARM64, Qualcomm SQ1, approximately 16 GB RAM.
- Runtime path: Podman 6.2.1 with the WSL2 provider.
- Podman server: Linux ARM64, rootless.
- Test image: locally cached `quay.io/fedora/fedora:latest` (`linux/arm64`).
- Test data: synthetic fixtures only.

The host/runtime details above are the recorded baseline from the relevant test reports. They are not a fresh live inventory as of this report.

### 2.2 Environment decision

**Podman + WSL2 remains a viable candidate for further controlled feasibility work. It is not selected as the final TOS runtime.**

The Surface Pro X Linux ARM64 VM path remains conditional: Hyper-V host readiness and actual VM creation/boot on this device have not been established in the available ID-15M record. Windows Sandbox remains on hold because an operational runtime was not demonstrated in that assessment.

No production deployment or real TOS Agent execution is authorized by the completed tests.

## 3. Consolidated Test Ledger

| Test / record | Scope | Recorded result | Current interpretation |
|---|---|---|---|
| ID-15M | Surface Pro X local runtime readiness; Windows Sandbox and Linux ARM64 VM feasibility | Analytical assessment complete; Linux VM conditionally feasible, host readiness not established; Sandbox runtime not demonstrated | Historical host-readiness assessment; no VM or Sandbox execution claim |
| ID-15N | Initial Podman + WSL2 runtime feasibility | Basic runtime feasibility demonstrated; report contains partial findings and open gaps | Establishes the candidate runtime path, not complete security or production readiness |
| RT-13 | Rootless User Namespace separation | PARTIAL PASS | Distinct User Namespace IDs and non-overlapping UID/GID mappings were observed; inspect-mode discrepancy and a missing pre-cleanup listing prevented a full PASS classification under that plan |
| RT-14 | Container hardening controls | PARTIAL PASS | All executed functional hardening controls passed; required per-evidence timestamps were incomplete. AppArmor/SELinux and default-seccomp completeness were not established |
| RT-15 | Per-container CPU and memory limit configuration and cgroup read-back | PASS within approved scope | Requested CPU and memory values were verified in Podman configuration and cgroup v2. CPU saturation/throttling and memory/OOM paths were not dynamically exercised |
| RT-16 | Root filesystem separation, private-volume attachment, and shared read-only volume | PASS | Confirmed tested mount-attachment and read-only behavior. It did not test DAC denial when the same private volume was deliberately mounted into both workloads |
| RT-17 | Shared named-volume DAC under distinct, non-overlapping User Namespace mappings | PASS | Reciprocal file read/append and sticky-bit delete/rename denials passed, positive controls passed, final integrity passed, and scoped cleanup passed |

RT-13 and RT-14 remain classified as PARTIAL PASS in their own result reports. Later evidence must not silently rewrite the historical classification of those tests. RT-17 provides additional direct evidence of separate mappings and effective DAC behavior under its specific conditions; it does not retroactively alter RT-13's acceptance record.

## 4. What Has Been Demonstrated

### 4.1 Runtime feasibility

The supplied ID-15N evidence demonstrated successful Podman installation and initialization, Windows ARM64 client to Linux ARM64 server connectivity, rootless Podman operation, and actual Linux ARM64 container execution through WSL2. A limited three-container concurrent smoke test also passed.

This is basic runtime feasibility only. It does not establish final platform selection, five-Agent capacity, sustained workload performance, or production suitability.

### 4.2 Identity and namespace evidence

RT-13 demonstrated distinct User Namespace identifiers and disjoint UID/GID mapping ranges for two rootless containers, but its overall result remains PARTIAL PASS because the inspect-mode acceptance item was not met by the captured `UsernsMode` value and the planned pre-cleanup listing was missing.

RT-17 subsequently demonstrated three pairwise non-overlapping UID/GID mapping ranges for an initializer and two workloads. Both workloads used in-container UID/GID `1000:1000`, mounted the same named volume read/write, and successfully enforced the tested file-mode and sticky-bit restrictions. This is strong evidence for the exact RT-17 configuration, not a universal proof of per-Agent identity isolation.

### 4.3 Container hardening

RT-14's executed controls included capability removal, `NoNewPrivs`, a read-only root filesystem, a PID limit, and active seccomp filtering. All functional controls that were executed passed. The overall report remains PARTIAL PASS because the approved per-evidence-item timestamp requirement was not fully met.

The default seccomp profile was not audited for completeness. AppArmor and SELinux were not active in the reported host security context and were not enabled or configured by the test.

### 4.4 Resource enforcement

RT-15 verified the configured per-container CPU quota and memory limit through Podman inspection and exact cgroup v2 read-back. The result is PASS for configuration and read-back within the approved scope.

No CPU contention/saturation test, dynamic throttling exercise, memory-near-limit test, OOM event, or OOM-kill test was performed. No five-Agent capacity conclusion follows from RT-15.

### 4.5 Filesystem and shared-volume DAC

RT-16 demonstrated independent container root filesystem layers, separate named-volume attachment, and read-only enforcement for the tested shared read-only mount. Its private-volume non-visibility result was due to the other volume not being mounted in the peer container; it was not a POSIX DAC denial test.

RT-17 closed that specific evidence gap for its tested configuration: the same named volume was mounted read/write in both workloads, while non-overlapping User Namespace mappings and mode-bit DAC restricted peer-file access. Peer reads and appends were denied; sticky-bit peer delete/rename attempts were denied; own-file positive controls passed. Final integrity and scoped cleanup were verified.

RT-17 did not test private per-workload directories with mode `0700`, extended POSIX ACL entries, host bind mounts, host-administrator bypass, or every possible filesystem access path.

## 5. Historical and Current Resource State

The RT-17 result report records that the formal v1.3 containers and shared volume were removed through explicitly authorized scoped cleanup. It also records that the protected v1.0 and v1.2 historical resources remained in their recorded states after cleanup.

This report does not perform a fresh Podman inventory. No claim is made here about the current live state of the Podman machine or any resource beyond the recorded post-cleanup evidence.

### 5.1 Parent ID-15 document-control status

The source documents retrieved from `main` retain these document-control states:

- **ID-15M assessment:** the document still labels itself `FINAL — READY FOR GITHUB UPLOAD` and says stage closure is pending upload and explicit user confirmation. A copy exists at the repository root, while the document's recommended path points to `TOS_External_Memory/`. The path/status discrepancy has not been reconciled by this report.
- **ID-15N minimum runtime isolation plan:** its status remains `FINAL — READY FOR USER REVIEW / GITHUB UPLOAD`. This report does not assert that the plan received formal user acceptance.
- **ID-15N runtime feasibility results:** the report records GitHub upload as verified but user acceptance as pending.

These document-control items are separate from the completed RT-13 through RT-17 test records. Therefore, closure of RT-17 does not by itself close the broader ID-15 execution-environment feasibility assessment. The ID-15 parent-track document acceptance, path, and closure records still require reconciliation.

## 6. Outstanding Gaps and Limitations

The following capabilities remain unverified or only partially established:

| Area | Current status | Decision significance |
|---|---|---|
| Per-workload private directory isolation (`0700`) | Not tested by the completed RT-17 execution | Could reduce peer directory listing/traversal and complement file mode `0600`; useful only if this directory layout is intended for TOS workspaces |
| Extended POSIX ACL behavior | Not tested | No test is justified unless the selected workspace design actually relies on ACL entries rather than ordinary mode-bit DAC |
| Network egress restrictions and policy enforcement | Not tested | Material before any workload that needs external APIs/tools; a network namespace difference alone does not prove egress policy enforcement |
| Evidence integrity and run-level controls | Not independently established across a complete Run package | Required for trustworthy execution history, audit, retention, and independent review |
| Secrets and credential access boundaries | Not established by RT-13 through RT-17 | Secret protection is separate from filesystem identity and must not be inferred from DAC results |
| Independent TOS Agent execution | Not performed | Requires a separately approved bounded operational test after prerequisites are accepted |
| Five-Agent concurrency and sustained capacity | Not tested | Cannot infer capacity from lightweight smoke containers or resource-configuration read-back |
| Container escape / compromised host or runtime control plane resistance | Not tested | Outside these bounded feasibility tests; no ad-hoc exploit or penetration testing is implied |
| AppArmor / SELinux enforcement | Not active in the recorded RT-14 host context | Requires a platform and policy feasibility decision before treating either LSM as an enforced control |
| Windows RT-10 / RT-11 path | Not executed | These remain separate Windows-account and Windows-ACL tests; Podman results are not PASS results for them |
| Windows RT-12 Job Object test | Deferred | Not performed; not equivalent to Linux cgroup testing |
| Surface Pro X Hyper-V / Linux VM | Host readiness not established; VM not executed | Remains a conditional alternative, not a demonstrated runtime |

The gaps above are not all automatically test requirements. Each proposed test must have a concrete TOS use case, expected decision value, bounded scope, acceptance criteria, and cleanup method.

## 7. Recommended Next Work

### 7.1 Immediate next decision — define the intended workspace and Run evidence boundaries

Before authorizing another runtime test, establish the minimum workspace model that TOS actually requires: whether each workload receives a private directory on a shared volume, whether any shared directories are needed, what data classes may enter each workspace, and which component owns Run-level evidence. This is a requirements and design decision, not a runtime test.

In parallel, reconcile the parent ID-15 document-control items listed in Section 5.1. That work should not reopen or alter the accepted RT-13 through RT-17 results.

### 7.2 Conditional candidate — private per-workload directories with mode `0700`

A focused follow-up on **private per-workload directories with mode `0700` on a shared read/write named volume** is a reasonable next technical candidate only if the approved TOS workspace model uses that layout. The formal RT-17 v1.3/v1.4 execution did not test this control.

Potential evidence objective, if the test is later justified:

- Two workloads retain distinct, non-overlapping UID/GID mappings.
- Both attach the same synthetic test volume read/write.
- Each has a separate owner-controlled private directory with mode `0700`.
- Each workload can traverse and use its own directory.
- Reciprocal peer listing, traversal, read, create, append, rename, and delete attempts are denied as defined by the approved plan.
- Ownership, mode, mount configuration, positive controls, negative controls, integrity, and scoped cleanup are verified.

This is a candidate only. It is not an approved RT-18 plan and does not authorize resource creation or execution. Extended POSIX ACL testing should remain separate and should be added only if the intended workspace design relies on ACL entries rather than ordinary mode-bit DAC.

### 7.3 Other material work areas

Evidence integrity and Run-level controls, secrets/credential access boundaries, and network-egress policy enforcement remain material open areas. They should be separately decomposed into requirements and bounded work packages. Network-egress testing is particularly relevant before any workload is allowed to contact external APIs or tools.

Independent Agent execution and five-Agent concurrency/capacity testing remain later-stage work. They should not precede the definition and acceptance of the required identity, filesystem, secrets, network, and evidence boundaries.

### 7.4 Authorization state

No test is selected or authorized by this report. Any next technical test requires, in order: a demonstrated TOS use case and decision value, a separate bounded test plan, explicit user acceptance, verified GitHub upload, and separate explicit execution authorization.

## 8. Governance and Authorization Boundaries

- RT-13 through RT-17 results remain limited to their respective approved test scopes.
- No test result in this report selects the final TOS runtime.
- No real TOS Agent prompt or production workload was run in RT-13 through RT-17.
- No production credentials, real trading data, or live trading operations were used.
- No new test is authorized by this progress report.
- Any new test requires a separate plan, explicit user acceptance, verified repository upload, and separate explicit execution authorization.
- Production authorization remains **NOT GRANTED**.

## 9. Source Records and Repository Traceability

The following source records were read from the repository's `main` branch for this reconciliation. Blob SHAs identify the exact files used as the current source snapshot.

| Source record | Repository path | Blob SHA |
|---|---|---|
| ID-15M Local Runtime Readiness / Linux VM Feasibility Assessment v1.0 | `TOS_ID-15M_Local_Runtime_Readiness_Linux_VM_Feasibility_Assessment_v1.0.md` | `7d4d687485aeb8f2c8f2bd4e7c60645d94fb4dff` |
| ID-15N Minimum Runtime Isolation Test Plan v1.0 | `TOS_ID-15N_Minimum_Runtime_Isolation_Test_Plan_v1.0_FINAL.md` | `4a18bc2d64b863fe061e80f017c4a81cc41067a9` |
| ID-15N Runtime Feasibility Results Report v1.0 | `TOS_ID-15N_Runtime_Feasibility_Results_Report_v1.0_FINAL.md` | `5cae58ae55ede87fcf59491ccee8ecd2dcafc708` |
| RT-13 User Namespace Separation Results v1.0 | `TOS_RT-13_User_Namespace_Separation_Test_Results_Report_v1.0_FINAL.md` | `b418373deb2ac695077ca518f118d39ab9fabcd6` |
| RT-14 Container Security Hardening Results v1.0 | `TOS_RT-14_Container_Security_Hardening_Test_Results_Report_v1.0_FINAL.md` | `fa8d485981d03f9388cc0dbd458cd30e1b1bb507` |
| RT-15 Resource Enforcement Results v1.0 | `TOS_RT-15_Resource_Enforcement_Test_Results_Report_v1.0_FINAL.md` | `06e0f38f1b9b25883d6804af2d03c650e00704b7` |
| RT-16 Filesystem Access Isolation Results v1.0 | `TOS_RT-16_Filesystem_Access_Isolation_Test_Results_v1.0_FINAL.md` | `f1b7a5c5221c14e52d79cd1b0fc119b1d20fae9f` |
| RT-17 original execution plan v1.3 | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.3_FINAL.md` | `a0d17ba2b72276842cecf846f914dea3298c6c34` |
| RT-17 governing continuation plan v1.4 | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.4_FINAL.md` | `ecbde274ad57230f501aeaabc98101b357e68ab5` |
| RT-17 Shared Volume DAC Results v1.0 | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Results_v1.0_FINAL.md` | `11454529b2083988f9ee74eb10282aee2f9d4b46` |
| Previous execution-environment progress v1.0 (historical snapshot) | `TOS_External_Memory/TOS_Execution_Environment_Feasibility_Security_Test_Progress_v1.0 (1).md` | `cfb019c5ac405a73bd3707a739eb3c324a35b118` |

This report is a consolidated summary, not a replacement for the source plans or results reports. The source documents and their original classifications remain authoritative for each test's scope and outcome.

## 10. Final Status and Document Control

| Item | Status |
|---|---|
| RT-13 | CLOSED — PARTIAL PASS retained |
| RT-14 | CLOSED — PARTIAL PASS retained |
| RT-15 | CLOSED — PASS within approved scope |
| RT-16 | CLOSED — PASS |
| RT-17 | CLOSED — PASS; results report accepted on 2026-11-29 |
| Consolidated environment decision | NOT FINALIZED |
| Parent ID-15 document-control reconciliation | OPEN — see Section 5.1 |
| Next technical test | NOT SELECTED / NOT AUTHORIZED |
| Production authorization | NOT GRANTED |
| Document status | FINAL — UPLOADED AND VERIFIED ON MAIN; USER ACCEPTANCE PENDING |
| User acceptance of this progress report | PENDING |
| GitHub upload verification | VERIFIED ON MAIN |
| Next stage | User review and explicit acceptance of this progress report; then progress-report acceptance and closure of this reconciliation stage. Parent ID-15 document-control reconciliation remains a separate open item. |
This progress report closes only the current evidence-reconciliation drafting task after user acceptance and verified repository publication. It does not close the broader ID-15 feasibility assessment or authorize any technical test.

---

**End of Document**
