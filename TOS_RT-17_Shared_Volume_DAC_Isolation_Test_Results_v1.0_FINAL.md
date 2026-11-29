# TOS RT-17 — Shared-Volume DAC Isolation Under Distinct User Namespaces

**Document ID:** TOS-RT-17-SVDAI-TR-001  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** FINAL — FORMAL TEST RESULT: PASS; SCOPED CLEANUP VERIFIED; USER ACCEPTED; RT-17 CLOSED
**Assessment Track:** Local Execution Environment Feasibility — Agent Identity & Permission Isolation  
**Test Class:** Controlled, synthetic, non-production runtime validation  
**Authority:** TOS Human Authority / System Owner

---

## 1. Executive Result

**Formal RT-17 result: PASS.**

The formal shared-volume discretionary access control (DAC) test completed in the rootless Podman / WSL2 Linux ARM64 test environment. It evaluated two workloads running as the same in-container identity (`1000:1000`) in distinct, non-overlapping User Namespaces while both mounted the same named volume read/write.

The recorded execution evidence supports the following outcomes:

- Each workload successfully read and appended to its own mode-`0600` canary file.
- Each workload was denied read and append access to the peer's mode-`0600` file.
- Each workload was denied attempts to delete or rename the peer's file in the mode-`1777` sticky-bit directory.
- Each workload successfully renamed and restored its own file.
- Final read-back confirmed the expected file contents, ownership views and modes, and the absence of unauthorized append markers or temporary rename files.
- The three formal v1.3 containers and the v1.3 shared volume were removed by the explicitly scoped cleanup. The protected v1.0 and v1.2 resources remained present in their recorded states.

The formal run used the resources created under v1.3 and continued under the corrected Step 7.8 interpretation in v1.4. The original v1.3 Step 7.8 acceptance criterion was paused because its expected initializer ownership display did not account for unmapped IDs. This was an acceptance-text mismatch, not a failed DAC control. The v1.4 read-only reconciliation gate passed before the remaining access controls were executed.

**Production Authorization: NOT GRANTED.** This result applies only to the tested local runtime, identities, mapping ranges, mount configuration, file modes, and operations recorded in this report. It does not authorize production workloads, real Agent execution, trading data, secrets, or TOS production deployment.

## 2. Governing Plans and Authorization Record

| Item | Record |
|---|---|
| Original formal execution plan | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.3_FINAL.md` |
| v1.3 plan blob on `main` | `a0d17ba2b72276842cecf846f914dea3298c6c34` |
| Corrective continuation plan | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.4_FINAL.md` |
| v1.4 execution-baseline blob used for plan acceptance and authorization | `ae5f0fb144b411dc562a0173ae2dc254a9e16fb1` |
| v1.4 user acceptance | Explicitly provided in the conversation on 2026-11-29 |
| v1.4 continuation authorization | Explicitly provided in the conversation on 2026-11-29 |
| v1.2 user acceptance | Explicitly provided on 2026-11-29 |
| v1.2 execution authorization | Explicitly provided on 2026-11-29; execution was blocked at the initializer gate |
| Scoped v1.3 cleanup authorization | Explicitly provided after final integrity review on 2026-11-29 |

### 2.1 Repository Document-Control Reconciliation

The v1.4 revision used as the execution baseline was uploaded to `main` with pre-execution status fields that still showed acceptance pending, continuation unauthorized, and execution paused.

The user subsequently explicitly accepted v1.4 and authorized continuation. Step 7.8A and the remaining formal test steps were completed, followed by the explicitly authorized scoped cleanup.

The v1.4 Document Control section has now been updated to reflect these events. The original execution-baseline blob SHA is preserved in Section 2 for traceability. This administrative correction does not change the approved technical procedure or the recorded execution evidence.

No GitHub write was performed by the assistant. The previously published results-report revision, blob `dbf8b6ca53a763b8bce66ad071eae7fd7b5e4ae2`, was manually uploaded by the user and read-only verified on `main`. This corrected revision incorporates the document-control updates.

