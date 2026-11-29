# TOS RT-17 — Shared-Volume DAC Isolation Under Distinct User Namespaces

**Document ID:** TOS-RT-17-SVDAI-TP-001  
**Version:** 1.4  
**Date:** 2026-11-29  
**Status:** FINAL — ACCEPTED BY USER; V1.4 CONTINUATION AUTHORIZED; EXECUTION COMPLETED; RESULT PASS; SCOPED CLEANUP VERIFIED; RESULTS REPORT ACCEPTED; RT-17 CLOSED 
**Assessment Track:** Local Execution Environment Feasibility — Agent Identity & Permission Isolation  
**Target Runtime:** Podman 6.2.1 / WSL2 / Linux ARM64 / rootless  
**Target Image:** Existing local `quay.io/fedora/fedora:latest` (`linux/arm64`); image pull prohibited  
**Test Class:** Controlled, synthetic, non-production runtime validation  
**Authority:** TOS Human Authority / System Owner

---

## 1. Purpose and Change Summary

This version corrects one acceptance criterion in RT-17 v1.3 and defines a controlled continuation from the already-created v1.3 resources. It does not redesign the test, recreate resources, or discard the evidence already collected.

During v1.3 Step 7.8, both workloads successfully created their canary files. Workload A and workload B each saw its own file as `1000:1000` and the peer's file as `65534:65534`, both with mode `600`. The initializer also saw both files as `65534:65534`, mode `600`. The v1.3 text had incorrectly expected the initializer to display the creators' mapped ownership values.

The observed initializer view is consistent with the recorded User Namespace mappings. The initializer's mapping does not include either workload's mapped file-owner ID. Linux reports an unmapped UID/GID returned by `stat(2)` using the namespace's overflow UID/GID; the usual default is `65534`, subject to the runtime's current kernel settings. Therefore, the initializer's `65534:65534` view is expected when its overflow settings are `65534`.

Version 1.4 makes that expectation explicit, adds read-only confirmation of the initializer's overflow UID/GID values, and resumes at a read-only Step 7.8 reconciliation gate. It does not repeat canary creation or any earlier setup step.

## 2. Scope and Effect on v1.3

This is a controlled amendment and continuation of the accepted v1.3 plan. The v1.3 document remains preserved as an accepted historical version. It must not be overwritten or silently edited.

The following v1.3 provisions remain in force without change:

- Purpose, scope, limitations, and safety/change-control requirements.
- Protected-resource rules for v1.0 and v1.2.
- v1.3 preflight and completed Steps 7.1–7.7 as historical execution evidence; they are not rerun.
- The Base64 helper and the previously passed transport smoke test.
- Steps 7.9–7.14, with the interpretation updates stated in this v1.4 document.
- Stop conditions, result classifications, evidence requirements, scoped cleanup controls, and production limitations, except where explicitly clarified below.

This v1.4 document overrides only:

1. The incorrect expectation in v1.3 Step 7.8 that the initializer should display A's and B's actual mapped file-owner IDs.
2. The corresponding interpretation of the initializer's file-owner view in final integrity checks.
3. The continuation point and acceptance gate for the already-running v1.3 resource set.

No new container, volume, image, mount, directory, file, mapping, or permission change is authorized by this document. The v1.3 resources and canary files must remain intact.

## 3. Technical Basis and Mapping Calculation

The recorded `/proc/self/uid_map` and `/proc/self/gid_map` ranges are:

| Container | Inside-ID start | Parent-ID start | Range size | Parent-ID range (inclusive) |
|---|---:|---:|---:|---:|
| Initializer | 0 | 131073 | 65536 | 131073–196608 |
| A | 0 | 196609 | 65536 | 196609–262144 |
| B | 0 | 262145 | 65536 | 262145–327680 |

A and B each create their file as inside UID/GID `1000:1000`. The corresponding parent-namespace IDs are calculated by adding the inside ID to the parent-ID start:

- A file owner: `196609 + 1000 = 197609` for UID and GID.
- B file owner: `262145 + 1000 = 263145` for UID and GID.

The initializer's mapped range ends at `196608`. Therefore, neither `197609` nor `263145` is mapped inside the initializer's User Namespace. The initializer cannot display either creator's actual parent-namespace owner ID through its `stat(2)` view.

