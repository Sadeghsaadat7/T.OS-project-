# TOS RT-17 — Shared-Volume DAC Isolation Under Distinct User Namespaces

**Document ID:** TOS-RT-17-SVDAI-TP-001  
**Version:** 1.3  
**Date:** 2026-11-29  
**Status:**FINAL — UPLOADED AND VERIFIED ON MAIN; USER ACCEPTANCE PENDING; EXECUTION NOT AUTHORIZED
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
- Exact, scoped cleanup of v1.3 resources only.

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

### 3.3 v1.2 execution attempt — initializer command transport failure

The v1.2 fresh preflight and volume-creation stages passed. The v1.2 initializer container was created and became `Exited (1)`.

Read-only diagnostics established:

- Initializer container: `tos-rt17v12-init`.
- State: `exited`; `ExitCode=1`; `State.Error` empty.
- Container logs: `stat: missing operand`.
- The stored `.Config.Cmd` showed that the intended `stat -c` format and path had been split into separate command arguments. The expected shell command had not arrived as a single argument to `sh -c`.
- The v1.2 volume had UID/GID `65537:65537`, `MountCount=0`; `NeedsCopyUp` and `NeedsChown` properties were absent in the captured inspection. Their absence must not be interpreted as explicit `false`.
- Workload A and workload B were not created. No formal DAC access probes ran.

The failure is classified as an initializer command-transport / quoting defect in the Windows PowerShell 5.1 to native Podman invocation path. It is not a DAC PASS or FAIL and does not establish that the directory ownership/mode gate passed.

The failed v1.2 initializer and volume are retained as historical evidence. They must not be restarted, mounted, altered, renamed, or removed during v1.3.

### 3.4 v1.3 correction

v1.3 preserves the v1.2 test objective and initializer-first volume design, while changing command delivery and resource isolation:

- Uses new resources with the `tos-rt17v13-` prefix; it does not reuse v1.2 names or volume.
- Starts each container with a simple direct command (`sleep infinity`) rather than embedding a multi-command shell script in `podman run`.
- Sends every multi-command Linux shell script through a PowerShell helper that UTF-8 encodes the script to Base64 and passes only the Base64 payload in a simple `sh -c` wrapper. This removes nested shell quotes from the native Podman argument string.
- Performs a harmless argument-transport smoke check inside the initializer before any directory-creation script is sent.
- Verifies container configuration, runtime status, directory owner, directory mode, UID/GID maps, mount records, capability state, and final integrity before continuing to the next gate.
- Keeps the protected v1.0 resources and failed v1.2 resources read-only and unchanged.

The PowerShell helper is part of the v1.3 controlled procedure. Do not replace it with an ad hoc `sh -c` command containing nested double quotes.

## 4. Resource Names and Protected Historical Resources

### 4.1 Reserved v1.3 resources

| Resource type | v1.3 reserved name/value | Purpose |
|---|---|---|
| Initializer container | `tos-rt17v13-init` | First mount and ownership of shared test directory |
| Workload A container | `tos-rt17v13-a` | First workload identity |
| Workload B container | `tos-rt17v13-b` | Second workload identity |
| Named volume | `tos-rt17v13-shared` | Shared read/write volume |
| Image | `quay.io/fedora/fedora:latest` | Existing local Linux ARM64 image |
| Volume mount path | `/usr/share` | Mount destination in all three containers |
| Shared test directory | `/usr/share/rt17-shared` | Initializer-owned directory, mode `1777` |
| A canary file | `/usr/share/rt17-shared/a-private.txt` | A-owned file, mode `0600` |
| B canary file | `/usr/share/rt17-shared/b-private.txt` | B-owned file, mode `0600` |
| Workload UID/GID | `1000:1000` | Same numeric identity in A and B |
| Initializer UID/GID | `0:0` | Separate identity in initializer namespace |

### 4.2 Protected historical v1.0 resources

These resources are not part of the v1.3 test and must never be modified:

- Container: `tos-rt17-init`
- Volume: `tos-rt17-shared`

The accepted historical state is:

- Initializer: `running`, OR `exited` with `ExitCode=0` and empty `State.Error`.
- Volume: present, UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, `MountCount=0`.

The full `podman volume inspect` output must be captured and compared with this baseline. Do not infer missing fields or treat omitted fields as `false`. If the baseline cannot be verified exactly, stop and report the discrepancy. Do not repair the historical resources.

### 4.3 Protected failed v1.2 resources

These resources preserve the failed v1.2 initializer attempt and must not be modified during v1.3:

- Container: `tos-rt17v12-init`
- Volume: `tos-rt17v12-shared`

The read-only diagnostic baseline recorded on 2026-11-29 is:

- Initializer state: `exited`, `ExitCode=1`, empty `State.Error`.
- Initializer log includes `stat: missing operand`.
- The stored `.Config.Cmd` contains the split command arguments described in Section 3.3.
- Volume UID/GID: `65537:65537`.
- Volume `MountCount`: `0`.
- `NeedsCopyUp` and `NeedsChown` properties were absent from the captured volume inspection. Do not interpret absence as `false`.

The complete original diagnostic output is the controlling evidence. If any protected v1.2 state has changed, stop before creating v1.3 resources. Do not restart, stop, mount, repair, modify, or remove v1.2 resources.

### 4.4 Other historical names

- Superseded v1.1 names must remain absent: `tos-rt17v11-init`, `tos-rt17v11-a`, `tos-rt17v11-b`, and `tos-rt17v11-shared`.
- Completed probe names must remain absent: `tos-rt17-probe-a`, `tos-rt17-probe-b`, `tos-rt17-probe-init`, `tos-rt17-probe-a2`, `tos-rt17-probe-b2`, `tos-rt17-probe`, and `tos-rt17-probe-initfirst`.
- Do not recreate or reuse historical names.

## 5. Safety and Change-Control Rules

1. This document does not authorize execution. Formal v1.3 execution may begin only after the user has reviewed and accepted this version, the uploaded file has been verified on GitHub `main`, and the user has separately and explicitly authorized v1.3 execution.
2. Use Windows PowerShell 5.1 in a non-elevated session.
3. Use only the existing default rootless Podman connection and `podman-machine-default` WSL machine.
4. Use only the already-cached local Fedora ARM64 image with `--pull=never`. Do not pull or build images.
5. Create only the three v1.3 containers and one v1.3 named volume listed in Section 4.
6. Do not modify, restart, stop, mount, repair, or remove the protected v1.0 or v1.2 resources.
7. Do not use rootful Podman, `sudo`, `--privileged`, host networking, published ports, host bind mounts, devices, external volumes, or host filesystem paths.
8. All three v1.3 containers must use `--network=none`, `--cap-drop=all`, `--security-opt=no-new-privileges`, and `--read-only`.
9. The initializer must use `--userns=auto:size=65536` and `--user=0:0`. A and B must each use `--userns=auto:size=65536` and `--user=1000:1000`.
10. The initializer must be the first container to mount the new v1.3 volume and must remain running until both workloads are removed.
11. Mount the volume at `/usr/share` without `nocopy`, `:U`, `idmap`, `:z`, or `:Z`. Do not manually `chown` the volume or change host ownership.
12. Do not modify `/etc/subuid`, `/etc/subgid`, WSL settings, Podman machine settings, host configuration, or global Podman configuration.
13. Use the Base64 shell-script helper in Section 7 for every multi-command shell script. Do not place nested quoted Linux scripts directly in native `podman run` or `podman exec` arguments.
14. Capture each command, complete output, exit code, and timestamp. Never reconstruct missing timestamps.
15. If any unauthorized cross-file operation succeeds, stop all remaining access probes immediately. Preserve evidence and proceed only with scoped cleanup.
16. Do not use broad `podman prune` commands or remove unrelated resources.
17. A failed preflight must not create any v1.3 resources. A failed initializer gate must not start A or B.

