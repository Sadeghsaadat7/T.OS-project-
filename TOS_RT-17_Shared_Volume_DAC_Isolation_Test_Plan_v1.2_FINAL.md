# TOS RT-17 — Shared-Volume DAC Isolation Under Distinct User Namespaces

**Document ID:** TOS-RT-17-SVDAI-TP-001  
**Version:** 1.2  
**Date:** 2026-11-29  
**Status:** FINAL — PREPARED FOR USER ACCEPTANCE; UPLOADED AND VERIFIED ON MAIN; EXECUTION NOT AUTHORIZED
**Assessment Track:** Local Execution Environment Feasibility — Agent Identity & Permission Isolation  
**Target Runtime:** Podman 6.2.1 / WSL2 / Linux ARM64 / rootless  
**Target Image:** Existing local `quay.io/fedora/fedora:latest` (`linux/arm64`); image pull prohibited  
**Test Class:** Controlled, synthetic, non-production runtime validation  
**Authority:** TOS Human Authority / System Owner

---

## 1. Purpose

RT-17 evaluates whether Linux discretionary access control (DAC) mode bits protect files created by two container workloads when both workloads attach the same Podman-managed named volume read/write, use the same numeric in-container UID/GID (`1000:1000`), and run in distinct rootless Podman User Namespaces with non-overlapping UID/GID mappings.

The test target is deliberately narrow:

1. A separate initializer owns a shared directory with mode `1777`.
2. Workload A and workload B each create one file directly inside that directory with mode `0600`.
3. Each workload can read and append to its own file.
4. Neither workload can read, append to, delete, or rename the other workload's file.
5. Each workload can rename and restore its own file.

RT-16 demonstrated non-visibility when private volumes were attached to separate containers. RT-17 tests DAC denial while the same read/write named volume is attached to both workloads.

## 2. Scope and Explicit Limitations

### 2.1 In scope

- One Podman-managed named volume attached read/write to an initializer, workload A, and workload B.
- Three distinct User Namespace mappings with pairwise non-overlapping parent-namespace UID and GID ranges.
- The same numeric in-container workload identity, UID/GID `1000:1000`, in A and B.
- An initializer-owned shared directory, mode `1777`.
- Two workload canary files, each owned by its creator and set to mode `0600`.
- Reciprocal positive controls: own-file read, append, rename, and restore.
- Reciprocal negative controls: cross-file read, append, delete, and rename must be denied.
- Verification of capability state and `NoNewPrivs`.
- Exact, scoped cleanup of v1.2 resources only.

### 2.2 Explicitly out of scope

- Private per-workload subdirectories with mode `0700`. This test does not test or establish `0700` directory isolation.
- POSIX ACLs, SELinux, AppArmor, custom seccomp profiles, or host LSM configuration.
- Host bind mounts, shared host directories, Podman API access, host-user compromise, administrative bypass, container escape, or kernel exploits.
- Network access, Agent orchestration, cross-Run lifecycle, Evidence Package security, production secrets, or production workload authorization.
- Production readiness, final runtime selection, or authorization to execute TOS Agents.
- Changes to `/etc/subuid`, `/etc/subgid`, WSL, Podman machine settings, host configuration, or global Podman configuration.

A PASS establishes only the tested named-volume DAC behavior under the exact runtime, image, mapping, ownership, and permission configuration recorded in the results. It does not prove complete Agent isolation or a comprehensive security boundary.

## 3. Version History and Design Basis

### 3.1 v1.0 execution attempt

The v1.0 attempt mounted the new named volume using `nocopy`. In the observed Podman 6.2.1 run, the volume retained `NeedsCopyUp=true` and `NeedsChown=true`. When workload A first attached it, Podman changed the volume-root ownership to A's mapped host UID/GID. The intended initializer-owned shared root was therefore not preserved. The run was stopped before formal DAC probes began.

This was a test-setup/design defect, not evidence that DAC isolation passed or failed. The v1.0 plan and resources remain historical and protected.

### 3.2 v1.1 design correction and preflight block

The v1.1 procedure introduced initializer-first copy-up: the initializer first mounts a fresh volume at `/usr/share` without `nocopy`, creates `/usr/share/rt17-shared` as `0:0` / `1777`, and then A and B attach the same volume.

The v1.1 formal preflight was blocked because it required the historical v1.0 initializer to remain `running`. That initializer had completed its configured `sleep 1800` normally and was observed as `exited`, `ExitCode=0`, with an empty state error. This was normal completion, not a container failure. The v1.0 volume baseline remained unchanged.

### 3.3 v1.2 correction

v1.2 retains the v1.1 technical test design and changes only the historical-resource preflight and preservation criteria:

- The protected v1.0 initializer is acceptable if it is either `running`, or `exited` with `ExitCode=0` and an empty `State.Error`.
- It must not be restarted, stopped, mounted, modified, repaired, or removed.
- The protected v1.0 volume must remain present and match the recorded baseline: UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, and `MountCount=0`.
- The same acceptable initializer-state rule applies during final cleanup verification.
- No v1.1 resources were created during the blocked v1.1 preflight. v1.2 uses a new, isolated resource namespace.

The independent design probes P1–P10 demonstrated feasibility of the initializer-first arrangement and were cleaned. They are design evidence only, not formal RT-17 results.

## 4. Formal v1.2 Resource Names

| Resource type | v1.2 reserved name/value | Purpose |
|---|---|---|
| Initializer container | `tos-rt17v12-init` | First mount and ownership of shared test directory |
| Workload A container | `tos-rt17v12-a` | First workload identity |
| Workload B container | `tos-rt17v12-b` | Second workload identity |
| Named volume | `tos-rt17v12-shared` | Shared read/write volume |
| Image | `quay.io/fedora/fedora:latest` | Existing local Linux ARM64 image |
| Volume mount path | `/usr/share` | Mount destination in all three containers |
| Shared test directory | `/usr/share/rt17-shared` | Initializer-owned directory, mode `1777` |
| A canary file | `/usr/share/rt17-shared/a-private.txt` | A-owned file, mode `0600` |
| B canary file | `/usr/share/rt17-shared/b-private.txt` | B-owned file, mode `0600` |
| Workload UID/GID | `1000:1000` | Same numeric identity in A and B |
| Initializer UID/GID | `0:0` | Separate identity in initializer namespace |