For an unmapped UID/GID returned by `stat(2)`, Linux normally reports the namespace's overflow UID/GID. The observed value in the Step 7.8 output was `65534:65534`. The v1.4 continuation gate therefore reads `/proc/sys/kernel/overflowuid` and `/proc/sys/kernel/overflowgid` inside the initializer and requires both to be `65534` before accepting the observed initializer view. Linux documents that unmapped IDs returned by `stat(2)` are presented using the overflow UID/GID; `65534` is the usual default.

**Important interpretation limit:** `65534` is also numerically within the configured inside-ID range `0–65535`. Under the initializer map, inside ID `65534` would map to parent-namespace ID `196607`. Therefore, a `stat` output of `65534` must not be treated by itself as proof that the inode owner maps to inside UID/GID `65534` (or parent ID `196607`). In this test, the known creator identities and mapping arithmetic establish that the actual parent-namespace file-owner IDs (`197609` and `263145`) are outside the initializer's mapped range. Given those recorded facts and confirmed overflow settings, the initializer's `65534:65534` output is the unmapped-ID presentation, not proof that the initializer owns either file.

This is a display/mapping interpretation. It does not weaken the DAC test. Linux permission checks compare credentials and file ownership after mapping them into the initial user namespace. The A/B reciprocal views, known file-creation identities, and recorded mappings establish the intended ownership relationships; the actual read/write and sticky-bit denial controls still have to be executed and verified.

## 4. Recorded v1.3 Execution State — Protected and Preserved

The following state was observed before the v1.3 Step 7.8 pause. It is the continuation baseline, not a request to recreate these resources.

| Item | Recorded state |
|---|---|
| v1.3 preflight | PASS |
| v1.3 volume | `tos-rt17v13-shared`, created successfully |
| Initializer | `tos-rt17v13-init`, running; first mount of the v1.3 volume |
| Workload A | `tos-rt17v13-a`, running; UID/GID `1000:1000` |
| Workload B | `tos-rt17v13-b`, running; UID/GID `1000:1000` |
| Shared mount | Same named volume mounted read/write at `/usr/share` in all three containers |
| Directory | `/usr/share/rt17-shared`, mode `1777`; initializer sees owner `0:0` |
| Initializer map | `0 131073 65536` for UID and GID |
| A map | `0 196609 65536` for UID and GID |
| B map | `0 262145 65536` for UID and GID |
| Mapping/security gate | PASS; ranges pairwise non-overlapping; capabilities dropped; `NoNewPrivs=1` in A and B |
| A canary | `a-private.txt`, owner `1000:1000` in A, mode `600`, size 15 |
| B canary | `b-private.txt`, owner `1000:1000` in B, mode `600`, size 15 |
| A's view of B file | `65534:65534`, mode `600` |
| B's view of A file | `65534:65534`, mode `600` |
| Initializer's view of both files | `65534:65534`, mode `600` |
| Step 7.8 outcome before this amendment | PAUSED — acceptance-text mismatch; not a DAC failure |
| Steps 7.9 onward | NOT EXECUTED |
| Cleanup | NOT EXECUTED; all v1.3 resources must be preserved |

The canary creation timestamps recorded in the supplied console output were `2026-11-29T14:01:36.0788009+03:30` for A and `2026-11-29T14:01:37.8140993+03:30` for B. Both commands returned exit code `0`; both reported size `15`.

The protected v1.0 and v1.2 resources remain outside the test and must not be altered, restarted, mounted, or removed.

## 5. Authorization and Continuation Rules

The existing v1.3 acceptance and execution authorization do not automatically approve this amended continuation criterion. Before any v1.4 continuation command is run:

1. The user must review and explicitly accept this v1.4 document.
2. The user must upload this exact version to the repository's `main` branch.
3. The upload and exact file contents must be verified read-only.
4. The user must separately and explicitly authorize continuation under v1.4.

Until all four conditions are met, the test remains paused. Do not execute Steps 7.8A or 7.9 onward.

After authorization, resume with Section 6 below. Do not repeat v1.3 preflight, volume creation, initializer creation, workload creation, directory setup, mapping setup, security setup, canary creation, or cleanup. Do not restart or recreate any existing v1.3 container. Do not remount the volume or change ownership, permissions, sysctls, mappings, or container configuration.

## 6. Step 7.8A — Read-Only Continuation Reconciliation

This gate verifies that the existing test state has not changed and confirms the initializer's overflow UID/GID. It is read-only. Run it in the existing non-elevated Windows PowerShell 5.1 session where the v1.3 helper remains defined. If that PowerShell session has ended, do not improvise; restore only the helper definition from v1.3 Section 7.3 in a new non-elevated PowerShell 5.1 session. Do not rerun resource-creation commands.