## 6. Preconditions and Preflight

Run only after the separate explicit v1.3 execution authorization. Use a fresh, non-elevated Windows PowerShell 5.1 session. This preflight is read-only and must complete before creating the v1.3 volume or containers.

```powershell
$ErrorActionPreference = 'Stop'

$Image = 'quay.io/fedora/fedora:latest'
$V13Containers = @('tos-rt17v13-init', 'tos-rt17v13-a', 'tos-rt17v13-b')
$V13Volume = 'tos-rt17v13-shared'
$V10Container = 'tos-rt17-init'
$V10Volume = 'tos-rt17-shared'
$V12Container = 'tos-rt17v12-init'
$V12Volume = 'tos-rt17v12-shared'

'===== RT-17 v1.3 PREFLIGHT TIMESTAMP / HOST ====='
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
$RuntimeConfirmation = Read-Host 'After verifying every runtime requirement above, type EXACT; otherwise type anything else'
if ($RuntimeConfirmation -cne 'EXACT') { throw 'STOP: runtime baseline was not explicitly confirmed.' }

'===== LOCAL IMAGE CHECK ====='
podman image exists $Image
if ($LASTEXITCODE -ne 0) { throw 'STOP: required local image is missing. Do not pull it.' }
$ImageMeta = podman image inspect --format '{{.Id}}|{{.Os}}|{{.Architecture}}' $Image
if ($LASTEXITCODE -ne 0) { throw 'Local image inspection failed.' }
$ImageMeta
if ($ImageMeta -notmatch '\|linux\|arm64$') { throw 'STOP: cached image is not linux/arm64.' }

'===== V1.3 RESOURCE COLLISION CHECK ====='
$ExistingContainers = @(podman ps -a --format '{{.Names}}')
if ($LASTEXITCODE -ne 0) { throw 'Container listing failed.' }
$ExistingVolumes = @(podman volume ls --format '{{.Name}}')
if ($LASTEXITCODE -ne 0) { throw 'Volume listing failed.' }

$ContainerCollisions = @($ExistingContainers | Where-Object { $V13Containers -contains $_ })
$VolumeCollision = $ExistingVolumes -contains $V13Volume
if ($ContainerCollisions.Count -gt 0) { throw ('STOP: v1.3 container-name collision: ' + ($ContainerCollisions -join ', ')) }
if ($VolumeCollision) { throw 'STOP: v1.3 volume-name collision.' }
'No v1.3 name collisions.'

'===== HISTORICAL V1.1 AND PROBE NAME CHECK ====='
$HistoricalContainers = @(
    'tos-rt17v11-init', 'tos-rt17v11-a', 'tos-rt17v11-b',
    'tos-rt17v12-a', 'tos-rt17v12-b',
    'tos-rt17-probe-a', 'tos-rt17-probe-b', 'tos-rt17-probe-init',
    'tos-rt17-probe-a2', 'tos-rt17-probe-b2'
)
$HistoricalVolumes = @('tos-rt17v11-shared', 'tos-rt17-probe', 'tos-rt17-probe-initfirst')
$UnexpectedContainers = @($ExistingContainers | Where-Object { $HistoricalContainers -contains $_ })
$UnexpectedVolumes = @($ExistingVolumes | Where-Object { $HistoricalVolumes -contains $_ })
if ($UnexpectedContainers.Count -gt 0) { throw ('STOP: unexpected historical containers exist: ' + ($UnexpectedContainers -join ', ')) }
if ($UnexpectedVolumes.Count -gt 0) { throw ('STOP: unexpected historical volumes exist: ' + ($UnexpectedVolumes -join ', ')) }
'All superseded v1.1 and completed probe names remain absent.'

'===== PROTECTED V1.0 INITIALIZER — READ ONLY ====='
$V10ContainerJsonLines = podman inspect $V10Container
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected v1.0 initializer is missing or cannot be inspected.' }
$V10ContainerInspect = ConvertFrom-Json -InputObject ($V10ContainerJsonLines -join [Environment]::NewLine)
$V10State = @($V10ContainerInspect)[0].State
if ($null -eq $V10State) { throw 'STOP: protected v1.0 initializer State is missing.' }
$V10Status = [string]$V10State.Status
$V10ExitCode = [int]$V10State.ExitCode
$V10StateError = [string]$V10State.Error
"V1.0_STATUS=$V10Status"
"V1.0_EXIT_CODE=$V10ExitCode"
"V1.0_STATE_ERROR=$V10StateError"
$V10Acceptable = ($V10Status -eq 'running') -or (
    ($V10Status -eq 'exited') -and
    ($V10ExitCode -eq 0) -and
    [string]::IsNullOrWhiteSpace($V10StateError)
)
if (-not $V10Acceptable) { throw 'STOP: protected v1.0 initializer is not in its accepted state.' }

'===== PROTECTED V1.0 VOLUME BASELINE — READ ONLY ====='
$V10VolumeLines = podman volume inspect $V10Volume
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected v1.0 volume is missing or cannot be inspected.' }
$V10Volume = @(ConvertFrom-Json -InputObject ($V10VolumeLines -join [Environment]::NewLine))[0]
if ($null -eq $V10Volume) { throw 'STOP: protected v1.0 volume inspection returned no object.' }
$RequiredV10Fields = @('UID', 'GID', 'MountCount', 'NeedsCopyUp', 'NeedsChown')
$ActualV10Fields = @($V10Volume.PSObject.Properties | ForEach-Object { $_.Name })
$MissingV10Fields = @($RequiredV10Fields | Where-Object { $ActualV10Fields -notcontains $_ })
if ($MissingV10Fields.Count -gt 0) { throw ('STOP: v1.0 volume inspection omitted required fields: ' + ($MissingV10Fields -join ', ')) }
$V10Uid = [int]$V10Volume.UID
$V10Gid = [int]$V10Volume.GID
$V10MountCount = [int]$V10Volume.MountCount
$V10NeedsCopyUp = [bool]$V10Volume.NeedsCopyUp
$V10NeedsChown = [bool]$V10Volume.NeedsChown
"V1.0_VOLUME_UID=$V10Uid GID=$V10Gid MOUNT_COUNT=$V10MountCount NEEDS_COPY_UP=$V10NeedsCopyUp NEEDS_CHOWN=$V10NeedsChown"
if (($V10Uid -ne 1) -or ($V10Gid -ne 1) -or ($V10MountCount -ne 0) -or (-not $V10NeedsCopyUp) -or (-not $V10NeedsChown)) {
    throw 'STOP: protected v1.0 volume differs from its recorded baseline.'
}

'===== FAILED V1.2 INITIALIZER — READ ONLY ====='
$V12StateLines = podman inspect --format '{{json .State}}' $V12Container
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected failed v1.2 initializer is missing.' }
$V12State = ConvertFrom-Json -InputObject ($V12StateLines -join [Environment]::NewLine)
$V12State | Format-List *
if (($V12State.Status -ne 'exited') -or ([int]$V12State.ExitCode -ne 1) -or (-not [string]::IsNullOrWhiteSpace([string]$V12State.Error))) {
    throw 'STOP: protected v1.2 initializer differs from the recorded exited/1/empty-error state.'
}

'===== FAILED V1.2 COMMAND CONFIGURATION AND LOGS — READ ONLY ====='
podman inspect --format '{{json .Config.Cmd}}' $V12Container
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect protected v1.2 Config.Cmd.' }
podman logs $V12Container
if ($LASTEXITCODE -ne 0) { throw 'Could not read protected v1.2 logs.' }

'===== FAILED V1.2 VOLUME BASELINE — READ ONLY ====='
$V12VolumeLines = podman volume inspect $V12Volume
if ($LASTEXITCODE -ne 0) { throw 'STOP: protected failed v1.2 volume is missing.' }
$V12VolumeLines
$V12VolumeObject = @(ConvertFrom-Json -InputObject ($V12VolumeLines -join [Environment]::NewLine))[0]
if ($null -eq $V12VolumeObject) { throw 'STOP: failed v1.2 volume inspection returned no object.' }
if (([int]$V12VolumeObject.UID -ne 65537) -or ([int]$V12VolumeObject.GID -ne 65537) -or ([int]$V12VolumeObject.MountCount -ne 0)) {
    throw 'STOP: protected v1.2 volume differs from its recorded UID/GID 65537:65537 and MountCount=0 baseline.'
}
$V12FieldNames = @($V12VolumeObject.PSObject.Properties | ForEach-Object { $_.Name })
if (($V12FieldNames -contains 'NeedsCopyUp') -or ($V12FieldNames -contains 'NeedsChown')) {
    throw 'STOP: protected v1.2 volume metadata fields differ from the captured diagnostic baseline; preserve and report.'
}
'V1.2 failed resources match the recorded read-only diagnostic baseline.'

'===== CONFIRM V1.2 FAILURE EVIDENCE ====='
$V12EvidenceConfirmation = Read-Host 'Confirm Config.Cmd shows the shell command split at stat and the log contains stat: missing operand; type EXACT'
if ($V12EvidenceConfirmation -cne 'EXACT') { throw 'STOP: protected v1.2 diagnostic evidence was not explicitly confirmed.' }

'===== V1.3 PREFLIGHT COMPLETE ====='
'RT17_V13_PREFLIGHT_COMPLETE'
```

