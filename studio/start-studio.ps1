$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$python = 'C:\PRISMA_MOTION\ComfyUI_windows_portable\python_embeded\python.exe'
$port = 4173

if (-not (Test-Path -LiteralPath $python)) {
  throw "No encuentro Python portable en: $python"
}

$listener = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue
if (-not $listener) {
  Start-Process -FilePath $python -ArgumentList @((Join-Path $root 'server.py')) -WorkingDirectory $root -WindowStyle Hidden
  Start-Sleep -Seconds 1
}

Start-Process 'http://127.0.0.1:4173/'
