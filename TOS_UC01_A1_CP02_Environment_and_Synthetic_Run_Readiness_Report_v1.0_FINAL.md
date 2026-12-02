# TOS — CP-02 Environment and Synthetic-Run Readiness Report

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-ERR-001 |
| Version | 1.0 |
| Date | 2026-12-02 |
| Status | FINAL — PUBLISHED; SYN-A1 EXECUTION BLOCKED; ACCEPTANCE OF THIS REVISION NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Governing test plan | STP-001 v1.0, accepted |
| Candidate reference | E1 prototype v0.2, source blob 70592a5112a46e4761c57b913fa99f73970455d9 |

## 1. Determination

**CP-02 is not ready for Human Authority decision.** This review identified a running Podman/WSL2 machine and verified two controls in a disposable bare container: --network=none exposed only loopback, and a read-only root filesystem rejected a write. The available isolated Fedora ARM64 image has no Python runtime. E1 v0.2 requires Python 3.13 or later and its README says the prototype is not an approved E1 candidate.

No fixtures were created, no candidate code was run, and SYN-A1-01..15 were not executed. Their run disposition is **BLOCKED before execution**. No fixture or scenario input/output hashes exist. The 17 prior unit tests remain synthetic component tests and are not formal SYN-A1 evidence.

## 2. Source and checkout state

- GitHub main HEAD: 90118760ebc4dfca23e1863fb761b8eed00ab4cc.
- Local main and origin/main were observed at the same HEAD. The only local untracked path was .codex/; it was not changed and is absent from the origin/main tree.
- E1 source v0.2 blob: 70592a5112a46e4761c57b913fa99f73970455d9.
- E1 unit-test blob: 36354f84ee8fabef63738c3fb587452d046bd681.
- The README describes the prototype as not approved for CP-02 and requiring Python 3.13 or later. Its synthetic-only CLI and component checks do not constitute the accepted integrated workflow.

## 3. Host and runtime evidence

Commands were run through Codex PowerShell with approved elevated execution. They were read-only except for one disposable container smoke check.

| Item | Observed value |
|---|---|
| WSL default | podman-machine-default, WSL version 2 |
| Podman machine | podman-machine-default, Running; 2 CPUs, 4 GiB RAM, 50 GiB disk |
| Podman client | 6.2.1, windows/arm64 |
| Podman server | 6.2.1, Fedora 45, linux/arm64 |
| Kernel | 6.18.58.1-microsoft-standard-WSL2 |
| Network backend | netavark |
| Runtime security | Rootless true; seccomp enabled; AppArmor and SELinux disabled |
| Existing default network | bridge, not marked internal |
| Existing Fedora image | quay.io/fedora/fedora@sha256:1b7de052bf9438e35200fcf509d96c12468be08e09b74259f2ba9169a3a67166, Linux ARM64 |
| Candidate runtime in that image | python3 unavailable |

The bare-container smoke check used the existing image with --pull=never, --network=none, and --read-only, dropped capabilities, disabled privilege escalation, and set CPU, memory, and process limits. It showed only the loopback interface and denied a write to the container root filesystem. No network request was made. This shows that these per-container controls are available; it does not prove that the E1 run has safe mounts, a bounded output path, secret exclusion, or complete offline enforcement.

## 4. Scenario disposition

| Scope | Result | Evidence |
|---|---|---|
| SYN-A1-01..15 and all subcases | BLOCKED before execution | Entry prerequisites for an approved candidate and compatible runtime were not met. No fixtures, candidate run, or scenario output exists. |
| Input/output SHA-256 | Not available | No fixtures or outputs were created. |
| Independent evidence review | Not performed | There is no formal scenario evidence to review. |
| CP-02 | BLOCKED | Exact candidate approval, integrated runtime, complete boundaries, scenario evidence, and independent review remain open. |

No real Registry values, Record 57, source URL, video, transcript, credentials, or operational data were accessed. No actual A1, G1, A2–A5, handoff, or Production activity occurred.

## 5. Evidence required to resume

1. Human Authority confirms E1 v0.2 as the exact candidate for this synthetic-only evaluation, or designates another already-available candidate.
2. Identify an already-available Python 3.13+ runtime compatible with the selected environment. Installation and downloads are not authorized by this test plan.
3. Establish the exact E1 invocation with read-only synthetic inputs, a separate bounded output mount, no unrelated host paths or secrets, and the offline mechanism enforced for that invocation.
4. Prepare only invented fixtures and the manifest specified by STP-001 v1.0; independently validate all SYN-A1-09 oracles against the authoritative criteria.
5. Execute every scenario and subcase, capture input/output hashes and raw evidence, then conduct evidence review independent of execution.
6. Record the selected-runtime disposition for RT-10/RT-11 and RT-12.

Until these items are evidenced, CP-02 remains BLOCKED and the project stays on HOLD.