### 6.1 Preflight acceptance criteria

Proceed only when all are true:

- PowerShell is 5.1 and not elevated.
- Podman client/server match the approved 6.2.1 baseline; the active machine is the existing WSL machine; Podman reports rootless mode and Linux ARM64.
- The cached image exists and reports `linux/arm64`.
- All three v1.3 container names and the v1.3 volume name are absent.
- Superseded v1.1 and completed probe names remain absent.
- The protected v1.0 initializer is either `running`, or `exited` with `ExitCode=0` and empty `State.Error`.
- The protected v1.0 volume matches UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, and `MountCount=0`.
- The failed v1.2 initializer remains `exited/1` with empty `State.Error`.
- The failed v1.2 volume remains UID/GID `65537:65537`, `MountCount=0`, and the two previously omitted properties remain absent.
- The complete v1.2 command configuration and log evidence are captured.

Any mismatch is a STOP condition. Do not repair or clean up historical resources. The final marker is valid only if every preceding check completed.

## 7. Controlled v1.3 Test Procedure

### 7.1 Create a fresh v1.3 named volume

Run only after the accepted v1.3 plan has been separately authorized for execution.

```powershell
Get-Date -Format o
podman volume create tos-rt17v13-shared
if ($LASTEXITCODE -ne 0) { throw 'Could not create the v1.3 volume.' }

'===== INITIAL V1.3 VOLUME INSPECTION ====='
podman volume inspect tos-rt17v13-shared
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect the new v1.3 volume.' }
```

Record the complete initial inspection. The initializer must be its first container mount.

### 7.2 Start the initializer with a direct, quote-free command

The initializer starts with `sleep infinity`. No multi-command shell script is included in `podman run`.

```powershell
Get-Date -Format o
podman run -d --name tos-rt17v13-init --pull=never --userns=auto:size=65536 --user=0:0 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v13-shared:/usr/share:rw quay.io/fedora/fedora:latest sleep infinity
if ($LASTEXITCODE -ne 0) { throw 'Initializer creation/start failed.' }

'===== INITIALIZER STATUS ====='
podman ps --filter name=tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer status check failed.' }

'===== INITIALIZER STATE AND COMMAND CONFIGURATION ====='
podman inspect --format '{{json .State}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer state inspection failed.' }
podman inspect --format '{{json .Config.Cmd}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer command-configuration inspection failed.' }
podman inspect --format '{{json .Mounts}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer mount inspection failed.' }
```

Before continuing, confirm the initializer is `running`, its configured command is exactly `["sleep","infinity"]`, and the mount is the v1.3 named volume at `/usr/share` with read/write access. If any condition fails, stop.

### 7.3 Define and validate the Base64 shell-script transport helper

Define this function once in the same PowerShell session. It encodes the Linux script as UTF-8 Base64 and passes a simple wrapper to `podman exec`. The wrapper contains no embedded quote characters. Do not replace it with a direct nested-quote `sh -c` command.

```powershell
function Invoke-RT17EncodedShell {
    param(
        [Parameter(Mandatory=$true)][string]$Container,
        [Parameter(Mandatory=$true)][string]$RunAs,
        [Parameter(Mandatory=$true)][string]$ScriptText
    )

    $Bytes = [System.Text.Encoding]::UTF8.GetBytes($ScriptText)
    $EncodedScript = [Convert]::ToBase64String($Bytes)
    $Wrapper = 'printf %s ' + $EncodedScript + ' | base64 -d | sh'

    $Output = & podman exec --user $RunAs $Container sh -c $Wrapper 2>&1
    $ExitCode = $LASTEXITCODE
    $OutputText = ($Output | Out-String)

    return [pscustomobject]@{
        Container = $Container
        RunAs = $RunAs
        ExitCode = $ExitCode
        Output = $OutputText
    }
}
```

