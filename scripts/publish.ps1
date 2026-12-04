# Copy local edits into a new branch of this repository for review. Never commits or pushes.
$ErrorActionPreference = "Stop"
$py = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $py) { Write-Error "Python 3.9 or newer is required."; exit 1 }
& $py.Source (Join-Path $PSScriptRoot "workforce.py") publish @args
exit $LASTEXITCODE