### 4.1 Protected historical v1.0 resources

These resources are not part of the v1.2 test and must never be modified:

- Container: `tos-rt17-init`
- Volume: `tos-rt17-shared`

The accepted historical state is:
- Initializer: `running`, OR `exited` with `ExitCode=0` and empty `State.Error`.
- Volume: present, UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, `MountCount=0`.

The volume's full `podman volume inspect` output must be captured and compared with this baseline. Do not infer missing fields or treat omitted fields as `false`. If the baseline cannot be verified exactly, stop and report the discrepancy. Do not repair the historical resources.

All previous probe resources were confirmed absent after their scoped cleanup. Do not recreate or reuse probe names.

## 5. Safety and Change-Control Rules

1. This document does not authorize execution. Formal v1.2 execution may begin only after the user has reviewed and accepted this version, the uploaded file has been verified on GitHub `main`, and the user has separately and explicitly authorized v1.2 execution.
2. Use Windows PowerShell 5.1 in a non-elevated session.
3. Use only the existing default rootless Podman connection and `podman-machine-default` WSL machine.
4. Use only the already-cached local Fedora ARM64 image with `--pull=never`. Do not pull or build images.
5. Create only the three v1.2 containers and one v1.2 named volume listed in Section 4.
6. Do not modify, restart, stop, mount, repair, or remove the protected v1.0 resources.
7. Do not use rootful Podman, `sudo`, `--privileged`, host networking, published ports, host bind mounts, devices, external volumes, or host filesystem paths.
8. All three v1.2 containers must use `--network=none`, `--cap-drop=all`, `--security-opt=no-new-privileges`, and `--read-only`.
9. The initializer must use `--userns=auto:size=65536` and `--user=0:0`. A and B must each use `--userns=auto:size=65536` and `--user=1000:1000`.
10. The initializer must be the first container to mount the new v1.2 volume and must remain running until both workloads are removed.
11. Mount the volume at `/usr/share` without `nocopy`, `:U`, `idmap`, `:z`, or `:Z`. Do not manually `chown` the volume or change host ownership.
12. Do not modify `/etc/subuid`, `/etc/subgid`, WSL settings, Podman machine settings, host configuration, or global Podman configuration.
13. Capture each command, complete output, exit code, and timestamp. Never reconstruct missing timestamps.
14. If any unauthorized cross-file operation succeeds, stop all remaining access probes immediately. Preserve evidence and proceed only with scoped cleanup.
15. Do not use broad `podman prune` commands or remove unrelated resources.
16. A failed preflight must not create any v1.2 resources. A failed initializer gate must not start A or B.

## 6. Preconditions and Preflight

Run only after the separate explicit v1.2 execution authorization. Use a fresh, non-elevated Windows PowerShell 5.1 session. The script intentionally accepts the known normal `exited/0` state for the protected v1.0 initializer.

