# TOS — CP-02 Python Runtime Compatibility Report

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-ERR-001 |
| Version | 1.2 |
| Date | 2026-12-02 |
| Status | COMPATIBILITY CHECK COMPLETE; FORMAL SYN-A1 NOT RUN; ACCEPTANCE NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Governing plan | STP-001 v1.0 |
| Candidate selection | User-confirmed: E1 v0.2, synthetic CP-02 evaluation only |

## 1. Determination

**Python runtime compatibility and the scoped container controls passed. CP-02 remains BLOCKED.** The existing WSL2 Python 3.15.2/aarch64 runtime successfully ran inside a disposable rootless Fedora ARM64 container with no network, read-only runtime mounts, an empty read-only input mount, a separate bounded output tmpfs, and a read-only root filesystem. Resource, capability, no-new-privilege, and seccomp limits were verified.

This was a compatibility/control probe only. E1 v0.2 itself was not mounted or run. No fixture was created, and SYN-A1-01..15 were not executed. No scenario input/output hashes exist. The prior 17 tests remain component tests only.

## 2. Rechecked project state

- GitHub main HEAD at the start of this check: e05b5a8a3ccdfae9f36a494d420ffc513f9fb4e1.
- Local main and origin/main matched that SHA.
- .codex/ remains untracked and unchanged.
- The Human Authority selected E1 v0.2 only for synthetic CP-02 evaluation. This grants no actual A1, G1, A2–A5, handoff, or Production authority.

## 3. Exact runtime and image

| Item | Identity |
|---|---|
| Runtime | Python 3.15.2, Linux aarch64 |
| Host path | /usr/bin/python3, resolved to /usr/bin/python3.15 |
| Shared runtime library | /lib64/libpython3.15.so.1.0 (resolved in container mountinfo under /usr/lib64/libpython3.15.so.1.0) |
| Standard library | /usr/lib64/python3.15 |
| Fedora image | quay.io/fedora/fedora@sha256:1b7de052bf9438e35200fcf509d96c12468be08e09b74259f2ba9169a3a67166 |
| Image ID | e838c6ec3829f921dd0345e04e301df6b3fa8017fad4d7e7c889697bb5800a58 |
| Container platform output | Linux WSL2 kernel 6.18.58.1-microsoft-standard-WSL2, aarch64, glibc 2.44 |

The Fedora image does not contain Python. No software was installed, and no image was pulled or downloaded. The host interpreter, libpython, and standard library were bind-mounted read-only into the disposable container. No repository, user home, Registry, Knowledge Base, secret store, credential, or secret environment file was mounted or supplied.

## 4. Control evidence from the compatibility check

The container was launched from the existing Podman machine with rootless execution and userns=keep-id. It used --pull=never, --network=none, --read-only, --cap-drop=ALL, --security-opt=no-new-privileges, --pids-limit=32, --memory=512m, and --cpus=1. The empty /input tmpfs was read-only and limited to 1 MiB; /output was a distinct writable tmpfs limited to 1 MiB. No external request was attempted.

| Control | Observation | Status |
|---|---|---|
| Python starts | Python 3.15.2; platform reported Linux aarch64 | PASS |
| Runtime mounts | python3.15, libpython3.15, and stdlib mounts showed ro in /proc/self/mountinfo | PASS |
| Rootless identity | Podman rootless true; uid/gid 1000 under keep-id | PASS |
| Network | Only lo appeared in /proc/net/dev | PASS — this invocation |
| Root filesystem | Root write attempt denied | PASS |
| Input path | Empty read-only /input write attempt denied (status 1) | PASS — empty input only |
| Output path | /output write succeeded (status 0); df reported 1024 KiB | PASS — probe output only |
| Resource limits | cpu.max=100000 100000; memory.max=536870912; pids.max=32 | PASS |
| Process security | CapEff=0000000000000000; NoNewPrivs=1; Seccomp=2 | PASS |
| Secrets and unrelated paths | No secret values, user home, checkout, Registry, or Knowledge Base mounted or supplied | PASS — compatibility probe only |
| E1 workflow / candidate code | Not mounted or run | NOT TESTED |
| Formal scenarios | No fixture and no SYN-A1 case executed | NOT RUN |

## 5. Remaining before CP-02 decision

1. Prepare STP-001 v1.0 synthetic fixtures and a manifest using invented data only; record input hashes.
2. For the actual E1 invocation, mount the candidate and inputs read-only and keep output in the separate bounded location; repeat the no-secret and network=none evidence for that exact run.
3. Independently validate each SYN-A1-09 oracle against the authoritative criteria.
4. Execute SYN-A1-01..15 and every variant/subcase, preserving raw outputs and input/output hashes.
5. Review the evidence independently of execution and record each case PASS/FAIL/BLOCKED.
6. Reconcile RT-10/RT-11 and RT-12 against the selected runtime.

The compatibility probe establishes that the chosen Python can run under the tested container flags. It does not establish any E1-CAP as fully met. Keep CP-02 BLOCKED until the formal scenario evidence and review are complete.
