. "$PSScriptRoot\Common.ps1"
$Log = Join-Path $Root 'oled-diagnostic.log'
$Result = Join-Path $Root 'OLED-DIAGNOSTIC-STATUS.json'
Set-Content -LiteralPath $Log -Value "OLED startup capture $(Get-Date -Format o)"
function Note([string]$Text) { Write-Host $Text; Add-Content -LiteralPath $Log -Value $Text }
$Json = & $Cli --config-file $Config board list --format json
if ($LASTEXITCODE -ne 0) { throw 'Could not list USB ports.' }
$Inventory = ($Json -join "`n") | ConvertFrom-Json
$Esp = @($Inventory.detected_ports | Where-Object { $_.port.properties.vid -ieq '0x303A' })
if ($Esp.Count -ne 1) { throw 'Connect only the Sesame S2 Mini USB board, then retry.' }
$PortName = $Esp[0].port.address
if ($Esp[0].port.properties.pid -ieq '0x0002') {
    Note 'Board is in ROM download mode. Release BOOT and press RESET before retrying this diagnostic.'
    @{status='BOOTLOADER_MODE';port=$PortName} | ConvertTo-Json | Set-Content $Result
    exit 1
}
Note "Detected running S2 Mini on $PortName. Battery stays disconnected."
Note 'Opening serial capture. Close Arduino Serial Monitor or other serial windows first.'
$Serial = $null
$Prompted = $false
$Data = ''
$Started = Get-Date
$FirstData = $null
try {
    while (((Get-Date)-$Started).TotalSeconds -lt 60) {
        if (!$Serial -or !$Serial.IsOpen) {
            if ($Serial) { $Serial.Dispose(); $Serial=$null }
            if ($PortName -notin [System.IO.Ports.SerialPort]::GetPortNames()) { Start-Sleep -Milliseconds 300; continue }
            $Serial = [System.IO.Ports.SerialPort]::new($PortName,115200)
            $Serial.DtrEnable=$true
            $Serial.RtsEnable=$false
            $Serial.ReadTimeout=500
            try { $Serial.Open() } catch { Start-Sleep -Milliseconds 300; continue }
            if (!$Prompted) {
                Note 'CAPTURE READY: BOOT/0 ko chhor kar RST/RESET ab ek baar dabayen. Window khuli rakhein.'
                $Prompted=$true
            }
        }
        try {
            $Chunk=$Serial.ReadExisting()
            if ($Chunk) {
                Write-Host -NoNewline $Chunk
                Add-Content -LiteralPath $Log -Value $Chunk -NoNewline
                $Data += $Chunk
                if (!$FirstData) { $FirstData=Get-Date }
            }
        } catch {
            $Serial.Dispose();$Serial=$null
        }
        if ($Data -match 'No OLED detected|OLED allocation failed|Check screen visually' -and $FirstData -and ((Get-Date)-$FirstData).TotalSeconds -gt 3) { break }
        Start-Sleep -Milliseconds 100
    }
} finally {
    if ($Serial) { if ($Serial.IsOpen) { $Serial.Close() }; $Serial.Dispose() }
}
$Outcome='NO_STARTUP_DATA'
if ($Data -match 'No OLED detected') { $Outcome='I2C_NO_OLED_ACK' }
elseif ($Data -match 'OLED allocation failed') { $Outcome='OLED_MEMORY_ALLOCATION_FAILED' }
elseif ($Data -match 'Check screen visually') { $Outcome='OLED_TEST_SENT_VISUAL_CHECK_NEEDED' }
elseif ($Data -match 'I2C device at') { $Outcome='I2C_DEVICE_DETECTED' }
elseif ($Data) { $Outcome='STARTUP_DATA_CAPTURED' }
@{status=$Outcome;port=$PortName;capturedCharacters=$Data.Length;timestamp=(Get-Date -Format o);log=$Log} | ConvertTo-Json | Set-Content -LiteralPath $Result
Note "`nResult: $Outcome. Saved oled-diagnostic.log."