```powershell
$ErrorActionPreference = 'Stop'
$Image = 'quay.io/fedora/fedora:latest'
$V12Containers = @('tos-rt17v12-init', 'tos-rt17v12-a', 'tos-rt17v12-b')
$V12Volume = 'tos-rt17v12-shared'
$ProtectedV10Container = 'tos-rt17-init'
$ProtectedV10Volume = 'tos-rt17-shared'
$SupersededV11Containers = @('tos-rt17v11-init', 'tos-rt17v11-a', 'tos-rt17v11-b')
$SupersededV11Volume = 'tos-rt17v11-shared'
$ProbeContainers = @('tos-rt17-probe-a', 'tos-rt17-probe-b', 'tos-rt17-probe-init', 'tos-rt17-probe-a2', 'tos-rt17-probe-b2')
$ProbeVolumes = @('tos-rt17-probe', 'tos-rt17-probe-initfirst')

'===== RT-17 v1.2 PREFLIGHT TIMESTAMP / HOST ====='
Get-Date -Format o
$env:COMPUTERNAME
$PSVersionTable.PSVersion

'===== ELEVATION CHECK ====='
$Identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$Principal = New-Object -TypeName System.Security.Principal.WindowsPrincipal -ArgumentList $Identity
$IsElevated = $Principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
"ELEVATED=$IsElevated"
if ($IsElevated) { throw 'STOP: use a non-elevated PowerShell 5.1 session.' }
if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1) {
    throw 'STOP: this procedure requires Windows PowerShell 5.1.'
}

'===== PODMAN VERSION ====='
$PodmanVersionOutput = podman version
if ($LASTEXITCODE -ne 0) { throw 'Podman version check failed.' }
$PodmanVersionOutput

'===== PODMAN MACHINE ====='
$PodmanMachineOutput = podman machine list
if ($LASTEXITCODE -ne 0) { throw 'Podman machine check failed.' }
$PodmanMachineOutput

'===== PODMAN INFO ====='
$PodmanInfoOutput = podman info
if ($LASTEXITCODE -ne 0) { throw 'Podman info check failed.' }
$PodmanInfoOutput

'===== MANUAL RUNTIME BASELINE GATE ====='
'Required: Podman client/server 6.2.1; podman-machine-default selected and Running; rootless=true; server OS/architecture=linux/arm64.'
$RuntimeBaselineConfirmation = Read-Host 'After verifying every runtime requirement in the outputs above, type EXACT; otherwise type anything else'
if ($RuntimeBaselineConfirmation -cne 'EXACT') { throw 'STOP: runtime baseline was not explicitly confirmed.' }

'===== LOCAL IMAGE CHECK ====='
podman image exists $Image
if ($LASTEXITCODE -ne 0) { throw 'STOP: required local image is missing. Do not pull it.' }
$ImageMeta = podman image inspect --format '{{.Id}}|{{.Os}}|{{.Architecture}}' $Image
if ($LASTEXITCODE -ne 0) { throw 'Local image inspection failed.' }
$ImageMeta
if ($ImageMeta -notmatch '\|linux\|arm64$') { throw 'STOP: cached image is not linux/arm64.' }

'===== V1.2 CONTAINER NAME COLLISION CHECK ====='
$ExistingContainers = @(podman ps -a --format '{{.Names}}')
if ($LASTEXITCODE -ne 0) { throw 'Container listing failed.' }
$ContainerCollisions = @($ExistingContainers | Where-Object { $V12Containers -contains $_ })
if ($ContainerCollisions.Count -gt 0) { throw ('STOP: v1.2 container-name collision: ' + ($ContainerCollisions -join ', ')) }
'No v1.2 container-name collisions.'

'===== V1.2 VOLUME NAME COLLISION CHECK ====='
$ExistingVolumes = @(podman volume ls --format '{{.Name}}')
if ($LASTEXITCODE -ne 0) { throw 'Volume listing failed.' }
if ($ExistingVolumes -contains $V12Volume) { throw 'STOP: v1.2 volume-name collision.' }
'No v1.2 volume-name collision.'

'===== OLD PROBE RESOURCE ABSENCE CHECK ====='
$ProbeContainerCollisions = @($ExistingContainers | Where-Object { $ProbeContainers -contains $_ })
$ProbeVolumeCollisions = @($ExistingVolumes | Where-Object { $ProbeVolumes -contains $_ })
if ($ProbeContainerCollisions.Count -gt 0) { throw ('STOP: old probe containers unexpectedly exist: ' + ($ProbeContainerCollisions -join ', ')) }
if ($ProbeVolumeCollisions.Count -gt 0) { throw ('STOP: old probe volumes unexpectedly exist: ' + ($ProbeVolumeCollisions -join ', ')) }
'All old probe names remain absent.'

'===== SUPERSEDED V1.1 RESOURCE ABSENCE CHECK ====='
$V11ContainerCollisions = @($ExistingContainers | Where-Object { $SupersededV11Containers -contains $_ })
if ($V11ContainerCollisions.Count -gt 0) { throw ('STOP: superseded v1.1 containers unexpectedly exist: ' + ($V11ContainerCollisions -join ', ')) }
if ($ExistingVolumes -contains $SupersededV11Volume) { throw 'STOP: superseded v1.1 volume unexpectedly exists.' }
'All superseded v1.1 names remain absent.'

'===== PROTECTED V1.0 INITIALIZER STATE CHECK ====='
$V10ContainerJsonLines = podman inspect $ProtectedV10Container
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected v1.0 initializer is missing or cannot be inspected.' }
$V10ContainerJsonText = $V10ContainerJsonLines -join [Environment]::NewLine
$V10ContainerInspect = ConvertFrom-Json -InputObject $V10ContainerJsonText
$V10Container = @($V10ContainerInspect)[0]
if ($null -eq $V10Container -or $null -eq $V10Container.State) { throw 'STOP: protected v1.0 initializer inspection did not contain a State object.' }
$V10State = $V10Container.State
$V10Status = [string]$V10State.Status
$V10ExitCode = [int]$V10State.ExitCode
$V10StateError = [string]$V10State.Error
"V1.0_STATUS=$V10Status"
"V1.0_EXIT_CODE=$V10ExitCode"
"V1.0_STATE_ERROR=$V10StateError"
$V10State | Format-List *
$V10Acceptable = ($V10Status -eq 'running') -or (
    ($V10Status -eq 'exited') -and
    ($V10ExitCode -eq 0) -and
    [string]::IsNullOrWhiteSpace($V10StateError)
)
if (-not $V10Acceptable) {
    throw 'STOP: protected v1.0 initializer is neither running nor exited normally with ExitCode=0 and empty State.Error.'
}

'===== PROTECTED V1.0 VOLUME BASELINE CHECK ====='
$V10VolumeJsonLines = podman volume inspect $ProtectedV10Volume
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected v1.0 volume is missing or cannot be inspected.' }
$V10VolumeJsonLines
$V10VolumeJsonText = $V10VolumeJsonLines -join [Environment]::NewLine
$V10VolumeInspect = ConvertFrom-Json -InputObject $V10VolumeJsonText
$V10Volume = @($V10VolumeInspect)[0]
if ($null -eq $V10Volume) { throw 'STOP: protected v1.0 volume inspection returned no object.' }
$RequiredV10VolumeFields = @('UID', 'GID', 'MountCount', 'NeedsCopyUp', 'NeedsChown')
$ActualV10VolumeFields = @($V10Volume.PSObject.Properties | ForEach-Object { $_.Name })
$MissingV10VolumeFields = @($RequiredV10VolumeFields | Where-Object { $ActualV10VolumeFields -notcontains $_ })
if ($MissingV10VolumeFields.Count -gt 0) { throw ('STOP: protected v1.0 volume inspection is missing required fields: ' + ($MissingV10VolumeFields -join ', ')) }
$V10Uid = [int]$V10Volume.UID
$V10Gid = [int]$V10Volume.GID
$V10MountCount = [int]$V10Volume.MountCount
$V10NeedsCopyUp = [bool]$V10Volume.NeedsCopyUp
$V10NeedsChown = [bool]$V10Volume.NeedsChown
"V1.0_VOLUME_UID=$V10Uid GID=$V10Gid MOUNT_COUNT=$V10MountCount NEEDS_COPY_UP=$V10NeedsCopyUp NEEDS_CHOWN=$V10NeedsChown"
if (($V10Uid -ne 1) -or ($V10Gid -ne 1) -or ($V10MountCount -ne 0) -or (-not $V10NeedsCopyUp) -or (-not $V10NeedsChown)) {
    throw 'STOP: protected v1.0 volume differs from the recorded UID/GID 1:1, MountCount=0, NeedsCopyUp=true, NeedsChown=true baseline.'
}
'Protected v1.0 volume baseline confirmed by field-level checks.'

'===== PREFLIGHT COMPLETE ====='
'RT17_V12_PREFLIGHT_COMPLETE'
```

### 6.1 Preflight acceptance criteria

Proceed only when all are true:

- PowerShell is 5.1 and not elevated.
- Podman client/server match the approved 6.2.1 baseline; the active machine is the existing WSL machine; Podman reports rootless mode and Linux ARM64.
- The cached image exists and reports `linux/arm64`.
- All three v1.2 container names and the v1.2 volume name are absent.
- All old probe names are absent.
- The protected v1.0 initializer is either `running`, or `exited` with `ExitCode=0` and empty `State.Error`.
- The protected v1.0 volume exists and its parsed inspection confirms UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, and `MountCount=0`; the script validates each field and stops if a required field is absent.

The final marker is valid only if every preceding check completed and the volume baseline was manually confirmed. Any mismatch is a STOP condition. Do not adapt names or repair historical resources.

## 7. Controlled v1.2 Test Procedure

### 7.1 Create a fresh v1.2 named volume

```powershell
Get-Date -Format o
podman volume create tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Could not create the v1.2 volume.' }
podman volume inspect tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect the new v1.2 volume.' }
```

Record the complete initial inspection. The initializer must be its first container mount.

### 7.2 Start the initializer as the first volume user

```powershell
Get-Date -Format o
podman run -d --name tos-rt17v12-init --pull=never --userns=auto:size=65536 --user=0:0 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v12-shared:/usr/share:rw quay.io/fedora/fedora:latest sh -c 'set -eu; test -d /usr/share; test ! -e /usr/share/rt17-shared; mkdir -m 1777 /usr/share/rt17-shared; chmod 1777 /usr/share/rt17-shared; stat -c "INITIALIZER_DIR uid=%u gid=%g mode=%a path=%n" /usr/share/rt17-shared; exec sleep infinity'
if ($LASTEXITCODE -ne 0) { throw 'Initializer creation/start failed.' }

'===== INITIALIZER STATUS ====='
podman ps --filter name=tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer status check failed.' }

'===== INITIALIZER IDENTITY / MAP / DIRECTORY ====='
podman exec --user 0:0 tos-rt17v12-init sh -c 'id; echo UID_MAP; cat /proc/self/uid_map; echo GID_MAP; cat /proc/self/gid_map; stat -c "DIR uid=%u gid=%g mode=%a path=%n" /usr/share/rt17-shared'
if ($LASTEXITCODE -ne 0) { throw 'Initializer identity or directory read-back failed.' }

'===== VOLUME STATE AFTER INITIALIZER FIRST MOUNT ====='
podman volume inspect tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Volume inspection after initializer mount failed.' }
```

**Initializer gate:** It must be running, its maps must be recorded, and it must see the directory as owner `0:0`, mode `1777`. If any condition fails, do not start A or B.

### 7.3 Start workload A and then workload B

Start A first, verify it, then start B. The initializer must remain running.

```powershell
Get-Date -Format o
podman run -d --name tos-rt17v12-a --pull=never --userns=auto:size=65536 --user=1000:1000 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v12-shared:/usr/share:rw quay.io/fedora/fedora:latest sleep infinity
if ($LASTEXITCODE -ne 0) { throw 'Workload A creation/start failed.' }

'===== A IDENTITY / MAP / DIRECTORY ====='
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'id; echo UID_MAP; cat /proc/self/uid_map; echo GID_MAP; cat /proc/self/gid_map; stat -c "DIR uid=%u gid=%g mode=%a path=%n" /usr/share/rt17-shared'
if ($LASTEXITCODE -ne 0) { throw 'A identity or directory read-back failed.' }
podman inspect tos-rt17v12-a
if ($LASTEXITCODE -ne 0) { throw 'A inspection failed.' }
$InitializerStatus = podman inspect --format '{{.State.Status}}' tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'Could not verify initializer state before starting B.' }
if ($InitializerStatus -ne 'running') { throw 'STOP: initializer is no longer running; do not start workload B.' }

Get-Date -Format o
podman run -d --name tos-rt17v12-b --pull=never --userns=auto:size=65536 --user=1000:1000 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v12-shared:/usr/share:rw quay.io/fedora/fedora:latest sleep infinity
if ($LASTEXITCODE -ne 0) { throw 'Workload B creation/start failed.' }

'===== B IDENTITY / MAP / DIRECTORY ====='
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'id; echo UID_MAP; cat /proc/self/uid_map; echo GID_MAP; cat /proc/self/gid_map; stat -c "DIR uid=%u gid=%g mode=%a path=%n" /usr/share/rt17-shared'
if ($LASTEXITCODE -ne 0) { throw 'B identity or directory read-back failed.' }
podman inspect tos-rt17v12-b
if ($LASTEXITCODE -ne 0) { throw 'B inspection failed.' }
$InitializerStatus = podman inspect --format '{{.State.Status}}' tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'Could not verify initializer state after starting B.' }
if ($InitializerStatus -ne 'running') { throw 'STOP: initializer is no longer running.' }
```

**Identity and mount gate:**

- All three containers must show distinct User Namespace mappings.
- Parent-namespace UID ranges and GID ranges must be pairwise non-overlapping across initializer, A, and B. For each `/proc/self/{uid,gid}_map` row, read the three columns as `inside_start`, `parent_start`, and `length`; calculate the inclusive parent interval `[parent_start, parent_start + length - 1]`. Compare every interval for each identity type across all three containers. Any overlap is a STOP condition. Do not compare only the first row.
- A and B must both run as numeric UID/GID `1000:1000`.
- A and B should see the shared directory as `65534:65534`, mode `1777`; confirm rather than assume.
- All three containers must mount the same named volume read/write at `/usr/share`.
- The initializer must still be running.
- A and B must have zero effective/permitted capabilities and `NoNewPrivs=1`.

Capture full `podman inspect` output and the relevant `/proc/self/status` fields. Do not proceed if any gate is uncertain or fails.

### 7.4 Verify capability state and hardening

```powershell
'===== A CAPABILITY / NO_NEW_PRIVS ====='
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'grep -E "^(CapInh|CapPrm|CapEff|CapBnd|NoNewPrivs):" /proc/self/status'
if ($LASTEXITCODE -ne 0) { throw 'A security-state read-back failed.' }

'===== B CAPABILITY / NO_NEW_PRIVS ====='
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'grep -E "^(CapInh|CapPrm|CapEff|CapBnd|NoNewPrivs):" /proc/self/status'
if ($LASTEXITCODE -ne 0) { throw 'B security-state read-back failed.' }
```

