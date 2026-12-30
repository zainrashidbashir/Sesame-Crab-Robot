$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Cli = Join-Path $Root 'tools\arduino-cli\arduino-cli.exe'
$Config = Join-Path $Root 'arduino-cli.yaml'
$TaskTemp = Join-Path $Root 'toolchain\tmp'
New-Item -ItemType Directory -Path $TaskTemp -Force | Out-Null
$env:TEMP = $TaskTemp
$env:TMP = $TaskTemp
$Fqbn = 'esp32:esp32:lolin_s2_mini:CDCOnBoot=default'
function Run-Cli {
    & $Cli --config-file $Config @args
    if ($LASTEXITCODE -ne 0) { throw "Arduino CLI failed (exit $LASTEXITCODE)." }
}