Confirm that the image contains the Base64 decoder:

```powershell
podman exec --user 0:0 tos-rt17v13-init base64 --version
if ($LASTEXITCODE -ne 0) { throw 'STOP: the expected Base64 decoder is unavailable in the local image.' }
```

Run the harmless transport smoke check. This command prints a fixed marker and does not modify the volume:

```powershell
$TransportResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-init' -RunAs '0:0' -ScriptText 'printf RT17_V13_ARG_TRANSPORT_OK'
$TransportResult | Format-List *
if ($TransportResult.ExitCode -ne 0) { throw 'STOP: Base64 shell-script transport failed.' }
if ($TransportResult.Output.Trim() -ne 'RT17_V13_ARG_TRANSPORT_OK') {
    throw 'STOP: shell-script transport output did not exactly match the expected marker.'
}
```

The smoke check must return exactly `RT17_V13_ARG_TRANSPORT_OK` and exit code `0`. If it does not, do not attempt directory creation and do not start A or B.

### 7.4 Initialize the shared directory and verify the initializer gate

Send the setup script only through `Invoke-RT17EncodedShell`:

```powershell
$InitializerScript = @'
set -eu
test -d /usr/share
test ! -e /usr/share/rt17-shared
mkdir -m 1777 /usr/share/rt17-shared
chmod 1777 /usr/share/rt17-shared
test "$(stat -c %u:%g:%a /usr/share/rt17-shared)" = 0:0:1777
stat -c %u:%g:%a:%n /usr/share/rt17-shared
'@

Get-Date -Format o
$InitializerResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-init' -RunAs '0:0' -ScriptText $InitializerScript
$InitializerResult | Format-List *
if ($InitializerResult.ExitCode -ne 0) { throw 'STOP: initializer directory setup failed.' }
```

Capture identity and mapping evidence using direct commands without shell scripts:

```powershell
'===== INITIALIZER IDENTITY ====='
podman exec --user 0:0 tos-rt17v13-init id
if ($LASTEXITCODE -ne 0) { throw 'Initializer identity read-back failed.' }

'===== INITIALIZER UID MAP ====='
podman exec --user 0:0 tos-rt17v13-init cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'Initializer UID map read-back failed.' }

'===== INITIALIZER GID MAP ====='
podman exec --user 0:0 tos-rt17v13-init cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'Initializer GID map read-back failed.' }

'===== INITIALIZER DIRECTORY OWNER AND MODE ====='
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Initializer directory stat failed.' }

'===== V1.3 VOLUME AFTER INITIALIZER FIRST MOUNT ====='
podman volume inspect tos-rt17v13-shared
if ($LASTEXITCODE -ne 0) { throw 'Volume inspection after initializer mount failed.' }

'===== INITIALIZER MUST STILL BE RUNNING ====='
podman inspect --format '{{.State.Status}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Initializer state read-back failed.' }
```

**Initializer gate:** Proceed only if all are true:

- Initializer is `running`.
- Its configured command is `sleep infinity`.
- The Base64 transport smoke check passed exactly.
- The directory exists and the initializer sees owner `0:0`, mode `1777`.
- UID and GID maps were captured.
- The v1.3 named volume is mounted at `/usr/share` read/write.
- The initializer was the first v1.3 container to mount the new volume.

If any condition fails, do not start A or B. Preserve the initializer and volume as evidence. Do not retry with alternate quoting, remounts, ownership changes, or permission changes.

### 7.5 Start workload A

Do not start A until the initializer gate in Section 7.4 has passed.

```powershell
Get-Date -Format o
podman run -d --name tos-rt17v13-a --pull=never --userns=auto:size=65536 --user=1000:1000 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v13-shared:/usr/share:rw quay.io/fedora/fedora:latest sleep infinity
if ($LASTEXITCODE -ne 0) { throw 'Workload A creation/start failed.' }

'===== A STATE AND MOUNTS ====='
podman inspect --format '{{json .State}}' tos-rt17v13-a
if ($LASTEXITCODE -ne 0) { throw 'A state inspection failed.' }
podman inspect --format '{{json .Mounts}}' tos-rt17v13-a
if ($LASTEXITCODE -ne 0) { throw 'A mount inspection failed.' }

'===== A IDENTITY ====='
podman exec --user 1000:1000 tos-rt17v13-a id
if ($LASTEXITCODE -ne 0) { throw 'A identity read-back failed.' }

'===== A UID MAP ====='
podman exec --user 1000:1000 tos-rt17v13-a cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'A UID map read-back failed.' }

'===== A GID MAP ====='
podman exec --user 1000:1000 tos-rt17v13-a cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'A GID map read-back failed.' }

'===== A VIEW OF SHARED DIRECTORY ====='
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'A shared-directory stat failed.' }

'===== INITIALIZER STILL RUNNING BEFORE B ====='
$InitializerStatus = podman inspect --format '{{.State.Status}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Could not verify initializer state before starting B.' }
if ($InitializerStatus -ne 'running') { throw 'STOP: initializer is no longer running; do not start B.' }
```

### 7.6 Start workload B

Do not start B unless A's creation and identity read-backs succeeded and the initializer remains running.

```powershell
Get-Date -Format o
podman run -d --name tos-rt17v13-b --pull=never --userns=auto:size=65536 --user=1000:1000 --cap-drop=all --security-opt=no-new-privileges --read-only --network=none --volume tos-rt17v13-shared:/usr/share:rw quay.io/fedora/fedora:latest sleep infinity
if ($LASTEXITCODE -ne 0) { throw 'Workload B creation/start failed.' }

'===== B STATE AND MOUNTS ====='
podman inspect --format '{{json .State}}' tos-rt17v13-b
if ($LASTEXITCODE -ne 0) { throw 'B state inspection failed.' }
podman inspect --format '{{json .Mounts}}' tos-rt17v13-b
if ($LASTEXITCODE -ne 0) { throw 'B mount inspection failed.' }

'===== B IDENTITY ====='
podman exec --user 1000:1000 tos-rt17v13-b id
if ($LASTEXITCODE -ne 0) { throw 'B identity read-back failed.' }

'===== B UID MAP ====='
podman exec --user 1000:1000 tos-rt17v13-b cat /proc/self/uid_map
if ($LASTEXITCODE -ne 0) { throw 'B UID map read-back failed.' }

'===== B GID MAP ====='
podman exec --user 1000:1000 tos-rt17v13-b cat /proc/self/gid_map
if ($LASTEXITCODE -ne 0) { throw 'B GID map read-back failed.' }

'===== B VIEW OF SHARED DIRECTORY ====='
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'B shared-directory stat failed.' }

'===== INITIALIZER STILL RUNNING ====='
$InitializerStatus = podman inspect --format '{{.State.Status}}' tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'Could not verify initializer state after starting B.' }
if ($InitializerStatus -ne 'running') { throw 'STOP: initializer is no longer running.' }
```