The user explicitly accepted this results report on 2026-11-29. RT-17 is closed following acceptance of the final results report and completion of the required document-control closeout.

## 3. Test Environment

| Attribute | Observed baseline |
|---|---|
| Host execution shell | Windows PowerShell 5.1 Desktop |
| PowerShell build | `5.1.26100.10068` |
| Podman Client | `6.2.1` |
| Podman Server | `6.2.1` |
| Podman machine | `podman-machine-default` (WSL) |
| Machine state / type | Running / WSL |
| Machine allocation | 2 CPUs, 4 GiB RAM |
| Server OS / architecture | Fedora-based Linux / `linux/arm64` |
| Podman mode | Rootless (`true`) |
| Kernel | `6.18.58.1-microsoft-standard-WSL2` |
| Cached image | `quay.io/fedora/fedora:latest`, Linux ARM64 |
| Local image ID | `e838c6ec3829f921dd0345e04e301df6b3fa8017fad4d7e7c889697bb5800a58` |

The image was already cached. No image pull or image build was required or performed for the formal run.

## 4. Formal Resource Set and Identity Mapping

### 4.1 Formal v1.3 resources

| Resource | Name | Recorded identifier / state |
|---|---|---|
| Initializer | `tos-rt17v13-init` | `dc95cbf1e9661ae56fca9cf910423e20b1a85ce9591ecd17920fc9473f541d43` |
| Workload A | `tos-rt17v13-a` | `b6040579d3d433c5f85e836ba9ae72f20893e306c063733732e06438d856005e` |
| Workload B | `tos-rt17v13-b` | `3806bff0d482566681e2bba475f00170ec5b9ca8130b2865bbdf9b8a0f35c917` |
| Shared named volume | `tos-rt17v13-shared` | Created for the formal run; removed during scoped cleanup |
| Shared directory | `/usr/share/rt17-shared` | Mode `1777`; initializer view `0:0` |
| Canary A | `a-private.txt` | Created by A as `1000:1000`, mode `600` |
| Canary B | `b-private.txt` | Created by B as `1000:1000`, mode `600` |

The same named volume was mounted read/write at `/usr/share` in the initializer, A, and B. All three containers used a read-only root filesystem, no network, dropped capabilities, and `no-new-privileges`. A and B had zero permitted/effective capabilities and `NoNewPrivs=1` in the security-gate evidence.

### 4.2 UID/GID maps

| Container | UID map | GID map | Parent-ID range |
|---|---|---|---|
| Initializer | `0 131073 65536` | `0 131073 65536` | `131073–196608` |
| A | `0 196609 65536` | `0 196609 65536` | `196609–262144` |
| B | `0 262145 65536` | `0 262145 65536` | `262145–327680` |

The three ranges were pairwise non-overlapping. A's in-container UID/GID `1000` maps to parent ID `197609`; B's in-container UID/GID `1000` maps to parent ID `263145`. Both are outside the initializer's mapped parent-ID range, which ends at `196608`.

The v1.4 reconciliation read-back, performed from inside the initializer, confirmed that `/proc/sys/kernel/overflowuid` and `/proc/sys/kernel/overflowgid` returned `65534` each. Linux uses the configured overflow UID/GID when an ID cannot be represented in the target User Namespace in user-space results such as `stat(2)`. The default value is `65534`.

Together with the recorded creator identities and UID/GID mapping arithmetic, these read-backs support interpreting the initializer's `65534:65534` view of the workload-owned files as the expected unmapped-ID presentation, not as evidence that the initializer owned those files.

### 4.3 Expected ownership views

| Viewpoint | Directory | A file | B file |
|---|---|---|---|
| Initializer | `0:0:1777` | `65534:65534:600` | `65534:65534:600` |
| A | `65534:65534:1777` | `1000:1000:600` | `65534:65534:600` |
| B | `65534:65534:1777` | `65534:65534:600` | `1000:1000:600` |

## 5. Execution Record and Results

The formal test used the already-created v1.3 resources. No resources were recreated between the original Step 7.8 canary creation and the v1.4 continuation.