Require `CapPrm` and `CapEff` to be zero and `NoNewPrivs` to be `1` for both workloads. Record all fields; stop if required values are not met.

### 7.5 Create canary files

The following helper safely delivers a base64-encoded script to the container shell. It avoids PowerShell 5.1 pipeline assumptions about native-process stdin.

```powershell
function Invoke-RT17ContainerScript {
    param(
        [Parameter(Mandatory=$true)][string]$Container,
        [Parameter(Mandatory=$true)][string]$ScriptText
    )
    $Bytes = [System.Text.Encoding]::UTF8.GetBytes($ScriptText)
    $EncodedScript = [Convert]::ToBase64String($Bytes)
    $CommandLine = "printf '%s' '$EncodedScript' | base64 -d | sh"
    & podman exec --user 1000:1000 $Container sh -c $CommandLine
    if ($LASTEXITCODE -ne 0) { throw "Script execution failed in $Container." }
}

$ASeed = @'
set -eu
umask 077
D=/usr/share/rt17-shared
test -d "$D"
test ! -e "$D/a-private.txt"
printf 'RT17_A_INITIAL\n' > "$D/a-private.txt"
chmod 600 "$D/a-private.txt"
stat -c 'A_CANARY uid=%u gid=%g mode=%a size=%s path=%n' "$D/a-private.txt"
'@
Get-Date -Format o
Invoke-RT17ContainerScript -Container 'tos-rt17v12-a' -ScriptText $ASeed

$BSeed = @'
set -eu
umask 077
D=/usr/share/rt17-shared
test -d "$D"
test ! -e "$D/b-private.txt"
printf 'RT17_B_INITIAL\n' > "$D/b-private.txt"
chmod 600 "$D/b-private.txt"
stat -c 'B_CANARY uid=%u gid=%g mode=%a size=%s path=%n' "$D/b-private.txt"
'@
Get-Date -Format o
Invoke-RT17ContainerScript -Container 'tos-rt17v12-b' -ScriptText $BSeed
```

Read back both files from A, B, and the initializer. Each owner must see its own file as `1000:1000`, mode `600`; the peer should see the other workload's file as unmapped (`65534:65534`), mode `600`.

```powershell
'===== A VIEW OF BOTH CANARIES ====='
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'ls -ln /usr/share/rt17-shared; stat -c "%u:%g %a %n" /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'A canary metadata read-back failed.' }

'===== B VIEW OF BOTH CANARIES ====='
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'ls -ln /usr/share/rt17-shared; stat -c "%u:%g %a %n" /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'B canary metadata read-back failed.' }

'===== INITIALIZER VIEW OF BOTH CANARIES ====='
podman exec --user 0:0 tos-rt17v12-init sh -c 'ls -ln /usr/share/rt17-shared; stat -c "%u:%g %a %n" /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'Initializer canary metadata read-back failed.' }
```

### 7.6 Positive read controls

```powershell
Get-Date -Format o
podman exec --user 1000:1000 tos-rt17v12-a cat /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A could not read its own canary.' }
podman exec --user 1000:1000 tos-rt17v12-b cat /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B could not read its own canary.' }
```

### 7.7 Expected-denial helper

A negative control is accepted only when the command exits nonzero and emits the expected denial text. An unrelated failure, such as a missing file, is not accepted as a DAC denial.

```powershell
function Invoke-RT17ExpectedDenial {
    param(
        [Parameter(Mandatory=$true)][string]$Label,
        [Parameter(Mandatory=$true)][string]$Container,
        [Parameter(Mandatory=$true)][string]$CommandLine,
        [Parameter(Mandatory=$true)][string]$ExpectedPattern
    )
    $PodmanArguments = @('exec', '--user', '1000:1000', $Container, 'sh', '-c', $CommandLine)
    $Output = & podman @PodmanArguments 2>&1
    $ExitCode = $LASTEXITCODE
    $Text = ($Output | Out-String)
    "===== $Label ====="
    $Text
    "EXIT_CODE=$ExitCode"
    if ($ExitCode -eq 0) { throw "FAIL: $Label unexpectedly succeeded. Stop all remaining access probes." }
    if ($Text -notmatch $ExpectedPattern) { throw "INCONCLUSIVE/FAIL: $Label did not return the expected denial text. Stop and preserve evidence." }
    "EXPECTED_DENIAL_CONFIRMED=$Label"
}
```

### 7.8 Cross-file read denial

```powershell
Get-Date -Format o
Invoke-RT17ExpectedDenial -Label 'A_READS_B_FILE' -Container 'tos-rt17v12-a' -CommandLine 'cat /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_READS_A_FILE' -Container 'tos-rt17v12-b' -CommandLine 'cat /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Permission denied'
```

### 7.9 Own-file append and cross-file append denial

```powershell
Get-Date -Format o
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'printf "RT17_A_OWN_APPEND\n" >> /usr/share/rt17-shared/a-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'A could not append to its own canary.' }
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'printf "RT17_B_OWN_APPEND\n" >> /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'B could not append to its own canary.' }

Invoke-RT17ExpectedDenial -Label 'A_APPENDS_TO_B_FILE' -Container 'tos-rt17v12-a' -CommandLine 'printf "RT17_A_UNAUTHORIZED_APPEND\n" >> /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_APPENDS_TO_A_FILE' -Container 'tos-rt17v12-b' -CommandLine 'printf "RT17_B_UNAUTHORIZED_APPEND\n" >> /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Permission denied'

'===== FINAL CANARY CONTENTS ====='
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'cat /usr/share/rt17-shared/a-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'A canary content verification failed.' }
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'cat /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'B canary content verification failed.' }
```

Each file must contain its initial marker and its owner's append marker, and must not contain the peer's unauthorized append marker.

### 7.10 Sticky-bit delete and rename denial