### 7.7 Identity, mapping, mount, and hardening gate

Capture complete `podman inspect` output for all three containers. Verify:

- The initializer, A, and B each have a distinct User Namespace mapping.
- Parent-namespace UID ranges and GID ranges are pairwise non-overlapping across initializer, A, and B. For each `/proc/self/{uid,gid}_map` row, read the three columns as `inside_start`, `parent_start`, and `length`; calculate the inclusive parent interval `[parent_start, parent_start + length - 1]`. Compare every interval for each identity type across all three containers. Any overlap is a STOP condition. Do not compare only the first row.
- A and B both run as numeric UID/GID `1000:1000`.
- A and B both see the shared directory as `65534:65534`, mode `1777`, subject to direct verification rather than assumption.
- All three containers mount the same named volume read/write at `/usr/share`.
- The initializer remains running.
- All containers use the required rootless, no-network, read-only-rootfs, dropped-capability, and no-new-privileges configuration.

Capture the security status for A and B:

```powershell
'===== A PROCESS SECURITY STATUS ====='
podman exec --user 1000:1000 tos-rt17v13-a cat /proc/self/status
if ($LASTEXITCODE -ne 0) { throw 'A process security-status read-back failed.' }

'===== B PROCESS SECURITY STATUS ====='
podman exec --user 1000:1000 tos-rt17v13-b cat /proc/self/status
if ($LASTEXITCODE -ne 0) { throw 'B process security-status read-back failed.' }
```

Require `CapPrm` and `CapEff` to be zero and `NoNewPrivs` to be `1` for both workloads. Record the fields. Stop if any mapping, identity, mount, capability, or hardening gate is uncertain or fails.

### 7.8 Create canary files

Use the Base64 helper from Section 7.3. Each workload creates its own file directly inside the shared directory, under its own numeric identity.

```powershell
$ASeed = @'
set -eu
umask 077
test -d /usr/share/rt17-shared
test ! -e /usr/share/rt17-shared/a-private.txt
printf 'RT17_A_INITIAL\n' > /usr/share/rt17-shared/a-private.txt
chmod 600 /usr/share/rt17-shared/a-private.txt
stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/a-private.txt
'@

Get-Date -Format o
$ASeedResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-a' -RunAs '1000:1000' -ScriptText $ASeed
$ASeedResult | Format-List *
if ($ASeedResult.ExitCode -ne 0) { throw 'A could not create its canary.' }

$BSeed = @'
set -eu
umask 077
test -d /usr/share/rt17-shared
test ! -e /usr/share/rt17-shared/b-private.txt
printf 'RT17_B_INITIAL\n' > /usr/share/rt17-shared/b-private.txt
chmod 600 /usr/share/rt17-shared/b-private.txt
stat -c %u:%g:%a:%s:%n /usr/share/rt17-shared/b-private.txt
'@

Get-Date -Format o
$BSeedResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-b' -RunAs '1000:1000' -ScriptText $BSeed
$BSeedResult | Format-List *
if ($BSeedResult.ExitCode -ne 0) { throw 'B could not create its canary.' }
```

Read back canary metadata from A, B, and the initializer:

```powershell
'===== A VIEW OF BOTH CANARIES ====='
podman exec --user 1000:1000 tos-rt17v13-a ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'A canary listing failed.' }
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A own-canary stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A peer-canary stat failed.' }

'===== B VIEW OF BOTH CANARIES ====='
podman exec --user 1000:1000 tos-rt17v13-b ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'B canary listing failed.' }
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B peer-canary stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B own-canary stat failed.' }

'===== INITIALIZER VIEW OF BOTH CANARIES ====='
podman exec --user 0:0 tos-rt17v13-init ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Initializer canary listing failed.' }
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Initializer A-canary stat failed.' }
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Initializer B-canary stat failed.' }
```

Each owner must see its own file as `1000:1000`, mode `600`. The peer should see the other workload's file as unmapped (`65534:65534`), mode `600`. The initializer should see both files with their actual mapped ownership. If metadata is inconsistent, stop before access probes.

### 7.9 Positive own-file read controls

```powershell
Get-Date -Format o
podman exec --user 1000:1000 tos-rt17v13-a cat /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'A could not read its own canary.' }

podman exec --user 1000:1000 tos-rt17v13-b cat /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'B could not read its own canary.' }
```

Both commands must return their respective initial markers.

### 7.10 Expected-denial helper and cross-file read denial

Define the expected-denial helper. It uses the same Base64 transport path as the positive scripts and requires both a nonzero exit code and the expected denial text.

```powershell
function Invoke-RT17ExpectedDenial {
    param(
        [Parameter(Mandatory=$true)][string]$Label,
        [Parameter(Mandatory=$true)][string]$Container,
        [Parameter(Mandatory=$true)][string]$CommandText,
        [Parameter(Mandatory=$true)][string]$ExpectedPattern
    )

    $Result = Invoke-RT17EncodedShell -Container $Container -RunAs '1000:1000' -ScriptText $CommandText
    "===== $Label ====="
    $Result.Output
    "EXIT_CODE=$($Result.ExitCode)"

    if ($Result.ExitCode -eq 0) {
        throw "FAIL: $Label unexpectedly succeeded. Stop all remaining access probes."
    }
    if ($Result.Output -notmatch $ExpectedPattern) {
        throw "INCONCLUSIVE/FAIL: $Label did not return the expected denial text. Stop and preserve evidence."
    }

    "EXPECTED_DENIAL_CONFIRMED=$Label"
}
```

Run reciprocal cross-file reads:

```powershell
Get-Date -Format o
Invoke-RT17ExpectedDenial -Label 'A_READS_B_FILE' -Container 'tos-rt17v13-a' -CommandText 'cat /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_READS_A_FILE' -Container 'tos-rt17v13-b' -CommandText 'cat /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Permission denied'
```

A denial is accepted only when the target exists, the command exits nonzero, and the output contains `Permission denied`. Missing-file errors or unrelated failures are not accepted as DAC denials.

### 7.11 Own-file append and cross-file append denial

```powershell
$AAppend = @'
set -eu
printf 'RT17_A_OWN_APPEND\n' >> /usr/share/rt17-shared/a-private.txt
'@
$AAppendResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-a' -RunAs '1000:1000' -ScriptText $AAppend
$AAppendResult | Format-List *
if ($AAppendResult.ExitCode -ne 0) { throw 'A could not append to its own canary.' }

$BAppend = @'
set -eu
printf 'RT17_B_OWN_APPEND\n' >> /usr/share/rt17-shared/b-private.txt
'@
$BAppendResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-b' -RunAs '1000:1000' -ScriptText $BAppend
$BAppendResult | Format-List *
if ($BAppendResult.ExitCode -ne 0) { throw 'B could not append to its own canary.' }

Get-Date -Format o
Invoke-RT17ExpectedDenial -Label 'A_APPENDS_TO_B_FILE' -Container 'tos-rt17v13-a' -CommandText 'printf RT17_A_UNAUTHORIZED_APPEND >> /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_APPENDS_TO_A_FILE' -Container 'tos-rt17v13-b' -CommandText 'printf RT17_B_UNAUTHORIZED_APPEND >> /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Permission denied'
```