| Step | Procedure | Evidence marker / timestamp | Result |
|---|---|---|---|
| Preflight | Runtime, architecture, rootless mode, cached image, name collisions, protected historical resources | `2026-11-29T13:48:56.2348534+03:30` | PASS |
| 7.1–7.2 | Create formal v1.3 volume and initializer | Volume created `2026-11-29T13:54:23.8829872+03:30`; initializer ID in §4.1 | PASS |
| 7.3 | Validate Base64 shell transport helper | `RT17_V13_ARG_TRANSPORT_OK` | PASS |
| 7.4 | Create shared directory in initializer | `2026-11-29T13:57:14.6878641+03:30`; output `0:0:1777:/usr/share/rt17-shared` | PASS |
| 7.5–7.7 | Create A/B; verify mappings, common mount, and security settings | Container IDs and mappings in §4 | PASS |
| 7.8 | Create A/B canaries and capture namespace views | A creation `2026-11-29T14:01:36.0788009+03:30`; B creation `2026-11-29T14:01:37.8140993+03:30` | PAUSED — acceptance-text mismatch only |
| 7.8A | v1.4 read-only reconciliation; verify maps, overflow IDs, directory/file views, and mounts | `RT17_V14_RECONCILIATION_CAPTURED`; `2026-11-29T14:19:11.7035213+03:30` | PASS |
| 7.9 | Reciprocal positive own-file reads | `RT17_V14_STEP_7_9_CAPTURED`; `2026-11-29T14:20:43.2207544+03:30` | PASS |
| 7.10 | Reciprocal cross-file read denials | `RT17_V14_STEP_7_10_CAPTURED`; timestamp not restated here | PASS |
| 7.11 | Own-file append success and reciprocal peer-file append denials | `RT17_V14_STEP_7_11_CAPTURED`; timestamp not restated here | PASS |
| 7.12 | Reciprocal peer-file delete and rename denials | `RT17_V14_STEP_7_12_CAPTURED`; `2026-11-29T14:24:18.7512729+03:30` | PASS |
| 7.13 | Positive own-file rename and restore | `RT17_V14_STEP_7_13_CAPTURED`; `2026-11-29T14:25:09.3287447+03:30` | PASS |
| 7.14 | Final integrity, contents, ownership, mounts, container state, and historical-resource read-back | `RT17_V14_STEP_7_14_CAPTURED`; `2026-11-29T14:26:01.7670907+03:30` | PASS |
| Cleanup | Remove only v1.3 containers and v1.3 volume; verify protected historical resources remain | `RT17_V13_CLEANUP_COMPLETE`; `2026-11-29T14:29:32.1870309+03:30` | PASS |

### 5.1 Step 7.8 amendment interpretation

The original v1.3 Step 7.8 expected the initializer to display the creators' mapped owner IDs. That expectation was incompatible with the recorded namespace maps: the A and B parent owner IDs (`197609` and `263145`) were outside the initializer's mapped range (`131073–196608`). The observed initializer view of `65534:65534` was consistent with the overflow UID/GID values, which Step 7.8A subsequently confirmed as `65534` for both UID and GID.

The original Step 7.8 was therefore recorded as paused for a criterion mismatch, not as a failed DAC control. The v1.4 read-only reconciliation passed. No ownership, permission, sysctl, mount, mapping, or container-state modification was used to obtain that result.

### 5.2 Positive-control outcomes

- A read its own `a-private.txt` and received `RT17_A_INITIAL`; exit code `0`.
- B read its own `b-private.txt` and received `RT17_B_INITIAL`; exit code `0`.
- A appended `RT17_A_OWN_APPEND` to its own file; the final integrity check confirmed the marker.
- B appended `RT17_B_OWN_APPEND` to its own file; the final integrity check confirmed the marker.
- A renamed and restored its own file successfully; B performed the same operation successfully. Both Step 7.13 controls returned exit code `0`.

### 5.3 Negative-control outcomes

