# TOS — UC-01 / A1 / E1 CP-02 Evidence Gap Matrix

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-EGM-001 |
| Version | 1.5 |
| Date | 2026-12-02 |
| Status | FINAL — PUBLISHED; ACCEPTANCE OF THIS REVISION NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Supersedes | Matrix v1.4 for current environment and synthetic-run readiness; earlier versions preserved |

## 1. Current decision

**CP-02 remains BLOCKED.** Direct host evidence identifies a running Podman/WSL2 environment, and a disposable bare-container smoke check confirmed that --network=none exposes only loopback and --read-only denies a root-filesystem write. E1 v0.2 is not approved as a candidate in its README; the existing Fedora ARM64 image has no Python 3; the exact E1 runtime, bounded input/output mounts, secret exclusion, and 15-scenario execution remain unestablished. No SYN-A1 scenario or fixture was run or created. See [CP-02 Environment and Synthetic-Run Readiness Report v1.0](TOS_UC01_A1_CP02_Environment_and_Synthetic_Run_Readiness_Report_v1.0_FINAL.md).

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
| E1-CAP-15 Controlled output boundary | Application checks only; no enforced filesystem boundary evidence |
| E1-CAP-16 No external integration | CLI has no actual mode and a Python socket guard; OS egress denial not established |

**Conclusion:** 0/16 capabilities are established as fully met for an approved named candidate. This evidence threshold does not mean the prototype has no useful component behavior.

## 4. Current environment evidence and execution blocker

### Direct observations

- Windows Podman client: version 6.2.1, windows/arm64.
- Existing machine: podman-machine-default, WSL provider, state Running, 2 CPUs, 4 GiB memory, 50 GiB disk; WSL reports default version 2.
- Podman server: version 6.2.1, Fedora 45, linux/arm64, kernel 6.18.58.1-microsoft-standard-WSL2; network backend netavark.
- Podman reports rootless execution and seccomp enabled; AppArmor and SELinux are disabled. An existing bridge network is not marked internal, so default-network egress denial is not established.
- Existing Fedora image identity: quay.io/fedora/fedora@sha256:1b7de052bf9438e35200fcf509d96c12468be08e09b74259f2ba9169a3a67166, linux/arm64. The image has no python3 executable.
- A disposable bare-container smoke check used --network=none and exposed only lo; --read-only rejected a write to the container root filesystem. No E1 source, fixture, repository path, secret, or external endpoint was used. This confirms those controls are available for a bare container invocation only; it does not establish the complete E1 test workspace.

### Run disposition

The E1 v0.2 source is identified by blob 70592a5112a46e4761c57b913fa99f73970455d9; its README says it is not an approved E1 candidate and requires Python 3.13 or later. No such runtime was available inside the existing isolated ARM64 image. No software was installed or downloaded. The candidate was not run, fixtures were not prepared, and no input/output hashes or scenario evidence exist. SYN-A1-01..15 are BLOCKED before execution; no PASS/FAIL scenario result is claimed.

### Still required before a formal run

1. Human Authority confirmation of the exact E1 candidate and synthetic-only test scope.
2. An already-available compatible Python 3.13+ runtime in the approved environment; installation/download is outside this authorization.
3. Direct evidence for separate read-only synthetic inputs, a bounded output mount, exclusion of unrelated host paths and secrets, and the exact offline configuration for the E1 invocation.
4. Synthetic fixtures and manifest per STP-001 v1.0, including independently validated SYN-A1-09 oracles; preserve input/output SHA-256 evidence.
5. Execution of every SYN-A1-01..15 case and subcase, followed by evidence review independent of execution.
6. RT-10/RT-11 disposition and RT-12 deferral against the selected runtime.

The 0/16 capability conclusion remains unchanged. The available bare-container smoke check does not upgrade any E1-CAP rating or close CP-02.

## 5. Authority and status separation

The prototype remains synthetic-only. This review did not access the source URL, inspect Record 57 values, transmit a handoff, make G1, or grant Production. Unit-test success and workbook structure verification do not close CP-02. Actual A1 remains unperformed.

## 6. Source records

- DER-001 v1.0 — blob `ef92e8f7df5b29da5bc14f47de7163d6f37c4435`.
- ROA-001 v1.0 — blob `56186b0615d0a149d3ddc63f1ee27f8eefa1e707`.
- EIS-001 v0.1 — blob `33f779043c618ec5ee04ff6b57658a019a1854b4`.
- STP-001 v1.0 — blob `64f5eca45b680d820d2ad53641ccaec5126ba3ca`.
- ID-15N Runtime Feasibility Results v1.0 — blob `17a3b6741f484285d2c2469874a8ef459e690012`.

No actual A1 or SYN-A1 scenario is claimed. The disposable bare-container smoke check is environment evidence only, not an E1 or CP-02 test.

