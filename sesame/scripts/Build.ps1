. "$PSScriptRoot\Common.ps1"
$Status = Join-Path $Root 'BUILD-STATUS.txt'
Set-Content -LiteralPath $Status -Value 'BUILD IN PROGRESS - not yet verified'
Start-Transcript -Path (Join-Path $Root 'build.log') -Force | Out-Null
try {
    Write-Host 'SESAME - building 3 sketches. No hardware will be flashed.' -ForegroundColor Cyan
    Write-Host 'First build may take several minutes. Keep this window open.'
    $Step = 0
    foreach ($Sketch in @('sesame-hardware-check','sesame-motor-tester','sesame-firmware-main')) {
        $Step++
        Write-Host "[$Step/3] Compiling $Sketch ..." -ForegroundColor Yellow
        $Out = Join-Path $Root "artifacts\$Sketch"
        New-Item -ItemType Directory -Path $Out -Force | Out-Null
        Run-Cli compile --verbose --jobs 2 --fqbn $Fqbn --warnings default --build-path (Join-Path $Root "toolchain\build\$Sketch") --output-dir $Out (Join-Path $Root "firmware\$Sketch")
        if (!(Test-Path (Join-Path $Out "$Sketch.ino.bin"))) { throw "Missing output binary: $Sketch" }
    }
    Get-ChildItem (Join-Path $Root 'artifacts') -Recurse -Filter '*.bin' | Get-FileHash -Algorithm SHA256 | Format-Table -AutoSize
    Set-Content -LiteralPath $Status -Value "PASS: all three sketches compiled for LOLIN S2 Mini with USB CDC enabled. $(Get-Date -Format o). Hardware not flashed or physically tested."
    Write-Host 'All three S2 Mini sketches compiled successfully.'
} catch {
    Set-Content -LiteralPath $Status -Value ("BUILD FAILED: " + $_.Exception.Message + '. See build.log.')
    throw
} finally { Stop-Transcript | Out-Null }
