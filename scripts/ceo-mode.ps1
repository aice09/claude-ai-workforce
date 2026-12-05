# Show or switch the lazy-carl CEO mode from your own terminal (an owner action, outside Claude Code).
#   ./scripts/ceo-mode.ps1 status | supervised | independent [--scope user|project]
$ErrorActionPreference = "Stop"
$py = Get-Command python3, python, py -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $py) { Write-Error "Python 3.9 or newer is required."; exit 1 }
$policy = Join-Path (Split-Path $PSScriptRoot -Parent) "hooks/lazy_carl_policy.py"
$mode = if ($args.Count) { $args[0] } else { "status" }
$rest = @($args | Select-Object -Skip 1)
if ($mode -eq "status") { & $py.Source $policy status @rest }
elseif ($mode -in "supervised", "independent") { & $py.Source $policy set-mode $mode @rest }
else { Write-Error "usage: ceo-mode.ps1 status | supervised | independent [--scope user|project]"; exit 2 }
exit $LASTEXITCODE
