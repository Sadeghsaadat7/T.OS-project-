# TOS — CP-02 Runtime Boundary Recheck and Candidate Safety Report

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-ERR-001 |
| Version | 1.3 |
| Date | 2026-12-02 |
| Status | BOUNDARY RECHECK COMPLETE; CANDIDATE EXECUTION BLOCKED; ACCEPTANCE NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Governing plan | STP-001 v1.0 |
| Baseline main HEAD | 0403fd074c4927c8978d721efe6385e706ab8628 |

## 1. Determination

**CP-02 remains BLOCKED before fixture creation and E1 execution.** A fresh disposable probe now demonstrates the read-only root filesystem at the root mount itself and tests a path under that mount that is not separately mounted. A combined empty-input probe also revalidated the existing Python 3.15.2/aarch64 runtime mounts, offline mode, separate bounded output, and resource/security controls.

A source review then identified a candidate safety defect: E1 v0.2's synthetic output builder hard-codes the operational Registry record identifier `57` instead of preserving a run-specific synthetic identifier. The STP-001 synthetic-data rule requires unrelated invented identifiers and forbids using the actual Registry record identifier as fixture data. Running the unchanged candidate against synthetic inputs would emit that operational identifier. No fixture was created and E1 was not run.

## 2. Verified baseline and scope

- GitHub `main` HEAD at review start: `0403fd074c4927c8978d721efe6385e706ab8628`.
- E1 source: `TOS_E1_Executor_Prototype/e1_executor.py`, Git blob `70592a5112a46e4761c57b913fa99f73970455d9`.
- E1 v0.2 was selected only for synthetic CP-02 evaluation; Python 3.15.2/aarch64 at `/usr/bin/python3.15` is the runtime target.
- Test plan: STP-001 v1.0, Git blob `64f5eca45b680d820d2ad53641ccaec5126ba3ca`.
- Probe used the pre-existing Fedora ARM64 image by digest `sha256:1b7de052bf9438e35200fcf509d96c12468be08e09b74259f2ba9169a3a67166` with `--pull=never`.
- No source URL, real Registry workbook/row contents, user home, checkout, Knowledge Base, credentials, or secrets were mounted or supplied. No external request was made.

## 3. Fresh root filesystem probe

A disposable container was run with no mounts, no network, `--read-only`, all capabilities dropped, no-new-privileges, rootless user namespace, one CPU, 256 MiB memory, and 16 processes. Inside the container, `/proc/self/mountinfo` showed the `/` mount with VFS option `ro`; there was no separate `/usr/share` mount. A write attempt to `/usr/share/.cp02-rootfs-probe` was denied. The container used `--rm`; the probe did not create a fixture or project file.

## 4. Combined runtime and empty-boundary probe

A separate disposable invocation combined the selected Python runtime mounts and empty input/output boundaries:

| Control | Direct observation | Result |
|---|---|---|
| Runtime | Python 3.15.2; Linux `aarch64`; Fedora 45 / WSL2 kernel 6.18.58.1; glibc 2.44 | PASS — compatibility only |
| Runtime content | Python executable, `libpython3.15.so.1.0`, and `/usr/lib64/python3.15` appeared in mountinfo as read-only | PASS |
| Container identity | `userns=keep-id`; uid/gid 1000 | PASS |
| Network | `--network=none`; only `lo` in `/proc/net/dev` | PASS — this invocation |
| Root filesystem | `/` mount showed `ro`; write under `/usr/share` denied | PASS |
| Input | Empty `/input` tmpfs, `ro,size=1m`; write denied | PASS — empty input only |
| Output | Separate `/output` tmpfs, `rw,size=1m`; write succeeded; `df` reported 1024 KiB | PASS — probe output only |
| Resources | `cpu.max=100000 100000`; `memory.max=268435456`; `pids.max=16` | PASS |
| Process security | `CapEff=0`; `NoNewPrivs=1`; `Seccomp=2` | PASS |
| E1 / fixture | Candidate and fixture were not mounted; no fixture existed | NOT RUN |

These results establish the tested empty probe configuration only. They do not establish candidate behavior, synthetic workflow output, scenario results, or CP-02 acceptance.

## 5. Candidate defect and stop reason

The reviewed E1 v0.2 source's `build_synthetic_record` writes `"registry_record": "57"` as a fixed constant. Its workbook reader also defaults the requested Registry record identifier to `"57"`. STP-001 §6 requires a new synthetic namespace and expressly forbids reproducing actual operational identifiers in fixtures.

Therefore, the approved synthetic fixture cannot safely be passed to this unchanged candidate: its output would contain the operational Registry identifier regardless of the invented row identifier. No test fixture, manifest, E1 invocation, or scenario hash was created. The candidate must be corrected in a separately authorized implementation scope or replaced by another already-available candidate that accepts synthetic identifiers without emitting operational values. This report does not modify the candidate.

## 6. Scenario and capability status

- SYN-A1-01 through SYN-A1-15 and all variants/subcases: **BLOCKED / NOT RUN**.
- SYN-A1-09 oracles: **NOT APPROVED / NOT RUN**. The exact authoritative criterion sources are available, but the current candidate has no oracle-driven eligibility input/output path; no decision rule was invented.
- RT-10/RT-11/RT-12: **NOT REASSESSED** in this probe.
- Full E1 capabilities evidenced: **0/16**.
- CP-02: **BLOCKED**.
- Actual A1, G1, A2–A5, handoff, and Production: **NOT PERFORMED / NOT AUTHORIZED**.

## 7. Next authorized action

Keep CP-02 blocked before fixture creation. Submit a bounded candidate-safety change proposal to remove the hard-coded operational Registry identifier and make synthetic task/record identities explicit and input-driven, or select a different existing candidate. Any modified candidate must receive a new version/blob identity and be reviewed before fixture preparation and formal SYN-A1 execution. No host, WSL, Podman, runtime, or network configuration change is proposed.
