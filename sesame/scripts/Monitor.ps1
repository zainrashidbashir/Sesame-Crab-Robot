param([string]$Port)
. "$PSScriptRoot\Common.ps1"
if (!$Port) { Run-Cli board list; $Port = Read-Host 'COM port (example COM5)' }
if ($Port -notmatch '^COM[0-9]+$') { throw 'Valid COM port required.' }
Run-Cli monitor --port $Port --config baudrate=115200