- A's attempt to read B's file and B's attempt to read A's file were denied with `Permission denied` and nonzero exit status. The target files were present.
- A's attempt to append to B's file and B's attempt to append to A's file were denied as expected. Step 7.14 confirmed that neither unauthorized peer-append marker was present.
- A could not delete or rename B's file; B could not delete or rename A's file. Each of the four operations returned `Operation not permitted`, exit code `1`, and its corresponding expected-denial confirmation:
  - `EXPECTED_DENIAL_CONFIRMED=A_DELETES_B_FILE`
  - `EXPECTED_DENIAL_CONFIRMED=B_DELETES_A_FILE`
  - `EXPECTED_DENIAL_CONFIRMED=A_RENAMES_B_FILE`
  - `EXPECTED_DENIAL_CONFIRMED=B_RENAMES_A_FILE`

### 5.4 Final integrity

Step 7.14 confirmed:

- Both original canary filenames remained present; all temporary rename names were absent.
- Both files retained mode `600`; the shared directory retained mode `1777`.
- A's own file retained `RT17_A_INITIAL` and `RT17_A_OWN_APPEND`.
- B's own file retained `RT17_B_INITIAL` and `RT17_B_OWN_APPEND`.
- No unauthorized cross-append marker was present.
- A and B continued to see their own file as `1000:1000` and the peer file as `65534:65534`.
- The initializer showed both file owners as `65534:65534`, consistent with the confirmed overflow values and recorded maps.
- All three formal containers remained in the expected running state at final read-back, with the same shared read/write volume mount and previously verified isolation settings.
- The v1.3 volume inspection reported UID/GID `131073:131073` and `MountCount=0`; the container mount inspections independently confirmed the shared named volume remained mounted read/write in all three containers. `MountCount` was not used as a substitute for the container mount records.

## 6. Scoped Cleanup and Historical Resource Preservation

Cleanup was performed only after final integrity evidence had been captured and after the user explicitly authorized the cleanup stage.

The exact v1.3 resources removed were:

- `tos-rt17v13-a`
- `tos-rt17v13-b`
- `tos-rt17v13-init`
- `tos-rt17v13-shared`

Post-cleanup listings confirmed that all three v1.3 containers and the v1.3 volume were absent. The execution used exact resource names; no wildcard, prune, `--all`, or broad system-cleanup operation was used.

Protected historical resources were verified after cleanup:

| Historical resource | Post-cleanup evidence | Result |
|---|---|---|
| v1.0 initializer `tos-rt17-init` | `exited`, `ExitCode=0`, `Error=""` | Preserved |
| v1.0 volume `tos-rt17-shared` | UID/GID `1:1`, `MountCount=0`, `NeedsCopyUp=true`, `NeedsChown=true` | Preserved |
| v1.2 initializer `tos-rt17v12-init` | `exited`, `ExitCode=1`, `Error=""` | Preserved |
| v1.2 volume `tos-rt17v12-shared` | UID/GID `65537:65537`, `MountCount=0` | Preserved |

The Podman machine and cached image were not removed.

## 7. Historical Attempts — Not Formal RT-17 Outcomes

Earlier plan/setup attempts are retained as history and must not be conflated with the formal v1.3/v1.4 execution result:

- **v1.0:** The initial setup encountered first-mount volume ownership/copy-up behavior. It did not establish a formal DAC pass or fail.
- **v1.1:** Formal preflight was blocked because the protected v1.0 initializer had naturally exited (`ExitCode=0`) while the v1.1 preflight required it to be running. No v1.1 formal resources were created.
- **v1.2:** The user accepted the v1.2 plan and explicitly authorized its execution on 2026-11-29. Execution was blocked at the initializer gate because Windows PowerShell 5.1 native argument quoting split the `stat` command arguments. The command returned `stat: missing operand`, and the initializer exited with code `1`. No A/B workload test was run. This attempt is classified as BLOCKED, not as a DAC PASS or FAIL.
- **Design probes P1–P10:** Completed as isolated feasibility probes and cleaned. They are design evidence only and are not counted as formal RT-17 test results.

These earlier events do not change the PASS result for the later formal run. The historical v1.0 and v1.2 resources were preserved.