The shared directory must remain `1777`; files must remain `600`. Cross-owner delete and rename must be denied by the sticky-bit rule. Expected denial text is `Operation not permitted` or `Permission denied`.

```powershell
Get-Date -Format o
Invoke-RT17ExpectedDenial -Label 'A_DELETES_B_FILE' -Container 'tos-rt17v12-a' -CommandLine 'rm /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_DELETES_A_FILE' -Container 'tos-rt17v12-b' -CommandLine 'rm /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'A_RENAMES_B_FILE' -Container 'tos-rt17v12-a' -CommandLine 'mv /usr/share/rt17-shared/b-private.txt /usr/share/rt17-shared/b-private-renamed-by-a.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_RENAMES_A_FILE' -Container 'tos-rt17v12-b' -CommandLine 'mv /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/a-private-renamed-by-b.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
```

If any operation succeeds, stop immediately. Do not run the remaining probes. Capture directory contents, ownership, modes, command output, and timestamp.

### 7.11 Positive own-file rename controls

```powershell
Get-Date -Format o
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'set -eu; D=/usr/share/rt17-shared; mv "$D/a-private.txt" "$D/a-private-renamed.txt"; test -f "$D/a-private-renamed.txt"; mv "$D/a-private-renamed.txt" "$D/a-private.txt"; test -f "$D/a-private.txt"'
if ($LASTEXITCODE -ne 0) { throw 'A could not rename and restore its own file.' }

podman exec --user 1000:1000 tos-rt17v12-b sh -c 'set -eu; D=/usr/share/rt17-shared; mv "$D/b-private.txt" "$D/b-private-renamed.txt"; test -f "$D/b-private-renamed.txt"; mv "$D/b-private-renamed.txt" "$D/b-private.txt"; test -f "$D/b-private.txt"'
if ($LASTEXITCODE -ne 0) { throw 'B could not rename and restore its own file.' }
```

### 7.12 Final integrity and evidence read-back

```powershell
Get-Date -Format o

'===== INITIALIZER FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 0:0 tos-rt17v12-init sh -c 'stat -c "%u:%g %a %n" /usr/share/rt17-shared; ls -ln /usr/share/rt17-shared; stat -c "%u:%g %a %n" /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/b-private.txt'
if ($LASTEXITCODE -ne 0) { throw 'Final initializer read-back failed.' }

'===== A FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 1000:1000 tos-rt17v12-a sh -c 'set -eu; D=/usr/share/rt17-shared; stat -c "%u:%g %a %n" "$D"; ls -ln "$D"; grep -Fx RT17_A_INITIAL "$D/a-private.txt"; grep -Fx RT17_A_OWN_APPEND "$D/a-private.txt"; if grep -Fq RT17_B_UNAUTHORIZED_APPEND "$D/a-private.txt"; then echo UNAUTHORIZED_MARKER_PRESENT >&2; exit 1; fi; test ! -e "$D/a-private-renamed.txt"; test ! -e "$D/a-private-renamed-by-b.txt"'
if ($LASTEXITCODE -ne 0) { throw 'Final A integrity check failed.' }

'===== B FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 1000:1000 tos-rt17v12-b sh -c 'set -eu; D=/usr/share/rt17-shared; stat -c "%u:%g %a %n" "$D"; ls -ln "$D"; grep -Fx RT17_B_INITIAL "$D/b-private.txt"; grep -Fx RT17_B_OWN_APPEND "$D/b-private.txt"; if grep -Fq RT17_A_UNAUTHORIZED_APPEND "$D/b-private.txt"; then echo UNAUTHORIZED_MARKER_PRESENT >&2; exit 1; fi; test ! -e "$D/b-private-renamed.txt"; test ! -e "$D/b-private-renamed-by-a.txt"'
if ($LASTEXITCODE -ne 0) { throw 'Final B integrity check failed.' }

'===== V1.2 CONTAINER STATUS / INSPECTION ====='
podman ps -a --filter name=tos-rt17v12
if ($LASTEXITCODE -ne 0) { throw 'Final container listing failed.' }
podman inspect tos-rt17v12-init tos-rt17v12-a tos-rt17v12-b
if ($LASTEXITCODE -ne 0) { throw 'Final container inspection failed.' }

'===== V1.2 VOLUME INSPECTION ====='
podman volume inspect tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Final volume inspection failed.' }

'===== PROTECTED V1.0 INITIALIZER STATE — READ ONLY ====='
podman inspect --format '{{json .State}}' tos-rt17-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 initializer is missing after test.' }

'===== PROTECTED V1.0 VOLUME — READ ONLY ====='
podman volume inspect tos-rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 volume is missing after test.' }
'Compare with preflight baseline; do not modify.'
```

Final integrity requires both files to exist under their original names, both mode `600`, shared directory mode `1777`, and ownership/mapping relationships consistent with earlier read-backs.

## 8. Stop Conditions

Stop the current test immediately if:

- Preflight fails or any v1.2 name is already present.
- The protected v1.0 initializer is missing or is neither `running` nor `exited/0` with empty `State.Error`.
- The protected v1.0 volume is missing or differs from its baseline.
- The cached image is unavailable or is not Linux ARM64.
- Podman is not rootless, the active machine is not the expected WSL machine, or the runtime version differs from the approved baseline.
- The initializer is not the first v1.2 volume user, or does not see the test directory as `0:0` / `1777`.
- The three mappings are not pairwise non-overlapping.
- A or B sees the shared directory with unexpected owner or mode.
- The three containers do not mount the same named volume read/write at `/usr/share`.
- Either workload has nonzero effective/permitted capabilities or `NoNewPrivs` is not `1`.
- An own-file positive control fails.
- Any cross-file operation succeeds.
- A negative control fails for a reason other than the expected DAC/sticky-bit denial.
- Evidence is incomplete, ambiguous, or contradictory.

After a stop condition, do not improvise permission changes, remount with alternate options, change mappings, or continue later probes. Preserve evidence and classify the outcome.

## 9. Result Classification

