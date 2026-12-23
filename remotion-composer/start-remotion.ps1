$ErrorActionPreference = "Stop"

$nodeExe = "I:\PESOS\PRISMA_MOTION\HERRAMIENTAS\NodeJS\22.23.5\node-v22.23.5-win-x64\node.exe"
$cliPath = Join-Path $PSScriptRoot "node_modules\@remotion\cli\remotion-cli.js"

if (-not (Test-Path -LiteralPath $nodeExe)) {
  throw "No encuentro Node.js portable en: $nodeExe"
}

if (-not (Test-Path -LiteralPath $cliPath)) {
  throw "No encuentro la CLI local de Remotion en: $cliPath. Ejecuta npm ci primero."
}

Push-Location $PSScriptRoot
try {
  & $nodeExe $cliPath studio --no-open
  if ($LASTEXITCODE -ne 0) {
    throw "Remotion Studio terminó con código $LASTEXITCODE."
  }
}
finally {
  Pop-Location
}