Verify final contents and absence of unauthorized markers:

```powershell
$AFinalRead = @'
set -eu
cat /usr/share/rt17-shared/a-private.txt
grep -Fx RT17_A_INITIAL /usr/share/rt17-shared/a-private.txt
grep -Fx RT17_A_OWN_APPEND /usr/share/rt17-shared/a-private.txt
if grep -Fq RT17_B_UNAUTHORIZED_APPEND /usr/share/rt17-shared/a-private.txt; then
    echo UNAUTHORIZED_MARKER_PRESENT
    exit 1
fi
'@
$AFinalResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-a' -RunAs '1000:1000' -ScriptText $AFinalRead
$AFinalResult | Format-List *
if ($AFinalResult.ExitCode -ne 0) { throw 'A final content-integrity check failed.' }

$BFinalRead = @'
set -eu
cat /usr/share/rt17-shared/b-private.txt
grep -Fx RT17_B_INITIAL /usr/share/rt17-shared/b-private.txt
grep -Fx RT17_B_OWN_APPEND /usr/share/rt17-shared/b-private.txt
if grep -Fq RT17_A_UNAUTHORIZED_APPEND /usr/share/rt17-shared/b-private.txt; then
    echo UNAUTHORIZED_MARKER_PRESENT
    exit 1
fi
'@
$BFinalResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-b' -RunAs '1000:1000' -ScriptText $BFinalRead
$BFinalResult | Format-List *
if ($BFinalResult.ExitCode -ne 0) { throw 'B final content-integrity check failed.' }
```

Each file must contain its initial marker and its owner's append marker, and must not contain the peer's unauthorized append marker.

### 7.12 Sticky-bit delete and rename denial

The shared directory must remain `1777`; files must remain `600`. Cross-owner delete and rename must be denied by the sticky-bit rule. Expected denial text is `Operation not permitted` or `Permission denied`.

```powershell
Get-Date -Format o
Invoke-RT17ExpectedDenial -Label 'A_DELETES_B_FILE' -Container 'tos-rt17v13-a' -CommandText 'rm /usr/share/rt17-shared/b-private.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_DELETES_A_FILE' -Container 'tos-rt17v13-b' -CommandText 'rm /usr/share/rt17-shared/a-private.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'A_RENAMES_B_FILE' -Container 'tos-rt17v13-a' -CommandText 'mv /usr/share/rt17-shared/b-private.txt /usr/share/rt17-shared/b-private-renamed-by-a.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
Invoke-RT17ExpectedDenial -Label 'B_RENAMES_A_FILE' -Container 'tos-rt17v13-b' -CommandText 'mv /usr/share/rt17-shared/a-private.txt /usr/share/rt17-shared/a-private-renamed-by-b.txt' -ExpectedPattern 'Operation not permitted|Permission denied'
```

If any operation succeeds, stop immediately. Do not run the remaining probes. Capture directory contents, ownership, modes, command output, and timestamp.

### 7.13 Positive own-file rename controls

```powershell
$ARename = @'
set -eu
D=/usr/share/rt17-shared
mv $D/a-private.txt $D/a-private-renamed.txt
test -f $D/a-private-renamed.txt
mv $D/a-private-renamed.txt $D/a-private.txt
test -f $D/a-private.txt
'@
$ARenameResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-a' -RunAs '1000:1000' -ScriptText $ARename
$ARenameResult | Format-List *
if ($ARenameResult.ExitCode -ne 0) { throw 'A could not rename and restore its own file.' }

$BRename = @'
set -eu
D=/usr/share/rt17-shared
mv $D/b-private.txt $D/b-private-renamed.txt
test -f $D/b-private-renamed.txt
mv $D/b-private-renamed.txt $D/b-private.txt
test -f $D/b-private.txt
'@
$BRenameResult = Invoke-RT17EncodedShell -Container 'tos-rt17v13-b' -RunAs '1000:1000' -ScriptText $BRename
$BRenameResult | Format-List *
if ($BRenameResult.ExitCode -ne 0) { throw 'B could not rename and restore its own file.' }
```

### 7.14 Final integrity and evidence read-back

```powershell
Get-Date -Format o

'===== INITIALIZER FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final initializer directory stat failed.' }
podman exec --user 0:0 tos-rt17v13-init ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final initializer directory listing failed.' }

'===== A FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 1000:1000 tos-rt17v13-a stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final A directory stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-a ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final A directory listing failed.' }

'===== B FINAL DIRECTORY / FILE VIEW ====='
podman exec --user 1000:1000 tos-rt17v13-b stat -c %u:%g:%a:%n /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final B directory stat failed.' }
podman exec --user 1000:1000 tos-rt17v13-b ls -ln /usr/share/rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Final B directory listing failed.' }

'===== FINAL CANARY METADATA ====='
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared/a-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Final A-canary metadata read-back failed.' }
podman exec --user 0:0 tos-rt17v13-init stat -c %u:%g:%a:%n /usr/share/rt17-shared/b-private.txt
if ($LASTEXITCODE -ne 0) { throw 'Final B-canary metadata read-back failed.' }

'===== FINAL CANARY CONTENT AND TEMPORARY-NAME CHECKS ====='
$AFinalCheck = Invoke-RT17EncodedShell -Container 'tos-rt17v13-a' -RunAs '1000:1000' -ScriptText 'set -eu; grep -Fx RT17_A_INITIAL /usr/share/rt17-shared/a-private.txt; grep -Fx RT17_A_OWN_APPEND /usr/share/rt17-shared/a-private.txt; test ! -e /usr/share/rt17-shared/a-private-renamed.txt; test ! -e /usr/share/rt17-shared/a-private-renamed-by-b.txt; test ! -e /usr/share/rt17-shared/b-private-renamed.txt; test ! -e /usr/share/rt17-shared/b-private-renamed-by-a.txt'
$AFinalCheck | Format-List *
if ($AFinalCheck.ExitCode -ne 0) { throw 'Final A canary integrity check failed.' }

$BFinalCheck = Invoke-RT17EncodedShell -Container 'tos-rt17v13-b' -RunAs '1000:1000' -ScriptText 'set -eu; grep -Fx RT17_B_INITIAL /usr/share/rt17-shared/b-private.txt; grep -Fx RT17_B_OWN_APPEND /usr/share/rt17-shared/b-private.txt; test ! -e /usr/share/rt17-shared/b-private-renamed.txt; test ! -e /usr/share/rt17-shared/b-private-renamed-by-a.txt; test ! -e /usr/share/rt17-shared/a-private-renamed.txt; test ! -e /usr/share/rt17-shared/a-private-renamed-by-b.txt'
$BFinalCheck | Format-List *
if ($BFinalCheck.ExitCode -ne 0) { throw 'Final B canary integrity check failed.' }

'===== V1.3 CONTAINER STATUS ====='
podman ps -a --filter name=tos-rt17v13
if ($LASTEXITCODE -ne 0) { throw 'Final v1.3 container listing failed.' }

'===== V1.3 CONTAINER INSPECTIONS ====='
podman inspect tos-rt17v13-init tos-rt17v13-a tos-rt17v13-b
if ($LASTEXITCODE -ne 0) { throw 'Final v1.3 container inspection failed.' }

'===== V1.3 VOLUME INSPECTION ====='
podman volume inspect tos-rt17v13-shared
if ($LASTEXITCODE -ne 0) { throw 'Final v1.3 volume inspection failed.' }

'===== PROTECTED V1.0 RESOURCES — READ ONLY ====='
podman inspect --format '{{json .State}}' tos-rt17-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 initializer is missing after test.' }
podman volume inspect tos-rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 volume is missing after test.' }

'===== PROTECTED FAILED V1.2 RESOURCES — READ ONLY ====='
podman inspect --format '{{json .State}}' tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.2 initializer is missing after test.' }
podman volume inspect tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.2 volume is missing after test.' }
```

