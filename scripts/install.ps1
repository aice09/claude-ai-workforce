# Install the workforce into ~/.claude (backs up first; asks before overwriting local changes).
$ErrorActionPreference = "Stop"
$py = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $py) { Write-Error "Python 3.9 or newer is required."; exit 1 }
& $py.Source (Join-Path $PSScriptRoot "workforce.py") install @args
exit $LASTEXITCODE
