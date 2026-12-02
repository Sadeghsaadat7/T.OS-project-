# TOS — UC-01 / A1 / E1 CP-02 Evidence Gap Matrix

| Document Control | Value |
|---|---|
| Document ID | TOS-INTSEC-UC01-A1-CP02-EGM-001 |
| Version | 1.1 |
| Date | 2026-12-02 |
| Status | FINAL — ACCEPTED BY HUMAN AUTHORITY |
| Workstream | UC-01 / A1 / E1 — CP-02 |
| Supersedes | Matrix v1.0 for current candidate evidence; v1.0 preserved as the pre-prototype snapshot |

## 1. Current decision

**CP-02 remains BLOCKED.** A synthetic-only prototype source now exists, but the prototype is not approved as the exact E1 candidate, has not been exercised against SYN-A1-01..15, and has no approved exact runtime/environment. The 11 unit tests below establish component behavior only.

## 2. Prototype identity and verification

- Source: [`e1_executor.py`](TOS_E1_Executor_Prototype/e1_executor.py)
- Tests: [`test_e1_executor.py`](TOS_E1_Executor_Prototype/test_e1_executor.py)
- Documentation: [prototype README](TOS_E1_Executor_Prototype/README.md)
- Source publication commit: `5f94f2050bbe156afcab372479fe9e69d890cc55`.
- Python compile check: passed.
- Unit tests: 11 passed, 0 failed, using synthetic Markdown/XLSX input generated in a temporary directory.

Test coverage includes 11-reference count, SHA identity checking, unique Registry row extraction, duplicate row rejection, formula and external relationship rejection, input preservation, output overwrite refusal, traversal denial, actual-mode exclusion, and a Python socket-construction guard.

No test in this list runs SYN-A1-01..15 or proves OS-level isolation.

## 3. Capability matrix

| Capability | Current CP-02 evidence |
|---|---|
| E1-CAP-01 Task/scope control | Partial structure only; no complete candidate workflow run |
| E1-CAP-02 Mandatory-reference preflight | Unit test covers count and digest checks; actual 11 current references and versions not verified as a bundle |
| E1-CAP-03 Structured inputs | Synthetic OOXML parsing tested; actual Registry workbook mapping not tested |
| E1-CAP-04 Exact-value preservation | Partial through raw cell strings; no scenario-level proof |
| E1-CAP-05 Registry reconciliation | One configured synthetic row parser; no actual Record 57 reconciliation |
| E1-CAP-06 Metadata-state separation | Output fields exist; complete A1 behavior not scenario-tested |
| E1-CAP-07 Observer intake | Not implemented |
| E1-CAP-08 Integrity separation | Output fields stay UNVERIFIED; complete workflow not implemented |
| E1-CAP-09 Criteria mapping | IDs are emitted as incomplete; authoritative criteria are not parsed/applied |
| E1-CAP-10 Eligibility support | Reserved for human decision; no automated disposition logic |
| E1-CAP-11 Required output | Partial synthetic contract sample only |
| E1-CAP-12 Status separation | Distinct sample fields; not fully implemented or scenario-tested |
| E1-CAP-13 Traceability/reproducibility | SHA fields and run metadata present; full provenance not proven |
| E1-CAP-14 Fail-closed behavior | Several unit-level failures tested; 15 scenario set not run |
| E1-CAP-15 Controlled output boundary | Application checks only; no enforced filesystem boundary evidence |
| E1-CAP-16 No external integration | CLI has no actual mode and Python guard tested; OS egress denial not established |

**CP-02 conclusion:** 0/16 capabilities are established as fully met for an approved named candidate. “0/16” is not a claim that the code has no useful behavior; it reflects the CP-02 evidence threshold and the absence of the required integrated scenario evidence.

## 4. Environment evidence and current blocker

The current Codex session reported Windows 11 build 26300, Python 3.13.5/AMD64, and a Podman 6.2.1 client identifying its binary target as windows/arm64. Podman could not connect to its local socket; WSL and CIM commands were denied access; Git CLI could not resolve github.com. GitHub MCP remained usable for repository operations.

This environment cannot currently be used to establish the required WSL/Podman security controls. These session restrictions do not prove a failure of the underlying host. The actual Registry XLSX could not be read through the text-only blob tool, so sheet name, header row, ID column, and current content compatibility remain unresolved.

Still missing for CP-02:
1. Approved exact candidate identity and scope.
2. Exact target environment identity and runtime configuration.
3. Current 11-reference bundle with actual content/version/status checks.
4. Actual workbook mapping and Record 57 reconciliation.
5. OS-enforced input/output boundary and Registry/repository separation.
6. Non-sensitive evidence of secret exclusion.
7. Externally enforced egress denial for the exact environment.
8. Accepted SYN-A1-01..15 results and independent evidence review.
9. RT-10/RT-11 disposition and RT-12 deferral against the selected runtime.

## 5. Authorization and status separation

The synthetic-only prototype does not enable actual A1. It does not browse or fetch the source URL, use credentials, make provider calls, mutate the Registry, transmit a handoff, make G1, or grant Production. A successful unit-test run does not close CP-02 or authorize the accepted synthetic scenarios by itself.

## 6. Source records

- DER-001 v1.0 — blob `ef92e8f7df5b29da5bc14f47de7163d6f37c4435`.
- ROA-001 v1.0 — blob `56186b0615d0a149d3ddc63f1ee27f8eefa1e707`.
- EIS-001 v0.1 — blob `33f779043c618ec5ee04ff6b57658a019a1854b4`.
- STP-001 v1.0 — blob `64f5eca45b680d820d2ad53641ccaec5126ba3ca`.
- ID-15N Runtime Feasibility Results v1.0 — blob `17a3b6741f484285d2c2469874a8ef459e690012`.

No actual A1, SYN-A1 scenario, or CP-02 environment test is claimed.