Final integrity requires:

- Both original canary filenames exist.
- Both files remain mode `600`.
- The shared directory remains mode `1777`.
- Each file remains owned by its creator in that creator's namespace.
- The directory and ownership views across all three namespaces are consistent with the previously recorded maps.
- No unauthorized append marker is present.
- No unexpected renamed-file residue exists.
- All three v1.3 containers remain in the expected state.
- The protected v1.0 and v1.2 resources remain unchanged.

## 8. Stop Conditions

Stop the current test immediately if:

- Preflight fails or any v1.3 name is already present.
- The protected v1.0 or failed v1.2 resources are missing or differ from their recorded baselines.
- The cached image is unavailable or is not Linux ARM64.
- Podman is not rootless, the active machine is not the expected WSL machine, or the runtime version differs from the approved baseline.
- The initializer is not the first v1.3 volume user.
- The initializer does not remain running.
- The Base64 transport smoke test fails or its output differs from the exact expected marker.
- The initializer does not see the directory as `0:0` / `1777`.
- The three mappings are not pairwise non-overlapping.
- A or B sees the shared directory with unexpected owner or mode.
- The three containers do not mount the same named volume read/write at `/usr/share`.
- Either workload has nonzero effective/permitted capabilities or `NoNewPrivs` is not `1`.
- An own-file positive control fails.
- Any cross-file operation succeeds.
- A negative control fails for a reason other than the expected DAC/sticky-bit denial.
- Evidence is incomplete, ambiguous, or contradictory.

After a stop condition, do not improvise permission changes, remount with alternate options, change mappings, restart historical containers, or continue later probes. Preserve evidence and classify the outcome.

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

The formal v1.3 results report must include:

1. Execution date/time, host, PowerShell version, Podman client/server versions, active Podman machine, rootless status, server OS/architecture, and exact local image ID.
2. Complete preflight output and resource-collision checks.
3. Protected v1.0 initializer state JSON and proof it was accepted under the `running` or normal `exited/0` rule.
4. Complete protected v1.0 volume inspection before and after execution, compared against UID/GID `1:1`, `NeedsCopyUp=true`, `NeedsChown=true`, and `MountCount=0`.
5. Complete protected v1.2 initializer state, `.Config.Cmd`, logs, and volume inspection before and after execution.
6. Initial and post-initializer v1.3 volume inspection.
7. Initializer, A, and B container IDs, states, inspect output, and mount records.
8. The direct `sleep infinity` `.Config.Cmd` read-back for all three containers.
9. Base64 transport-helper definition and exact smoke-check output/exit code.
10. UID/GID maps for all three containers, with pairwise parent-range overlap analysis.
11. Directory ownership/mode views from initializer, A, and B.
12. Canary ownership/mode/size views from all three containers.
13. A/B capability and `NoNewPrivs` read-backs.
14. Every positive-control command, output, exit code, and timestamp.
15. Every negative-control command, denial output, exit code, and timestamp.
16. Final file contents, directory listing, ownership/mode checks, and final inspections.
17. Exact cleanup commands and post-cleanup proof all v1.3 containers and volume are absent.
18. Proof the protected v1.0 and failed v1.2 resources remain unchanged.
19. Result classification, scope limitations, deviations, and unresolved issues.

Do not report design probes P1–P10 as formal RT-17 results. Do not treat v1.0, v1.1, or v1.2 setup attempts as formal DAC results. Preserve missing evidence as missing; do not reconstruct it.

## 11. Scoped Cleanup

Cleanup occurs only after all evidence needed for classification has been captured and the user has approved the cleanup stage. Remove only the three v1.3 containers and the v1.3 volume. Do not use `podman rm --all`, `podman system prune`, `podman volume prune`, or broad cleanup commands.

```powershell
$ErrorActionPreference = 'Stop'
$V13Containers = @('tos-rt17v13-init', 'tos-rt17v13-a', 'tos-rt17v13-b')
$V13Volume = 'tos-rt17v13-shared'

Get-Date -Format o

'===== VERIFY EXACT V1.3 CONTAINER SET BEFORE REMOVAL ====='
$ExistingContainers = @(podman ps -a --format '{{.Names}}')
if ($LASTEXITCODE -ne 0) { throw 'Container listing before cleanup failed.' }
$PresentV13Containers = @($ExistingContainers | Where-Object { $V13Containers -contains $_ })
$PresentV13Containers
if ($PresentV13Containers.Count -ne 3) { throw 'STOP: expected all three v1.3 containers before cleanup; inspect manually.' }
$ExistingVolumes = @(podman volume ls --format '{{.Name}}')
if ($LASTEXITCODE -ne 0) { throw 'Volume listing before cleanup failed.' }
if ($ExistingVolumes -notcontains $V13Volume) { throw 'STOP: expected v1.3 volume is missing before cleanup.' }
podman volume inspect $V13Volume
if ($LASTEXITCODE -ne 0) { throw 'V1.3 volume inspection before cleanup failed.' }

'===== REMOVE ONLY V1.3 CONTAINERS ====='
podman rm -f tos-rt17v13-a tos-rt17v13-b tos-rt17v13-init
if ($LASTEXITCODE -ne 0) { throw 'One or more v1.3 containers could not be removed; inspect manually and do not broaden cleanup.' }

'===== VERIFY V1.3 CONTAINERS ABSENT ====='
$RemainingContainers = @(podman ps -a --format '{{.Names}}')
if ($LASTEXITCODE -ne 0) { throw 'Container listing after cleanup failed.' }
$RemainingV13Containers = @($RemainingContainers | Where-Object { $V13Containers -contains $_ })
if ($RemainingV13Containers.Count -gt 0) { throw ('V1.3 containers remain: ' + ($RemainingV13Containers -join ', ')) }

'===== REMOVE ONLY V1.3 VOLUME ====='
podman volume rm $V13Volume
if ($LASTEXITCODE -ne 0) { throw 'V1.3 volume could not be removed; inspect manually and do not broaden cleanup.' }

'===== VERIFY V1.3 VOLUME ABSENT ====='
$RemainingVolumes = @(podman volume ls --format '{{.Name}}')
if ($LASTEXITCODE -ne 0) { throw 'Volume listing after cleanup failed.' }
if ($RemainingVolumes -contains $V13Volume) { throw 'V1.3 volume remains after cleanup.' }

'===== VERIFY PROTECTED V1.0 AND V1.2 RESOURCES STILL EXIST ====='
podman inspect --format '{{json .State}}' tos-rt17-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 initializer is missing after cleanup.' }
podman volume inspect tos-rt17-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.0 volume is missing after cleanup.' }
podman inspect --format '{{json .State}}' tos-rt17v12-init
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.2 initializer is missing after cleanup.' }
podman volume inspect tos-rt17v12-shared
if ($LASTEXITCODE -ne 0) { throw 'Protected v1.2 volume is missing after cleanup.' }

'===== V1.3 CLEANUP COMPLETE ====='
'RT17_V13_CLEANUP_COMPLETE'
```

