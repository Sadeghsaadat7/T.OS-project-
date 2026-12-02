# TOS — UC-01 / A1 / E1 CP-02 Evidence Gap Matrix

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-EGM-001 |
| Version | 1.8 |
| Date | 2026-12-02 |
| Status | FINAL — PUBLISHED; ACCEPTANCE OF THIS REVISION NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Supersedes | Matrix v1.7 for the refreshed rootfs/runtime control probe and E1 v0.2 candidate safety blocker; earlier versions preserved |

## 1. Current decision

**CP-02 remains BLOCKED before fixture creation and E1 execution.** The latest disposable probes established the read-only root mount (including a write denial under a non-separate root path) and revalidated Python 3.15.2/aarch64, read-only runtime mounts, no network, empty read-only input, separate bounded output, resource limits, capabilities, no-new-privileges, and seccomp. E1 v0.2 was source-reviewed but not run. Its synthetic output builder hard-codes an operational Registry identifier, which conflicts with STP-001's invented-identifier rule; using the unchanged candidate would emit that identifier in test output. See [CP-02 Runtime Boundary and Candidate Safety Report v1.3](TOS_UC01_A1_CP02_Runtime_Boundary_and_Candidate_Safety_Report_v1.3_FINAL.md).

## 2. Evidence refreshed in this review

### E1 prototype

- Source: [`e1_executor.py`](TOS_E1_Executor_Prototype/e1_executor.py).
- Tests: [`test_e1_executor.py`](TOS_E1_Executor_Prototype/test_e1_executor.py).
- Guide: [prototype README](TOS_E1_Executor_Prototype/README.md).
- Source v0.2 blob: `70592a5112a46e4761c57b913fa99f73970455d9`; test blob: `36354f84ee8fabef63738c3fb587452d046bd681`; README blob: `07f87513a0a93df8fd5d10c8aca4595829dffb53`.
- Python compile check: passed.
- Unit tests: 17 passed, 0 failed, using temporary synthetic Markdown/XLSX inputs.

Covered component behaviors include R01–R11 count/digest checks, configured synthetic XLSX row extraction, duplicate row rejection, formula and external relationship rejection, input preservation, output overwrite refusal, path traversal rejection, actual-mode exclusion, and an application-level Python socket guard. The suite does not run SYN-A1-01..15 or prove OS-level isolation.

### Canonical Registry workbook (structure only)

- Path: `TOS_ICT_Premium_Mentorship_Source_Registry_FINAL_v1.0-1.xlsx`.
- Git Blob SHA: `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7`.
- Size: 24,968 bytes; observed SHA-256: `90e8ff5c496fbf193f05147266c2c4f35d42eeaf8a7b6c0ec1666e9f4ebc5e83`.
- Sheet: `Registry`; header row: `1`; identifier column: `Record Number`; 115 data rows.
- Other header labels: `Month / Playlist`, `Original Title`, `Direct Video URL`, `Archive Source`, `Link Extraction Status`, `Direct Link Verification Status`, `Current Availability Status`, `Official Source Identity Status`, `Metadata Discrepancy`, `Last Checked`, and `Notes / Evidence`.
- The Record 57 row was not read. The prototype was not run on the real workbook; therefore parser compatibility and record reconciliation remain untested.

## 3. Capability matrix