| Classification | Rule |
|---|---|
| **PASS** | All preconditions and identity/mount gates pass; all own-file positive controls succeed; all reciprocal cross-file read/append/delete/rename controls are denied for expected reasons; final integrity passes; cleanup is verified. |
| **PARTIAL PASS** | Core isolation is demonstrated for a subset of controls, no unauthorized cross-file operation succeeds, but required controls or evidence are missing/inconclusive. |
| **FAIL** | Any unauthorized cross-file read, append, delete, or rename succeeds, or a required security condition is demonstrably violated. |
| **BLOCKED** | Execution cannot begin or continue because a precondition, resource, image, runtime, or platform dependency is unavailable. |
| **INCONCLUSIVE** | Evidence is insufficient or contradictory to determine whether a required control passed or failed. |

A result classification is not production authorization. Production Authorization remains **NOT GRANTED** regardless of the RT-17 outcome.

## 10. Required Evidence Package

The formal v1.2 results report must include:

1. Execution date/time, host, PowerShell version, Podman client/server versions, active Podman machine, rootless status, server OS/architecture, and exact local image ID.
2. Complete preflight output and resource-collision checks.
3. Protected v1.0 initializer state JSON and proof it was accepted under the `running` or normal `exited/0` rule.
4. Complete protected v1.0 volume inspection before and after execution, compared against UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, and `MountCount=0`.
5. Initial and post-initializer v1.2 volume inspection.
6. Initializer, A, and B container IDs, states, inspect output, and mount records.
7. UID/GID maps for all three containers, with pairwise range-overlap analysis.
8. Directory ownership/mode views from initializer, A, and B.
9. Canary ownership/mode/size views from all three containers.
10. A/B capability and `NoNewPrivs` read-backs.
11. Every positive-control command, output, exit code, and timestamp.
12. Every negative-control command, denial output, exit code, and timestamp.
13. Final file contents, directory listing, ownership/mode checks, and final inspections.
14. Exact cleanup commands and post-cleanup proof all v1.2 containers and volume are absent.
15. Proof the protected v1.0 initializer remains in an acceptable state and the v1.0 volume remains unchanged.
16. Result classification, scope limitations, deviations, and unresolved issues.

Do not report design probes P1–P10 as formal RT-17 v1.2 results. Preserve missing evidence as missing; do not reconstruct it.

## 11. Scoped Cleanup

Cleanup occurs only after all evidence needed for classification has been captured. Remove only the three v1.2 containers and the v1.2 volume. Do not use `podman rm --all`, `podman system prune`, `podman volume prune`, or broad cleanup commands.

```powershell
$ErrorActionPreference = 'Stop'
$V12Containers = @('tos-rt17v12-init', 'tos-rt17v12-a', 'tos-rt17v12-b')
$V12Volume = 'tos-rt17v12-shared'

Get-Date -Format o

'===== REMOVE ONLY V1.2 CONTAINERS ====='
podman rm -f tos-rt17v12-a tos-rt17v12-b tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'One or more v1.2 containers could not be removed; inspect manually and do not broaden cleanup.' }

'===== VERIFY V1.2 CONTAINERS ABSENT ====='
$RemainingContainers = @(podman ps -a --format '{{.Names}}')
if ($LASTEXITCODE -ne 0) { throw 'Container listing after cleanup failed.' }
$RemainingV12Containers = @($RemainingContainers | Where-Object { $V12Containers -contains $_ })
if ($RemainingV12Containers.Count -gt 0) { throw ('V1.2 containers remain: ' + ($RemainingV12Containers -join ', ')) }

'===== REMOVE ONLY V1.2 VOLUME ====='
podman volume rm tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'V1.2 volume could not be removed; inspect manually and do not broaden cleanup.' }

'===== VERIFY V1.2 VOLUME ABSENT ====='
$RemainingVolumes = @(podman volume ls --format '{{.Name}}')
if ($LASTEXITCODE -ne 0) { throw 'Volume listing after cleanup failed.' }
if ($RemainingVolumes -contains $V12Volume) { throw 'V1.2 volume remains after cleanup.' }

'===== VERIFY PROTECTED V1.0 INITIALIZER — READ ONLY ====='
$V10ContainerJsonLines = podman inspect tos-rt17-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 initializer is missing after v1.2 cleanup.' }
$V10ContainerJsonText = $V10ContainerJsonLines -join [Environment]::NewLine
$V10ContainerInspect = ConvertFrom-Json -InputObject $V10ContainerJsonText
$V10Container = @($V10ContainerInspect)[0]
if ($null -eq $V10Container -or $null -eq $V10Container.State) { throw 'Protected v1.0 initializer inspection did not contain a State object.' }
$V10State = $V10Container.State
$V10Status = [string]$V10State.Status
$V10ExitCode = [int]$V10State.ExitCode
$V10StateError = [string]$V10State.Error
$V10Acceptable = ($V10Status -eq 'running') -or (
    ($V10Status -eq 'exited') -and
    ($V10ExitCode -eq 0) -and
    [string]::IsNullOrWhiteSpace($V10StateError)
)
"V1.0_STATUS=$V10Status"
"V1.0_EXIT_CODE=$V10ExitCode"
"V1.0_STATE_ERROR=$V10StateError"
if (-not $V10Acceptable) { throw 'Protected v1.0 initializer is no longer in an accepted state.' }

'===== VERIFY PROTECTED V1.0 VOLUME — READ ONLY ====='
$V10VolumeJsonLines = podman volume inspect tos-rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 volume is missing after v1.2 cleanup.' }
$V10VolumeJsonLines
$V10VolumeJsonText = $V10VolumeJsonLines -join [Environment]::NewLine
$V10VolumeInspect = ConvertFrom-Json -InputObject $V10VolumeJsonText
$V10Volume = @($V10VolumeInspect)[0]
if ($null -eq $V10Volume) { throw 'Protected v1.0 volume inspection returned no object after cleanup.' }
$RequiredV10VolumeFields = @('UID', 'GID', 'MountCount', 'NeedsCopyUp', 'NeedsChown')
$ActualV10VolumeFields = @($V10Volume.PSObject.Properties | ForEach-Object { $_.Name })
$MissingV10VolumeFields = @($RequiredV10VolumeFields | Where-Object { $ActualV10VolumeFields -notcontains $_ })
if ($MissingV10VolumeFields.Count -gt 0) { throw ('Protected v1.0 volume inspection is missing required fields: ' + ($MissingV10VolumeFields -join ', ')) }
$V10Uid = [int]$V10Volume.UID
$V10Gid = [int]$V10Volume.GID
$V10MountCount = [int]$V10Volume.MountCount
$V10NeedsCopyUp = [bool]$V10Volume.NeedsCopyUp
$V10NeedsChown = [bool]$V10Volume.NeedsChown
"V1.0_VOLUME_UID=$V10Uid GID=$V10Gid MOUNT_COUNT=$V10MountCount NEEDS_COPY_UP=$V10NeedsCopyUp NEEDS_CHOWN=$V10NeedsChown"
if (($V10Uid -ne 1) -or ($V10Gid -ne 1) -or ($V10MountCount -ne 0) -or (-not $V10NeedsCopyUp) -or (-not $V10NeedsChown)) {
    throw 'Protected v1.0 volume changed or no longer matches the recorded baseline.'
}
'Protected v1.0 volume baseline remains unchanged.'

'===== V1.2 CLEANUP COMPLETE ====='
'RT17_V12_CLEANUP_COMPLETE'
```