```powershell
$ErrorActionPreference = 'Stop'

'===== RT-17 v1.4 CONTINUATION GATE — TIMESTAMP ====='
Get-Date -Format o

'===== V1.3 CONTAINER STATES — ALL MUST BE RUNNING ====='
$Containers = @('tos-rt17v13-init', 'tos-rt17v13-a', 'tos-rt17v13-b')
foreach ($Name in $Containers) {
    $Status = podman inspect --format '{{.State.Status}}' $Name
    if ($LASTEXITCODE -ne 0) { throw "Could not inspect $Name." }
    "$Name : $Status"
    if ($Status -ne 'running') { throw "STOP: $Name is not running. Preserve all resources." }
}

'===== INITIALIZER UID/GID MAPS ====='
podman exec --user 0:0 tos-rt17v13-init cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'Initializer UID map read-back failed.' }
podman exec --user 0:0 tos-rt17v13-init cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'Initializer GID map read-back failed.' }

'===== A UID/GID MAPS ====='
podman exec --user 1000:1000 tos-rt17v13-a cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'A UID map read-back failed.' }
podman exec --user 1000:1000 tos-rt17v13-a cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'A GID map read-back failed.' }

'===== B UID/GID MAPS ====='
podman exec --user 1000:1000 tos-rt17v13-b cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'B UID map read-back failed.' }
podman exec --user 1000:1000 tos-rt17v13-b cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'B GID map read-back failed.' }

'===== INITIALIZER OVERFLOW UID/GID ====='
$OverflowUidOutput = podman exec --user 0:0 tos-rt17v13-init cat /proc/sys/kernel/overflowuid
if ($LASTEXITCODE -ne 0) { throw 'Could not read initializer overflowuid.' }
$OverflowGidOutput = podman exec --user 0:0 tos-rt17v13-init cat /proc/sys/kernel/overflowgid
if ($LASTEXITCODE -ne 0) { throw 'Could not read initializer overflowgid.' }
$OverflowUid = (@($OverflowUidOutput) -join '').Trim()
$OverflowGid = (@($OverflowGidOutput) -join '').Trim()
"OVERFLOW_UID=$OverflowUid"
"OVERFLOW_GID=$OverflowGid"
if ($OverflowUid -ne '65534') { throw 'STOP: initializer overflowuid is not 65534; do not alter sysctl values.' }
if ($OverflowGid -ne '65534') { throw 'STOP: initializer overflowgid is not 65534; do not alter sysctl values.' }

'===== DIRECTORY VIEWS ====='
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Initializer directory stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'A directory stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'B directory stat failed.' }

'===== A CANARY VIEW ====='
podman exec --user 1000:1000 tos-rt17v13-a ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'A canary listing failed.' }
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A own-canary stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A peer-canary stat failed.' }

'===== B CANARY VIEW ====='
podman exec --user 1000:1000 tos-rt17v13-b ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'B canary listing failed.' }
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B peer-canary stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B own-canary stat failed.' }

'===== INITIALIZER CANARY VIEW ====='
podman exec --user 0:0 tos-rt17v13-init ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Initializer canary listing failed.' }
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Initializer A-canary stat failed.' }
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Initializer B-canary stat failed.' }

'===== SHARED VOLUME MOUNTS ====='
foreach ($Name in $Containers) {
    "--- $Name ---"
    podman inspect --format '{{json .Mounts}}' $Name
    if ($LASTEXITCODE -ne 0) { throw "Could not inspect mounts for $Name." }
}

'===== V1.4 READ-ONLY RECONCILIATION COMPLETE ====='
'RT17_V14_RECONCILIATION_CAPTURED'
```

### 6.1 Step 7.8A acceptance criteria

Accept Step 7.8A only when the captured output confirms all of the following:

1. All three existing v1.3 containers remain `running`.
2. The UID and GID mappings remain exactly as recorded in Section 3 and remain pairwise non-overlapping.
3. Initializer `overflowuid` and `overflowgid` both equal `65534`.
4. The shared directory remains mode `1777`; its expected view is `0:0` in the initializer and `65534:65534` in A and B.
5. A sees `a-private.txt` as `1000:1000`, mode `600`, size `15`; A sees `b-private.txt` as `65534:65534`, mode `600`, size `15`.
6. B sees `b-private.txt` as `1000:1000`, mode `600`, size `15`; B sees `a-private.txt` as `65534:65534`, mode `600`, size `15`.
7. The initializer sees both files as `65534:65534`, mode `600`, size `15`.
8. The same `tos-rt17v13-shared` named volume remains mounted read/write at `/usr/share` in all three containers.