| Capability | Current CP-02 evidence |
|---|---|
| E1-CAP-01 Task/scope control | Partial structure only; no complete candidate workflow run |
| E1-CAP-02 Mandatory-reference preflight | Unit test covers count and digests; actual 11-reference bundle not opened/version-checked as a task preflight |
| E1-CAP-03 Structured inputs | Synthetic OOXML tested; actual workbook sheet/header/identifier mapping verified; actual row parsing not tested |
| E1-CAP-04 Exact-value preservation | Partial for synthetic cell values; no scenario-level proof |
| E1-CAP-05 Registry reconciliation | Synthetic mapped-field match/conflict/missing helper tested; actual Record 57 reconciliation not performed |
| E1-CAP-06 Metadata-state separation | Explicit five-state helper tested on synthetic values; full A1 workflow not scenario-tested |
| E1-CAP-07 Observer intake | Required-field, exact-URL, timestamp, and prohibited-claim validator implemented and unit-tested; not integrated or scenario-tested |
| E1-CAP-08 Integrity separation | Sample output retains UNVERIFIED; full workflow not implemented |
| E1-CAP-09 Criteria mapping | Complete 24-ID ledger structure and result/evidence/N/A validation implemented; authoritative criteria text is not parsed or semantically applied |
| E1-CAP-10 Eligibility support | Reserved for human decision; no oracle-driven scenario demonstrated |
| E1-CAP-11 Required output | Synthetic contract sample has required-field/criteria completeness validator; full A1 record and source evidence generation remain incomplete |
| E1-CAP-12 Status separation | Synthetic validator rejects eligibility/task-result conflation and fixes G1/handoff states; not scenario-tested |
| E1-CAP-13 Traceability/reproducibility | Canonical comparison helper strips only run ID/time; helper unit-tested, two workflow runs not compared |
| E1-CAP-14 Fail-closed behavior | 16 component-level tests cover selected errors; accepted 15-scenario plan remains unexecuted |
| E1-CAP-15 Controlled output boundary | Fresh combined empty-boundary probe: root mount ro, write under non-separate `/usr/share` denied, empty `/input` ro, separate `/output` tmpfs bounded to 1 MiB; E1 workflow path-control and scenario proof remain untested |
| E1-CAP-16 No external integration | Compatibility probe with --network=none exposed only loopback; no external request was made; E1 workflow and scenario behavior remain untested |

**Conclusion:** 0/16 capabilities are established as fully met for an approved named candidate. This evidence threshold does not mean the prototype has no useful component behavior.

## 4. Python runtime compatibility and control evidence

### Exact target

- E1 candidate selected by Human Authority for synthetic-only CP-02 evaluation: E1 v0.2, source blob 70592a5112a46e4761c57b913fa99f73970455d9.
- Runtime target selected for compatibility check: Python 3.15.2, Linux aarch64, resolved executable /usr/bin/python3.15 from the existing WSL2 Podman machine.
- Fedora ARM64 image: quay.io/fedora/fedora@sha256:1b7de052bf9438e35200fcf509d96c12468be08e09b74259f2ba9169a3a67166, image ID e838c6ec3829f921dd0345e04e301df6b3fa8017fad4d7e7c889697bb5800a58. The image itself has no Python; the host runtime was mounted into the disposable container.

### Compatibility-probe controls

| Control | Probe evidence | Status |
|---|---|---|
| Python runtime | Python 3.15.2 started inside Fedora ARM64; platform output reported Linux aarch64 and glibc 2.44 | PASS — compatibility only |
| Runtime content | /usr/bin/python3.15, libpython3.15, and /usr/lib64/python3.15 were mounted read-only; /proc/self/mountinfo showed ro for each | PASS |
| Rootless/user namespace | Podman host reports rootless true; container used userns=keep-id; process uid/gid 1000 | PASS |
| Network | --network=none; /proc/net/dev showed only lo; no external probe/request made | PASS — this invocation |
| Root filesystem | --read-only; attempted root write was denied | PASS |
| Input boundary | Empty /input tmpfs mounted ro,size=1m; attempted write returned status 1 | PASS — empty input only |
| Output boundary | Separate /output tmpfs, rw,size=1m; write returned status 0; df showed 1024 KiB | PASS — probe output only |
| Process/resource controls | cpu.max=100000 100000; memory.max=536870912; pids.max=32; CapEff=0; NoNewPrivs=1; Seccomp=2 | PASS |
| Secret/repository exclusion | No credentials, secret env file, user home, repository, Registry, or Knowledge Base was passed or mounted; only runtime mounts and temporary input/output tmpfs were present | PASS — compatibility probe only |
| E1 source/workflow | Candidate code was not mounted or run | NOT TESTED |
| SYN-A1-01..15 | No fixtures created and no scenario executed | NOT RUN |

