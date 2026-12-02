# TOS — CP-02 Environment and Runtime Inventory Report

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-ERR-001 |
| Version | 1.1 |
| Date | 2026-12-02 |
| Status | FINAL — INVENTORY COMPLETE; HUMAN AUTHORITY DECISION PENDING; CP-02 BLOCKED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Governing test plan | STP-001 v1.0, accepted |
| Candidate reference | E1 prototype v0.2, source blob 70592a5112a46e4761c57b913fa99f73970455d9 |

## 1. Determination

**CP-02 remains BLOCKED.** The read-only inventory found compatible Python versions on the Windows ARM64 host and WSL2 Podman-machine host, but neither has been selected or approved as the E1 execution runtime. Windows Python is outside the Linux container. WSL Python resides on the Podman host, whose filesystem and network are not the bounded E1 workspace required by STP-001. The existing Fedora ARM64 image has no Python. Do not install, pull, or download a runtime under this step.

No image was run, pulled, or downloaded during this inventory. No E1 source was run, no fixture was created, and no formal SYN-A1 case was executed. CP-02 stays BLOCKED; the 17 previous unit tests remain synthetic component tests and are not SYN-A1 evidence.

## 2. Verified repository and checkout state

- GitHub main HEAD: 85b88f65dbc393aabe174bb9fe852a76ebe19fc2.
- Local main and origin/main match this SHA.
- The only local untracked path is .codex/; it remains unchanged and is absent from origin/main.
- Current records are CP-02 Environment and Synthetic-Run Readiness Report v1.0 and CP-02 Evidence Gap Matrix v1.5; this report and matrix v1.6 supersede them for the runtime inventory and decision state.

## 3. Pre-existing runtime inventory

### Windows host

- Runtime: CPython 3.13.5, 64-bit ARM64.
- Path: C:\Users\Microsoft\AppData\Local\Programs\Python\Python313\python.exe.
- This runtime matches the Windows host architecture, but it is not inside the Linux ARM64 test container and has not been shown to satisfy offline, filesystem, secret, or output boundaries.

### WSL2 Podman-machine host

- Runtime: Python 3.15.2, Linux aarch64.
- Path: /usr/bin/python3.
- This runtime matches the Podman-machine architecture and exceeds the prototype's Python 3.13 minimum. It is on the Podman host itself, not inside the test container. Running E1 directly on that host would not demonstrate the STP-required bounded workspace; it has not been approved as a target.

### Local images (read-only list)

| Image | Digest | Image ID | Assessment |
|---|---|---|---|
| quay.io/fedora/fedora:latest, Linux ARM64 | sha256:92837d4834c1cff45cc2d534b655489b8e536271de1897932117e396cc9980c5 | e838c6ec3829f921dd0345e04e301df6b3fa8017fad4d7e7c889697bb5800a58 | Previously inspected image lacks python3. |
| quay.io/podman/machine-os:6.2, Linux ARM64 | sha256:d8bfbf2dbf269571afa85b59c0280789c32021eea0a8a3947e3e0560fd214e8b | e5ff007da8e1b720cb7d706b2a4682deafc2be7e5c0440f234b7dd2dd34db3ca | Machine OS image, not selected for E1. |

No Docker executable appeared in the PowerShell command inventory. No image was run in this read-only inventory.

## 4. Isolation evidence and limits

The Podman machine is podman-machine-default, Running on WSL2, with 2 CPUs, 4 GiB memory, and 50 GiB disk. Podman is 6.2.1 on Windows ARM64/Linux ARM64. The Linux host reports Fedora 45, kernel 6.18.58.1-microsoft-standard-WSL2, netavark, rootless true, and seccomp enabled; AppArmor and SELinux are disabled. The existing bridge network is not marked internal.

The earlier disposable bare-container smoke check showed that --network=none exposes only loopback and --read-only denies writes to the container root filesystem. It does not prove E1 input/output mount boundaries, secret exclusion, or complete offline enforcement. No specific Python runtime is currently contained inside that isolated environment.

## 5. Formal run status

- SYN-A1-01..15 and all subcases: BLOCKED before execution.
- Fixtures and manifest: not created.
- Input/output hashes: none.
- Independent evidence review: not performed.
- Fully established E1 capabilities: 0/16.
- CP-02: BLOCKED.

No real Registry values, Record 57, source URL, video, transcript, credentials, or operational data were accessed. Actual A1, G1, A2–A5, handoff, and Production remain outside scope and unperformed.

## 6. Decision required

Human Authority must make one bounded selection:

1. Candidate: confirm E1 v0.2 for synthetic-only CP-02 evaluation, or name another candidate.
2. Runtime/host: choose an existing runtime and host. The known options are Windows CPython 3.13.5 ARM64 at the path above, or WSL-host Python 3.15.2 aarch64 at /usr/bin/python3. Neither is yet approved as an isolated test environment. A different already-existing runtime may be named by its version, architecture, and image digest or path.

If the selected option requires installation or download, stop and assess its effect on STP-001 and the required authorization before taking action. No fixtures or formal test runs may begin until the candidate and runtime are confirmed and the complete isolation controls are evidenced.
