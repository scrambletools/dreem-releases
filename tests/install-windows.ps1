param([switch]$Signed)
$ErrorActionPreference = 'Stop'

$log = Join-Path $env:RUNNER_TEMP 'test.log'
New-Item $log -Force | Out-Null

function Invoke-Program([string]$Path, [string[]]$Arguments) {
    # dreem.exe is a windowed program, which & wouldn't wait for.
    $out = Join-Path $env:RUNNER_TEMP 'program.out'
    $err = Join-Path $env:RUNNER_TEMP 'program.err'
    $quoted = $Arguments | ForEach-Object { "`"$_`"" }
    $run = Start-Process $Path -ArgumentList $quoted -Wait -PassThru -RedirectStandardOutput $out -RedirectStandardError $err
    Get-Content $out, $err | Add-Content $log
    if ($run.ExitCode -ne 0) { throw "$(Split-Path $Path -Leaf) $($Arguments[0]) failed with $($run.ExitCode)" }
}

try {
    $msi = @(Get-ChildItem packages\dreem-*.msi)
    if ($msi.Count -ne 1) { throw "$($msi.Count) installers, not one" }
    $msi = $msi[0].FullName
    $installLog = Join-Path $env:RUNNER_TEMP 'install.log'
    $install = Start-Process msiexec.exe -ArgumentList "/i `"$msi`" /qn /l*v `"$installLog`"" -Wait -PassThru
    if ($install.ExitCode -ne 0) {
        Get-Content $installLog -Tail 60 | Add-Content $log
        throw "msiexec /i failed with $($install.ExitCode)"
    }
    Write-Host 'installed'

    $folder = Join-Path $env:ProgramFiles 'dreem'
    $shortcut = Join-Path $env:ProgramData 'Microsoft\Windows\Start Menu\Programs\dreem.lnk'
    $dreem = Join-Path $folder 'bin\dreem.exe'
    $mcp = Join-Path $folder 'bin\dreem-mcp.exe'
    $license = Join-Path $folder 'share\licenses\dreem\LICENSE'
    foreach ($path in $dreem, $mcp, $license, $shortcut) {
        if (-not (Test-Path $path) -or (Get-Item $path).Length -eq 0) { throw "missing $path" }
    }
    if ($Signed) {
        foreach ($file in $msi, $dreem, $mcp) {
            $status = (Get-AuthenticodeSignature $file).Status
            if ($status -ne 'Valid') { throw "the signature of $(Split-Path $file -Leaf) is $status" }
        }
        Write-Host 'signatures are valid'
    }

    Invoke-Program $dreem '--check-data', (Join-Path $folder 'share\dreem')
    Invoke-Program $mcp '--help'
    $env:APPDATA = (New-Item -ItemType Directory -Force (Join-Path $env:RUNNER_TEMP 'user')).FullName
    $env:LOCALAPPDATA = (New-Item -ItemType Directory -Force (Join-Path $env:RUNNER_TEMP 'user-local')).FullName
    Invoke-Program $dreem '--install-blender-extension'

    $out = Join-Path $env:RUNNER_TEMP 'dreem.out'
    $err = Join-Path $env:RUNNER_TEMP 'dreem.err'
    $run = Start-Process $dreem -PassThru -RedirectStandardOutput $out -RedirectStandardError $err
    Start-Sleep -Seconds 20
    $stopped = $run.HasExited
    if (-not $stopped) {
        Stop-Process -Id $run.Id
        $run.WaitForExit()
    }
    Get-Content $out, $err | Add-Content $log
    if ($stopped) { throw "dreem stopped within 20 s, with $($run.ExitCode)" }
    Write-Host 'started and ran for 20 s'

    $remove = Start-Process msiexec.exe -ArgumentList "/x `"$msi`" /qn" -Wait -PassThru
    if ($remove.ExitCode -ne 0) { throw "msiexec /x failed with $($remove.ExitCode)" }
    if (Test-Path $folder) { throw 'removing left the program folder behind' }
    if (Test-Path $shortcut) { throw 'removing left the shortcut behind' }
    Write-Host 'removed'
    Add-Content $log "passed on $((Get-CimInstance Win32_OperatingSystem).Caption)"
} catch {
    Add-Content $log "failed: $_"
    Write-Host "::error::$_"
    exit 1
}
