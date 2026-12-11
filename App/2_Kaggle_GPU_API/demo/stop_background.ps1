$ErrorActionPreference = 'Stop'
$projectPath = Split-Path -Parent $PSScriptRoot
$statePath = Join-Path $projectPath '.cache\demo-server.json'
if (-not (Test-Path -LiteralPath $statePath)) {
    Write-Host 'Khong co demo chay nen. Neu dang chay trong terminal, bam Ctrl+C.'
    exit 0
}
$state = Get-Content -LiteralPath $statePath -Raw | ConvertFrom-Json
$demoProcess = Get-CimInstance Win32_Process -Filter "ProcessId = $([int]$state.pid)"
if (-not $demoProcess) { Write-Host 'Demo da dung.'; exit 0 }
if ($demoProcess.CommandLine -notlike '*-m demo.run --port 8765*' -or
    $demoProcess.CreationDate.ToUniversalTime().ToString('o') -ne $state.created) {
    Write-Host 'PID khong con thuoc demo da khoi dong; khong dung tien trinh nay.'
    exit 1
}
Stop-Process -Id $demoProcess.ProcessId
Write-Host 'Da dung demo chay nen.'
