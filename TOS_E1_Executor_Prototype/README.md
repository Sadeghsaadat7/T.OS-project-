# TOS E1 synthetic contract-sample prototype v0.3

This is a local implementation prototype for the accepted EIS-001 v0.1 design. It is **not** an approved E1 candidate, does not close CP-02, and is not an actual A1 executor release.

## Implemented in this prototype

- Exact R01–R11 preflight manifest shape, UTF-8 version/status markers, SHA-256 and Git blob SHA-1 checks.
- Read-only OOXML parsing for one explicitly mapped worksheet and one exact Registry record; formulas, duplicates, macros, and external workbook links fail closed.
- Separate input/output roots, path containment checks, no overwrite, and a synthetic contract output.
- Application-level Python audit guards for common socket, HTTP-client, and process-launch events.
- Explicitly incomplete criteria ledger; `REQUIRES HUMAN DECISION` eligibility; no G1 or A2 handoff.
- Synthetic exact-field reconciliation with preserved conflicts, metadata-state checks, supplied observer-record validation (without URL access), complete criterion-ID ledger checks, output/status-separation validation, and reproducibility canonicalization.
- Fixture-driven synthetic task, candidate, and Registry record identities in reserved `SYN-TASK-*`, `SYN-CAND-*`, and `SYN-REC-*` namespaces; no operational Registry-ID fallback.
- CLI exposes synthetic mode only. There is no actual A1 mode.

## Local verification

Run with Python 3.13 or later and the standard library only:

```powershell
python -m unittest -v test_e1_executor.py
```

The 19 unit tests are defined to use temporary synthetic Markdown and OOXML workbook inputs. The v0.3 safety remediation has not been executed or test-verified. They do not exercise the 15 accepted SYN-A1 scenarios, the actual Registry row, or an approved CP-02 environment. The added validators cover isolated contract behaviors only; they are not an integrated A1 workflow.

## Security and readiness limits

The Python audit hook is application-level defense in depth, not an OS-enforced network boundary. This prototype does not demonstrate isolated filesystem mounts, secret exclusion, offline egress denial, process-user isolation, or the exact environment's security configuration. It is not safe to use with actual A1 inputs until CP-02 is separately assessed and approved and all controlling execution gates are satisfied.

The actual Registry workbook's structure was verified separately; see the structure-only note below. The real Registry row values were not read, the prototype was not run against the real workbook, and parser compatibility remains unverified.

## Structure-only workbook check (2026-12-02)

The canonical workbook's Git Blob SHA is `ea6a6bbbfa2098e749b0f46dfd041b3d37cd15f7`; the 24,968-byte file's SHA-256 is `90e8ff5c496fbf193f05147266c2c4f35d42eeaf8a7b6c0ec1666e9f4ebc5e83`. The `Registry` sheet has header row 1 and identifier column `Record Number`. Only structure was inspected; no Record 57 value was read.

