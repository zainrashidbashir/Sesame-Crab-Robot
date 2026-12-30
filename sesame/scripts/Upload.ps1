param(
    [ValidateSet('sesame-firmware-main','sesame-motor-tester','sesame-hardware-check')]
    [string]$Sketch = 'sesame-firmware-main',
    [string]$Port
)
. "$PSScriptRoot\Common.ps1"
$PortJson = & $Cli --config-file $Config board list --format json
if ($LASTEXITCODE -ne 0) { throw 'Could not enumerate serial ports.' }
$Inventory = ($PortJson -join "`n") | ConvertFrom-Json
$Entries = @($Inventory.detected_ports)
$EspEntries = @($Entries | Where-Object { $_.port.properties.vid -ieq '0x303A' })
$AllPorts = @($Entries | ForEach-Object { $_.port.address })
if (!$Port -or $Port -notin $AllPorts) {
    if ($EspEntries.Count -eq 1) {
        $Port = $EspEntries[0].port.address
        Write-Host "Automatically selected Espressif USB board: $Port" -ForegroundColor Cyan
    } elseif (!$Port) {
        Run-Cli board list
        $Port = Read-Host 'S2 Mini ka CURRENT COM port enter karein'
    } else { throw "Requested port $Port is absent. Available: $($AllPorts -join ', ')" }
}
if ($Port -notmatch '^COM[0-9]+$' -or $Port -notin $AllPorts) { throw 'Select a currently detected COM port.' }
$InputDir = Join-Path $Root "artifacts\$Sketch"
$Esptool = Join-Path $Root 'toolchain\data\packages\esp32\tools\esptool_py\4.6\esptool.exe'
$BootApp = Join-Path $Root 'toolchain\data\packages\esp32\hardware\esp32\3.0.7\tools\partitions\boot_app0.bin'
$Pairs = @(
    '0x1000', (Join-Path $InputDir "$Sketch.ino.bootloader.bin"),
    '0x8000', (Join-Path $InputDir "$Sketch.ino.partitions.bin"),
    '0xe000', $BootApp,
    '0x10000', (Join-Path $InputDir "$Sketch.ino.bin")
)
foreach ($RequiredFile in @($Esptool, $Pairs[1], $Pairs[3], $Pairs[5], $Pairs[7])) {
    if (!(Test-Path -LiteralPath $RequiredFile)) { throw "Required upload file missing: $RequiredFile" }
}
$Before = 'default_reset'
$SelectedEntry = @($Entries | Where-Object { $_.port.address -eq $Port })[0]
if ($SelectedEntry.port.properties.vid -ieq '0x303A' -and $SelectedEntry.port.properties.pid -ieq '0x0002') {
    $Before = 'no_reset' # ESP32-S2 ROM USB download mode is already active.
}
Write-Host 'Battery OFF. Buck +5V-to-ESP32 VBUS jumper disconnected. Servo power OFF.'
Write-Host "Flashing $Sketch on $Port; built-in read-back MD5 checks required for all four regions."
# In esptool 4.6 no_reset exits the stub via soft_reset(True), which can
# disconnect S2 USB. no_reset_stub avoids this final USB reset entirely.
$FlashArgs = @('--chip','esp32s2','--port',$Port,'--baud','115200',
    '--before',$Before,'--after','no_reset_stub',
    'write_flash','-z','--flash_mode','keep','--flash_freq','keep','--flash_size','keep') + $Pairs
$Log = Join-Path $Root 'upload-last.log'
$Status = Join-Path $Root 'UPLOAD-STATUS.json'
Set-Content -LiteralPath $Log -Value "$(Get-Date -Format o) | $Sketch | $Port | $Before | no_reset_stub"
@{status='IN_PROGRESS';sketch=$Sketch;port=$Port} | ConvertTo-Json | Set-Content -LiteralPath $Status
$HashChecks = 0
$OldPreference = $ErrorActionPreference
try {
    $ErrorActionPreference = 'Continue'
    & $Esptool @FlashArgs 2>&1 | ForEach-Object {
        $Line = $_.ToString()
        Write-Host $Line
        Add-Content -LiteralPath $Log -Value $Line
        if ($Line -match 'Hash of data verified') { $HashChecks++ }
    }
    $FlashExit = $LASTEXITCODE
} finally { $ErrorActionPreference = $OldPreference }
if ($FlashExit -ne 0 -or $HashChecks -ne 4) {
    @{status='FAILED';sketch=$Sketch;port=$Port;exitCode=$FlashExit;verifiedRegions=$HashChecks;log=$Log} | ConvertTo-Json | Set-Content -LiteralPath $Status
    throw "Flash not verified. Exit=$FlashExit, verified regions=$HashChecks/4. See upload-last.log."
}
@{status='PASS_FLASH_VERIFY';sketch=$Sketch;port=$Port;exitCode=$FlashExit;verifiedRegions=$HashChecks;manualResetRequired=$true;timestamp=(Get-Date -Format o)} | ConvertTo-Json | Set-Content -LiteralPath $Status
Write-Host 'PASS: all four flash regions written and verified.' -ForegroundColor Green
Write-Host 'Release BOOT/0, then press RST/RESET once to run the app. Runtime COM port may change.' -ForegroundColor Yellow
