. "$PSScriptRoot\Common.ps1"
# Optional clean full installation for all ESP32 targets. Large download.
$Config = Join-Path $Root 'arduino-cli-full.yaml'
$FullRoot = ($Root -replace '\\','/') + '/toolchain-full'
@"
board_manager:
  additional_urls:
    - https://espressif.github.io/arduino-esp32/package_esp32_index.json
directories:
  data: $FullRoot/data
  downloads: $FullRoot/downloads
  user: $FullRoot/user
network:
  connection_timeout: 300s
"@ | Set-Content -LiteralPath $Config -Encoding UTF8
Run-Cli core update-index
Run-Cli core install esp32:esp32@3.0.7
Run-Cli lib install 'ESP32Servo@3.0.9' 'Adafruit SSD1306@2.5.13' 'Adafruit GFX Library@1.11.11' 'Adafruit BusIO@1.17.0'
Copy-Item -LiteralPath $Config -Destination (Join-Path $Root 'arduino-cli.yaml') -Force
Write-Host 'Full toolchain installed. Future builds will use this configuration.'