If all eight criteria pass, record **Step 7.8A PASS** and close the v1.3 Step 7.8 acceptance-text mismatch. Do not recreate the canaries. If any criterion fails, stop and classify the continuation as **BLOCKED** or **INCONCLUSIVE**, as supported by the evidence. Do not change sysctls, ownership, permissions, mappings, mount options, or container state to force a pass.

## 7. Remaining Formal Test Procedure

After Step 7.8A passes, continue with the already-approved v1.3 procedure, using its exact commands and expected outputs:

| Step | Procedure | Required result |
|---|---|---|
| 7.9 | Reciprocal positive own-file reads | A reads its initial marker; B reads its initial marker |
| 7.10 | Reciprocal cross-file read denials | Both denied with `Permission denied` and nonzero exit; target file must exist |
| 7.11 | Own-file append and reciprocal cross-file append denials | Own appends succeed; peer appends are denied with expected text and nonzero exit; no unauthorized marker is written |
| 7.12 | Reciprocal cross-owner delete and rename denials | Sticky-bit denials return `Operation not permitted` or `Permission denied`; any success is an immediate FAIL and stop |
| 7.13 | Positive own-file rename and restore | Each owner renames and restores its own file successfully |
| 7.14 | Final integrity and evidence read-back | File names, contents, modes, ownership views, container states, mounts, volume, and protected historical resources remain consistent |

The exact PowerShell blocks and expected-denial helper remain those in v1.3 Sections 7.9–7.14. Do not rewrite or simplify those commands during execution. If a new PowerShell session is required, restore the helper definition from v1.3 Section 7.3 and confirm its harmless transport smoke marker before running any multi-command access probe. Do not repeat the v1.3 preflight or resource-creation commands.

### 7.1 Updated final-integrity interpretation

For the final ownership view, apply the same mapping rule as Step 7.8A:

- Initializer: directory `0:0:1777`; both workload-owned canary files `65534:65534:600` when initializer overflow UID/GID are `65534`.
- A: directory `65534:65534:1777`; A file `1000:1000:600`; B file `65534:65534:600`.
- B: directory `65534:65534:1777`; B file `1000:1000:600`; A file `65534:65534:600`.

The initializer's `65534:65534` file-owner view is not evidence that it owns either file. It is the unmapped-ID presentation in the initializer's User Namespace. The A/B reciprocal views, recorded namespace maps, and subsequent access-control results are required to establish the tested behavior.

## 8. Stop Conditions and Safety Controls

All v1.3 Section 8 stop conditions remain in force. The following clarifications apply:

- Do not stop merely because the initializer sees both A and B files as `65534:65534`; that is the corrected expected result only when the initializer's overflow UID/GID are both `65534` and the recorded mappings are unchanged.
- Stop if the initializer overflow UID/GID differ from `65534`, or if the mapping ranges differ from the continuation baseline. Do not alter those kernel values or mappings.
- Stop if any file is absent, unexpectedly owned, has a mode other than `600`, or has an unexpected size at the reconciliation gate.
- Stop if any container is not running, the shared volume/mount is absent or not read/write, or any historical resource has changed.
- If an unauthorized cross-file operation succeeds, stop all remaining access probes immediately. Preserve all evidence. Do not proceed to further access probes or cleanup without a separate reviewed instruction.
- No broad cleanup, resource recreation, remounting, `chown`, `chmod`, permission change, sysctl change, mapping change, or configuration workaround is permitted.

Cleanup remains a separate stage. It may occur only after the required evidence has been captured, the result has been classified, and the user has explicitly approved the cleanup stage. Use only the scoped v1.3 cleanup procedure after verifying that all three v1.3 containers and the single v1.3 volume are present. Do not use the all-three cleanup block if the actual resource set is incomplete; obtain a separately reviewed partial-cleanup procedure. Never alter v1.0 or v1.2 resources.

## 9. Result Classification

The v1.3 result classification rules remain unchanged:

| Classification | Rule |
|---|---|
| **PASS** | Step 7.8A and all required positive/negative controls pass; final integrity passes; scoped cleanup is verified. |
| **PARTIAL PASS** | Core isolation is demonstrated for a subset of controls, no unauthorized cross-file operation succeeds, but required controls or evidence are missing/inconclusive. |
| **FAIL** | Any unauthorized cross-file read, append, delete, or rename succeeds, or a required security condition is demonstrably violated. |
| **BLOCKED** | Execution cannot begin or continue because a precondition, resource, image, runtime, or platform dependency is unavailable. |
| **INCONCLUSIVE** | Evidence is insufficient or contradictory to determine whether a required control passed or failed. |

The corrected Step 7.8 initializer view alone is not a PASS of the DAC test. It resolves only the metadata acceptance mismatch. The actual access probes and final integrity/cleanup requirements remain mandatory. Production Authorization remains **NOT GRANTED**, regardless of the RT-17 outcome.

## 10. Required Evidence Additions

In addition to the v1.3 evidence package, the v1.4 results record must include:

1. This v1.4 document's acceptance, upload verification, and separate continuation authorization evidence.
2. The full read-only Step 7.8A output and timestamp.
3. The UID and GID map read-backs for all three existing containers.
4. The initializer's `overflowuid` and `overflowgid` read-backs.
5. The arithmetic showing A's `1000` maps to `197609`, B's `1000` maps to `263145`, and both are outside the initializer's `131073–196608` parent-ID range.
6. A/B/initializer directory and canary metadata views after the read-only reconciliation.
7. Explicit record that canaries and all containers/volumes were preserved and not recreated between v1.3 Step 7.8 and v1.4 continuation.
8. All subsequent v1.3 Step 7.9–7.14 outputs, exit codes, timestamps, final integrity evidence, and scoped cleanup evidence.

The Step 7.8A output must be retained as evidence even if it fails. Do not reconstruct missing values or alter earlier output.

## 11. References

1. Linux `user_namespaces(7)` — UID/GID mapping, unmapped IDs, overflow UID/GID default, and the effect of mappings on permission checks:  
   https://man7.org/linux/man-pages/man7/user_namespaces.7.html
2. RT-17 v1.3 accepted and uploaded plan — unchanged procedures, safeguards, and evidence requirements:  
   https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.3_FINAL.md
3. RT-17 v1.3 Step 7.8 execution evidence — PowerShell output supplied on 2026-11-29, including successful A/B canary creation and the three namespace metadata views.

## 12. Document Control
| Field | Value |
|---|---|
| Document ID | `TOS-RT-17-SVDAI-TP-001` |
| Version | `1.4` |
| Status | FINAL — ACCEPTED BY USER; CONTINUATION AUTHORIZED; EXECUTION COMPLETED; RESULT PASS; SCOPED CLEANUP VERIFIED; RESULTS REPORT ACCEPTED; RT-17 CLOSED |
| Supersedes | v1.3 only for the Step 7.8 acceptance criterion, final ownership-view interpretation, and continuation point; all unaffected v1.3 controls remain applicable |
| Change Summary | Corrects the initializer's unmapped UID/GID acceptance criterion; documents UID/GID mapping arithmetic; adds read-only overflow UID/GID confirmation; defines continuation from the existing v1.3 resources without recreation |
| Technical Review | PASS — DOCUMENT/PROCEDURE REVIEW COMPLETED ON 2026-11-29; EXECUTION EVIDENCE AND OUTCOME DOCUMENTED IN THE RESULTS REPORT |
| GitHub Upload | UPLOADED — VERIFIED ON MAIN |
| GitHub Verification | PASS |
| Plan Acceptance | ACCEPTED — USER APPROVED ON 2026-11-29 |
| Continuation Authorization | AUTHORIZED — USER APPROVED ON 2026-11-29 |
| Test Execution | COMPLETED — STEP 7.8A AND STEPS 7.9–7.14 PASS; SCOPED CLEANUP VERIFIED |
| Test Result | PASS — SEE `TOS-RT-17-SVDAI-TR-001`, VERSION `1.0` |
| Results Report Acceptance | ACCEPTED — USER CONFIRMED ON 2026-11-29 |
| Production Authorization | NOT GRANTED |
| Next Stage | RT-17 CLOSED — Results report `TOS-RT-17-SVDAI-TR-001`, version `1.0`, accepted by the user on 2026-11-29. Production Authorization remains NOT GRANTED. |

**End of Document**