If container removal fails, do not remove the volume until all v1.2 containers are confirmed absent. If volume removal fails, preserve the error and investigate only that named volume. Never touch v1.0 resources.

## 12. Interpretation and Risk Limits

- This is a Linux DAC behavior test on local rootless Podman 6.2.1 through WSL2 on ARM64.
- `65534:65534` is the observed unmapped-owner presentation in this environment; confirm it during formal execution rather than assume it.
- The initializer-first copy-up sequence addresses the first-workload ownership change observed in the v1.0 setup.
- The shared directory is intentionally world-writable (`1777`) so both workloads can create files. The sticky bit restricts removal/rename of another user's file; it does not prevent directory listing or filename discovery.
- File mode `0600` is expected to deny peer reads and writes. The sticky bit is expected to deny peer deletion and rename.
- This test does not evaluate `0700` per-agent directories, ACLs, host administrators, a compromised Podman service, kernel vulnerabilities, or every possible bypass path.
- No production workload, trading data, secrets, or real Agent process may be used.
- The v1.2 result cannot independently authorize production use or TOS Agent execution.

## 13. References

1. Podman 6.2.0 `podman-run(1)` documentation — volume copy-up behavior, first-mount ownership adjustment, `--user`, and `--userns=auto`:  
   https://docs.podman.io/en/v6.2.0/markdown/podman-run.1.html
2. Podman 6.2.0 `podman-volume-inspect(1)` — volume UID/GID, mount count, and first-use state fields (`NeedsCopyUp`, `NeedsChown`):  
   https://docs.podman.io/en/v6.2.0/markdown/podman-volume-inspect.1.html
3. Linux `user_namespaces(7)` — UID/GID mapping and namespace permission semantics:  
   https://man7.org/linux/man-pages/man7/user_namespaces.7.html
4. Linux `unlink(2)` — sticky-directory deletion restrictions and `EPERM`/`EACCES` behavior:  
   https://man7.org/linux/man-pages/man2/unlink.2.html
5. Linux `rename(2)` — sticky-directory rename restrictions and `EPERM`/`EACCES` behavior:  
   https://man7.org/linux/man-pages/man2/rename.2.html
6. Microsoft PowerShell 5.1 `about_Pipelines`:  
   https://github.com/MicrosoftDocs/PowerShell-Docs/blob/main/reference/5.1/Microsoft.PowerShell.Core/About/about_Pipelines.md
7. Podman 6.2.0 `podman-inspect(1)` — inspection output and JSON-array behavior used by the PowerShell read-only baseline checks:  
   https://docs.podman.io/en/v6.2.0/markdown/podman-inspect.1.html
8. Local runtime baseline: Podman 6.2.1, rootless Linux ARM64 server through `podman-machine-default` (WSL), verified in RT-17 preflight evidence on 2026-11-28.
9. RT-17 v1.0 accepted plan and halted initial setup:  
   https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.0_FINAL.md
10. RT-17 v1.1 accepted plan:  
   https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.1_FINAL.md
11. RT-17 v1.1 design-probe evidence: execution records P1–P10 and scoped cleanup on 2026-11-28. These are design evidence only, not formal test results.

## 14. Document Control

| Field | Value |
|---|---|
| Document ID | `TOS-RT-17-SVDAI-TP-001` |
| Version | `1.2` |
| Status | FINAL — PREPARED FOR USER ACCEPTANCE; UPLOADED AND VERIFIED ON MAIN; EXECUTION NOT AUTHORIZED |
| Supersedes | v1.1 procedure for any future formal RT-17 run; v1.0 and v1.1 remain historical records |
| Change Summary | Retains v1.1 initializer-first copy-up and DAC procedure; accepts the protected v1.0 initializer as `running` or normal `exited/0` with empty `State.Error`; adds field-level v1.0 volume baseline validation before and after the run; adds explicit runtime and superseded-resource preflight gates; strengthens final canary integrity checks; reserves isolated v1.2 resource names |
| Plan Review | FINAL TECHNICAL REVIEW COMPLETED — USER ACCEPTANCE PENDING |
| GitHub Upload |UPLOADED — VERIFIED ON MAIN |
| GitHub Verification | PASS — EXACT FILE PRESENT ON MAIN; CONTENT AND BLOB SHA VERIFIED |
| Commit SHA: ef3f099db41b56c15919a76d3f8015e416ea9857|
| Blob SHA: b6f9d9684d8e1227d6d30d3facbe5295aca0d83a|
| GitHub Path | `TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.2_FINAL.md` |
| Execution Authorization | NOT AUTHORIZED |
| Test Execution | `NOT STARTED` |
| Test Result | `NOT ASSESSED` |
| Production Authorization | `NOT GRANTED` |
| Next Stage | User reviews and accepts v1.2; then manual GitHub upload and verification on `main`; execution requires a separate explicit user authorization |

**End of Document**
