$ErrorActionPreference = 'Stop'

$projectRoot = Split-Path -Parent $PSScriptRoot
$comfyRoot = Join-Path $projectRoot 'ComfyUI_windows_portable'
$python = Join-Path $comfyRoot 'python_embeded\python.exe'

if (-not (Test-Path -LiteralPath $python)) {
  throw "No encuentro el Python portable de ComfyUI: $python"
}

# Custom nodes may print Unicode status messages. Keep Windows' default CP1252
# console encoding from terminating ComfyUI's prompt worker during error logs.
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

Push-Location $comfyRoot
try {
  & $python -s 'ComfyUI\main.py' --windows-standalone-build
  exit $LASTEXITCODE
}
finally {
  Pop-Location
}