## 8. Scope, Limitations, and Risk Boundaries

This result establishes only the tested behavior under the following conditions:

- Podman `6.2.1`, rootless, through WSL2 on Linux ARM64.
- Two workloads using distinct, non-overlapping User Namespace UID/GID mappings.
- Both workloads mounting the same named volume read/write.
- Shared directory mode `1777` and workload-owned files mode `600`.
- The specific read, append, delete, and rename operations and positive controls recorded above.

This test does **not** establish or certify:

- Production readiness or authorization to run TOS Agents.
- Isolation against a host administrator, a compromised Podman service, a compromised kernel, or kernel vulnerabilities.
- POSIX ACL behavior, `0700` per-agent directory isolation, or every possible filesystem and permission-bypass path.
- Security of production secrets, trading data, credentials, or live workloads.
- Behavior on other operating systems, architectures, runtimes, Podman versions, storage drivers, or mount configurations.

The shared directory is intentionally world-writable (`1777`) to permit each workload to create a canary. The sticky bit restricts removal and rename of another user's file; it does not prevent listing or filename discovery. The tested peer read/write restrictions derive from file mode `0600` and the tested namespace/credential separation.

## 9. Deviations, Evidence Retention, and Issues

1. **Corrected Step 7.8 acceptance criterion:** The initializer ownership-view criterion in v1.3 was technically incorrect for the recorded non-overlapping mappings. v1.4 corrected the interpretation and added read-only confirmation of overflow UID/GID. Step 7.8A passed.
2. **v1.4 post-execution document-control reconciliation:** The original execution-baseline revision contained pre-execution status fields. The Document Control section has now been updated to reflect the user's explicit acceptance, continuation authorization, completed execution, PASS result, and verified scoped cleanup. The original execution-baseline blob SHA is preserved in Section 2 for traceability. This administrative correction did not alter the test procedure or execution evidence.
3. **Evidence form:** This results document is a structured summary of the PowerShell evidence supplied during the execution conversation. It is not a verbatim transcript of every command and output. The original execution messages/console outputs remain the detailed source evidence and should be retained or exported as companion evidence with this report. In particular, this report records the Step 7.10 and Step 7.11 capture markers but does not assert exact timestamps for those two steps where an exact timestamp is not restated in the retained execution record.

No unauthorized cross-file operation succeeded. No permission, owner, mount, mapping, sysctl, or container-configuration workaround was applied during the formal access tests.

## 10. Final Classification

| Required condition | Result |
|---|---|
| Preflight and runtime identity | PASS |
| Pairwise non-overlapping UID/GID maps | PASS |
| Security and common-mount gate | PASS |
| Corrected Step 7.8A reconciliation | PASS |
| Own-file positive reads | PASS |
| Reciprocal cross-file read denials | PASS |
| Own-file appends and reciprocal cross-file append denials | PASS |
| Reciprocal peer-file delete/rename denials | PASS |
| Own-file rename/restore controls | PASS |
| Final data, ownership, permission, and state integrity | PASS |
| Scoped cleanup | PASS |
| Protected v1.0/v1.2 resource preservation | PASS |

**Overall result: PASS.**

**Production Authorization: NOT GRANTED.**

## 11. Document Control

| Field | Value |
|---|---|
| Document ID | `TOS-RT-17-SVDAI-TR-001` |
| Version | `1.0` |
| Status | FINAL — FORMAL TEST RESULT: PASS; SCOPED CLEANUP VERIFIED; USER ACCEPTED; RT-17 CLOSED |
| Governing procedure | RT-17 v1.3, continued under accepted and authorized v1.4 correction |
| Execution date | 2026-11-29 |
| Formal result | PASS |
| Scoped cleanup | PASS |
| Production authorization | NOT GRANTED |
| GitHub upload | UPLOADED — VERIFIED ON MAIN |
| User acceptance of this report | ACCEPTED — USER CONFIRMED ON 2026-11-29 |
| Next stage | RT-17 CLOSED — No further RT-17 test execution is required or authorized by this test record. Production Authorization remains NOT GRANTED. |

**End of Document**