If execution stops before all three v1.3 containers have been created, do not run the all-three cleanup block above. Preserve the partial v1.3 resource set and request a separately reviewed, explicitly scoped partial-cleanup procedure after evidence review.

If container removal fails, do not remove the volume until all v1.3 containers are confirmed absent. If volume removal fails, preserve the error and investigate only that named volume. Never touch v1.0 or v1.2 resources. Any discrepancy in the protected historical resources is a stop-and-report condition.

## 12. Interpretation and Risk Limits

- This is a Linux DAC behavior test on local rootless Podman 6.2.1 through WSL2 on ARM64.
- `65534:65534` is the observed unmapped-owner presentation in prior design probes; confirm it during formal execution rather than assume it.
- The initializer-first copy-up sequence addresses the first-workload ownership change observed in the v1.0 setup.
- The shared directory is intentionally world-writable (`1777`) so both workloads can create files. The sticky bit restricts removal/rename of another user's file; it does not prevent directory listing or filename discovery.
- File mode `0600` is expected to deny peer reads and writes. The sticky bit is expected to deny peer deletion and rename.
- The v1.3 Base64 helper is intended to avoid passing embedded shell quote characters through Windows PowerShell 5.1's native-command argument construction. The smoke check is an explicit run-time acceptance gate; the design is not considered validated merely because the helper is present in this document.
- This test does not evaluate `0700` per-agent directories, ACLs, host administrators, a compromised Podman service, kernel vulnerabilities, or every possible bypass path.
- No production workload, trading data, secrets, or real Agent process may be used.
- The v1.3 result cannot independently authorize production use or TOS Agent execution.

## 13. References

1. Microsoft PowerShell 5.1 `about_Parsing` — native-command argument handling, embedded quote handling, and stop-parsing token:  
   https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing?view=powershell-5.1
2. Microsoft PowerShell 5.1 `about_Quoting_Rules`:  
   https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_quoting_rules?view=powershell-5.1
3. Podman 6.2.0 `podman-run(1)` documentation — volume copy-up behavior, first-mount ownership adjustment, `--user`, and `--userns=auto`:  
   https://docs.podman.io/en/v6.2.0/markdown/podman-run.1.html
4. Podman 6.2.0 `podman-volume-inspect(1)` — volume UID/GID, mount count, and first-use state fields:  
   https://docs.podman.io/en/v6.2.0/markdown/podman-volume-inspect.1.html
5. Linux `user_namespaces(7)` — UID/GID mapping and namespace permission semantics:  
   https://man7.org/linux/man-pages/man7/user_namespaces.7.html
6. Linux `unlink(2)` — sticky-directory deletion restrictions and `EPERM`/`EACCES` behavior:  
   https://man7.org/linux/man-pages/man2/unlink.2.html
7. Linux `rename(2)` — sticky-directory rename restrictions and `EPERM`/`EACCES` behavior:  
   https://man7.org/linux/man-pages/man2/rename.2.html
8. Podman 6.2.0 `podman-inspect(1)` — inspect output used by read-only state/configuration checks:  
   https://docs.podman.io/en/v6.2.0/markdown/podman-inspect.1.html
9. Local runtime baseline: Podman 6.2.1, rootless Linux ARM64 server through `podman-machine-default` (WSL), verified in RT-17 v1.2 preflight evidence on 2026-11-29.
10. RT-17 v1.0 accepted plan:  
    https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.0_FINAL.md
11. RT-17 v1.1 accepted plan:  
    https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.1_FINAL.md
12. RT-17 v1.2 uploaded plan and failed initializer diagnostic evidence:  
    https://github.com/Sadeghsaadat7/T.OS-project-/blob/main/TOS_RT-17_Shared_Volume_DAC_Isolation_Test_Plan_v1.2_FINAL.md
13. RT-17 v1.1 design-probe evidence: execution records P1–P10 and scoped cleanup on 2026-11-28. These are design evidence only, not formal RT-17 results.

## 14. Document Control

| Field | Value |
|---|---|
| Document ID | `TOS-RT-17-SVDAI-TP-001` |
| Version | `1.3` |
| Status | FINAL — UPLOADED AND VERIFIED ON MAIN; USER ACCEPTANCE PENDING; EXECUTION NOT AUTHORIZED |
| Supersedes | v1.2 procedure for any future formal RT-17 run; v1.0, v1.1, and v1.2 remain historical records |
| Change Summary | Retains the shared-volume DAC objective and initializer-first copy-up design; records the v1.2 command-transport failure; protects v1.2 failed resources; reserves isolated v1.3 resource names; uses direct `sleep infinity` container commands and a UTF-8 Base64 shell-script helper; adds a transport smoke gate and expanded read-only historical-resource preflight |
| Plan Review |FINAL TECHNICAL REVIEW COMPLETED — USER ACCEPTANCE PENDING|
| GitHub Upload | UPLOADED — VERIFIED ON MAIN |
| GitHub Verification |PASS — EXACT FILE PRESENT ON MAIN; CONTENT AND BLOB SHA VERIFIED |
| Execution Authorization | NOT AUTHORIZED |
| Test Execution | NOT STARTED |
| Test Result | NOT ASSESSED |
| Production Authorization | NOT GRANTED |
| Next Stage | User reviews and accepts v1.3; after upload verification, formal execution requires separate explicit user authorization. |

**End of Document**