The runtime compatibility check succeeded without installation, pull, download, or an external network request. Runtime and stdlib mounts were read-only. The check did not execute E1 v0.2 or create fixture data.

### CP-02 remains open

The compatibility result does not establish any full E1-CAP as met. The E1 workflow, actual synthetic fixture bundle and hashes, all SYN-A1 scenarios/subcases, SYN-A1-09 oracle validation, and evidence review independent of execution remain outstanding. CP-02 stays BLOCKED pending completion and review of those formal results.
## 5. Authority and status separation

E1 v0.2 is selected only for synthetic CP-02 evaluation. The compatibility probe did not access the source URL, inspect Record 57 values, transmit a handoff, run E1, execute a SYN-A1 scenario, decide G1, or grant Production. Unit tests and the compatibility probe do not close CP-02. Actual A1 remains unperformed.

## 6. Source records

- DER-001 v1.0 — blob `ef92e8f7df5b29da5bc14f47de7163d6f37c4435`.
- ROA-001 v1.0 — blob `56186b0615d0a149d3ddc63f1ee27f8eefa1e707`.
- EIS-001 v0.1 — blob `33f779043c618ec5ee04ff6b57658a019a1854b4`.
- STP-001 v1.0 — blob `64f5eca45b680d820d2ad53641ccaec5126ba3ca`.
- ID-15N Runtime Feasibility Results v1.0 — blob `17a3b6741f484285d2c2469874a8ef459e690012`.

No actual A1 or SYN-A1 scenario is claimed. The disposable Python compatibility check is environment evidence only, not an E1 workflow or CP-02 test.


## 7. Latest boundary recheck and candidate safety finding

### Empty-probe boundary evidence

At baseline main `0403fd074c4927c8978d721efe6385e706ab8628`, a fresh disposable Fedora ARM64 container was run with the pre-existing image pinned by digest and `--pull=never`. The empty probe used `--network=none`, `--read-only`, `--cap-drop=ALL`, `no-new-privileges`, rootless `userns=keep-id`, one CPU, 256 MiB memory, and a 16-process limit.

A standalone rootfs check showed `/` as `ro` in mountinfo, no separate `/usr/share` mount, and a denied write under `/usr/share`. A combined probe started Python 3.15.2/aarch64 with read-only executable/libpython/stdlib mounts, an empty read-only 1 MiB `/input`, and distinct writable 1 MiB `/output`. It observed only loopback, `CapEff=0`, `NoNewPrivs=1`, `Seccomp=2`, `cpu.max=100000 100000`, `memory.max=268435456`, and `pids.max=16`. No candidate, fixture, repository, Registry, Knowledge Base, credential, or secret was mounted or supplied; no external request was made.

These are environment-control probes only. The candidate and populated fixture mounts were absent; no scenario-level result or hash exists.

### E1 v0.2 candidate data-boundary defect

The current E1 v0.2 source blob `70592a5112a46e4761c57b913fa99f73970455d9` hard-codes `registry_record: "57"` in its synthetic output builder and defaults workbook reading to that identifier. STP-001 §6 requires an invented namespace unrelated to the real operational Registry identifier. Passing a synthetic fixture to the unchanged candidate would therefore emit that real identifier even if the fixture row itself used an invented ID.

No fixture was created and E1 was not run. SYN-A1-01..15 and all variants remain BLOCKED / NOT RUN; SYN-A1-09 oracles were not run; RT-10/RT-11/RT-12 were not reassessed; full capability evidence remains 0/16. CP-02 remains BLOCKED.

### Required next action

A bounded candidate change proposal must remove the hard-coded operational identifier and make the synthetic task/record identifiers explicit and fixture-driven, or Human Authority must select another already-available candidate. Any changed candidate needs a new version/blob identity and review before fixture preparation. No implementation, installation, download, or host/runtime/network configuration change was made under this CP-02 test scope.
