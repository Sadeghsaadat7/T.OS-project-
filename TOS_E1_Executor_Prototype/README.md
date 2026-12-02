# TOS E1 synthetic contract-sample prototype

This is a local implementation prototype for the accepted EIS-001 v0.1 design. It is **not** an approved E1 candidate, does not close CP-02, and is not an actual A1 executor release.

## Implemented in this prototype

- Exact R01–R11 preflight manifest shape, UTF-8 version/status markers, SHA-256 and Git blob SHA-1 checks.
- Read-only OOXML parsing for one explicitly mapped worksheet and one exact Registry record; formulas, duplicates, macros, and external workbook links fail closed.
- Separate input/output roots, path containment checks, no overwrite, and a synthetic contract output.
- Application-level Python audit guards for common socket, HTTP-client, and process-launch events.
- Explicitly incomplete criteria ledger; `REQUIRES HUMAN DECISION` eligibility; no G1 or A2 handoff.
- CLI exposes synthetic mode only. There is no actual A1 mode.

## Local verification

Run with Python 3.13 or later and the standard library only:

```powershell
python -m unittest -v test_e1_executor.py
```

The unit tests use temporary synthetic Markdown and OOXML workbook inputs. They do not exercise the 15 accepted SYN-A1 scenarios, the actual Registry workbook, or an approved CP-02 environment.

## Security and readiness limits

The Python audit hook is application-level defense in depth, not an OS-enforced network boundary. This prototype does not demonstrate isolated filesystem mounts, secret exclusion, offline egress denial, process-user isolation, or the exact environment's security configuration. It is not safe to use with actual A1 inputs until CP-02 is separately assessed and approved and all controlling execution gates are satisfied.

The actual Registry workbook was not supplied to this local prototype. Its sheet name, header row, identifier column, and parsing compatibility remain unverified. Do not fill the mapping by guessing.

