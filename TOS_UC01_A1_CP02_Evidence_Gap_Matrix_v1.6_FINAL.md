# TOS — UC-01 / A1 / E1 CP-02 Evidence Gap Matrix

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-EGM-001 |
| Version | 1.6 |
| Date | 2026-12-02 |
| Status | FINAL — PUBLISHED; ACCEPTANCE OF THIS REVISION NOT CLAIMED |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Supersedes | Matrix v1.5 for current runtime inventory and decision readiness; earlier versions preserved |

## 1. Current decision

**CP-02 remains BLOCKED.** Inventory found two Python 3.13+ runtimes by version/architecture: Windows CPython 3.13.5 ARM64 and WSL-host Python 3.15.2 aarch64 at /usr/bin/python3. Neither is approved as the exact E1 runtime: the Windows interpreter is outside the Linux container, while the WSL interpreter is on the Podman host and has no demonstrated E1 isolation. The existing Fedora ARM64 image still has no Python 3. The exact candidate choice, safe runtime boundary, read-only inputs, bounded output, secret exclusion, and 15-scenario evidence remain open. No fixtures or SYN-A1 scenarios were run. See [CP-02 Environment and Runtime Inventory Report v1.1](TOS_UC01_A1_CP02_Environment_and_Runtime_Inventory_Report_v1.1_FINAL.md).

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

## 4. Current runtime inventory and execution blocker

### Read-only inventory

- Windows host Python: CPython 3.13.5, 64-bit ARM64; executable path C:\\Users\\Microsoft\\AppData\\Local\\Programs\\Python\\Python313\\python.exe. It is a pre-existing Windows runtime, not a Python runtime inside the Fedora Linux container.
- WSL Podman-machine Python: Python 3.15.2, aarch64, Linux WSL2; path /usr/bin/python3. This is on the Podman machine host, not inside a bounded E1 container. Running E1 directly there would not establish the STP isolation requirements.
- Local Podman images, read only:
  - quay.io/fedora/fedora:latest — Linux ARM64; listed digest sha256:92837d4834c1cff45cc2d534b655489b8e536271de1897932117e396cc9980c5; image ID e838c6ec3829f921dd0345e04e301df6b3fa8017fad4d7e7c889697bb5800a58. This image has no python3 executable.
  - quay.io/podman/machine-os:6.2 — Linux ARM64; listed digest sha256:d8bfbf2dbf269571afa85b59c0280789c32021eea0a8a3947e3e0560fd214e8b; image ID e5ff007da8e1b720cb7d706b2a4682deafc2be7e5c0440f234b7dd2dd34db3ca. This is the Podman machine OS image, not selected as a test image.
- No Docker executable was present in the inspected PowerShell command inventory. No image was run, pulled, or downloaded during this inventory.

### Previously established host facts

The Podman client/server are 6.2.1. The machine is podman-machine-default, Running on WSL2, with 2 CPUs, 4 GiB memory, and 50 GiB disk. The server reports Fedora 45/Linux ARM64 and kernel 6.18.58.1-microsoft-standard-WSL2, netavark, rootless true, seccomp enabled, AppArmor disabled, and SELinux disabled. An existing bridge network is not marked internal. The earlier disposable smoke check showed that --network=none exposes only loopback and --read-only rejects a root-filesystem write; it did not prove complete E1 isolation.

### Run disposition and open evidence

E1 v0.2 source blob is 70592a5112a46e4761c57b913fa99f73970455d9. Its README says it is not an approved CP-02 candidate and requires Python 3.13 or later. Although compatible versions exist on the Windows and WSL hosts, no approved bounded E1 runtime is identified. No candidate code was run, fixtures were not created, and SYN-A1-01..15 remain BLOCKED before execution; no scenario or fixture hashes exist.

Before any formal run:
1. Human Authority must confirm E1 v0.2 as the exact synthetic-only candidate or designate another candidate.
2. Human Authority must designate the exact pre-existing runtime and host. The WSL Python is on the Podman host; the Windows Python is outside the Linux container. Neither has yet been shown to satisfy the approved isolation boundary.
3. Record direct evidence for read-only synthetic inputs, a separate bounded output location, no unrelated host paths or secrets, and offline enforcement for the exact E1 invocation.
4. Only then prepare the STP-001 v1.0 synthetic fixtures and manifest, validate the SYN-A1-09 oracles, execute all scenarios/subcases, record hashes, and review evidence independently.
5. Record RT-10/RT-11 disposition and RT-12 deferral for the selected runtime.

The 0/16 capability conclusion is unchanged. Runtime presence alone does not upgrade capability evidence or close CP-02.
## 5. Authority and status separation

The prototype remains synthetic-only. This review did not access the source URL, inspect Record 57 values, transmit a handoff, make G1, or grant Production. Unit-test success and workbook structure verification do not close CP-02. Actual A1 remains unperformed.

## 6. Source records

- DER-001 v1.0 — blob `ef92e8f7df5b29da5bc14f47de7163d6f37c4435`.
- ROA-001 v1.0 — blob `56186b0615d0a149d3ddc63f1ee27f8eefa1e707`.
- EIS-001 v0.1 — blob `33f779043c618ec5ee04ff6b57658a019a1854b4`.
- STP-001 v1.0 — blob `64f5eca45b680d820d2ad53641ccaec5126ba3ca`.
- ID-15N Runtime Feasibility Results v1.0 — blob `17a3b6741f484285d2c2469874a8ef459e690012`.

No actual A1 or SYN-A1 scenario is claimed. The disposable bare-container smoke check is environment evidence only, not an E1 or CP-02 test.
