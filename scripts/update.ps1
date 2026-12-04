# Pull the latest approved version from GitHub, then install.
$ErrorActionPreference = "Stop"
$py = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $py) { Write-Error "Python 3.9 or newer is required."; exit 1 }
& $py.Source (Join-Path $PSScriptRoot "workforce.py") update @args
exit $LASTEXITCODE
