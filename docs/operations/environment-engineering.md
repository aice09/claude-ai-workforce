# Environment engineering

The Environment Engineering and Developer Workstation Operations department has one agent, `environment-engineer`. It is the first specialist to look at a machine or a repository: it inspects, explains and recommends, and prepares the environment after approval, so that other agents start on a workstation that works.

## When it runs

```mermaid
flowchart TB
    S([Project start, unfamiliar repository,<br/>or an environment failure]) --> Q[Quick check<br/>CEO runs it: seconds]
    Q -->|nothing wrong| R1[Ready]
    Q -->|something wrong, or a new project| E[environment-engineer<br/>full assessment]
    E --> R{Readiness}
    R -->|Ready| R1
    R -->|Needs attention| I[Report: issues, causes,<br/>exact commands, risk]
    I --> O([Owner approves remediation])
    O --> P[environment-engineer prepares<br/>and validates]
    P --> R1
    R1 --> C[CEO continues:<br/>project initialization or the task]
```

The `environment-check` skill carries this procedure. Claude loads it when a project is started, an unfamiliar repository is opened, a dependency is missing, a build or run fails for environmental reasons, or a deployment environment is being prepared. You can also type `/environment-check` or `/environment-check full`.

Asking for it by hand, before a project (optional):

```text
CEO, before starting this project, ask the Environment Engineer to inspect
my workstation.

Identify missing dependencies, outdated tools, storage issues, cleanup
opportunities, and configuration problems.

Give me a report of what needs fixing. Do not delete anything or perform
destructive cleanup without approval.

Once the environment is ready, proceed with project initialization.
```

Checks are tiered so that ordinary work is not slowed down:

| Tier | Who | What | When |
|---|---|---|---|
| Quick | The CEO, directly | OS, shell, WSL or not, free disk and memory, versions of the tools this project names | Start of work in a repository; first sign of an environment error |
| Full | `environment-engineer` | The seven-step procedure below, with a written report | New project; quick check found a problem; the owner asks |
| Deep | `environment-engineer` | One area in depth: WSL storage, Docker, a toolchain | A specific failure |

## The seven steps

| Step | Output |
|---|---|
| A. Identify the environment | OS and version, shell and version, native Windows / WSL2 / Linux, working directory, CPU, memory, storage |
| B. Inspect project prerequisites | Requirements read from README, CONTRIBUTING, manifests, lock files, Dockerfiles, Compose files, CI workflows, tool-version files |
| C. Compare expected and actual | Dependency matrix, only for what the project needs |
| D. Identify issues | Critical / High / Medium / Low |
| E. Recommend remediation | Per issue: problem, cause, action, exact command and where it runs, expected result, risk, administrator rights, restart |
| F. Prepare the environment | After approval: installs, environment variables, virtual environments, directories, toolchains, connectivity, smoke tests |
| G. Report | `docs/operations/environment-assessment.md` in the project, and a short readiness status to the CEO |

Dependency matrix format:

| Component | Expected | Installed | Status |
|---|---|---|---|
| Git | any recent | 2.43.0 | ok |
| Python | 3.12 (`.python-version`) | 3.10.12 | too old |
| Docker | required by `compose.yaml` | not found | missing |

## Quick check

Linux or inside a WSL distribution:

```bash
uname -sr
grep -qi microsoft /proc/version && echo "WSL2: $WSL_DISTRO_NAME" || echo "not WSL"
echo "shell: $SHELL"
df -h . | tail -1
free -h | sed -n 2p
for t in git gh node python3 cargo go java docker kubectl helm; do
  command -v "$t" >/dev/null && echo "$t: $("$t" --version 2>&1 | head -1)" || echo "$t: not found"
done
```

Windows, in PowerShell (5.1 or 7):

```powershell
$PSVersionTable.PSVersion.ToString()
(Get-CimInstance Win32_OperatingSystem).Caption
Get-PSDrive -PSProvider FileSystem | Select-Object Name, @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}}, @{n='UsedGB';e={[math]::Round($_.Used/1GB,1)}}
foreach ($t in 'git','gh','node','python','cargo','go','java','docker','kubectl','helm','wsl') {
  $c = Get-Command $t -ErrorAction SilentlyContinue
  if ($c) { "{0}: {1}" -f $t, $c.Source } else { "{0}: not found" -f $t }
}
```

Both are read-only.

## What needs approval

| Action | Approval |
|---|---|
| Measuring, listing, reading configuration and manifests | None |
| Creating a project-local virtual environment or `node_modules` from a lock file, inside the project | Covered by an approved project task |
| Installing or upgrading a tool, changing PATH or a shell profile, anything needing administrator or `sudo` rights | Owner approves the specific command |
| Cleanup | By class: see [developer workstation cleanup](developer-workstation-cleanup.md) |
| Anything touching a virtual disk | Owner approves; see [WSL2 troubleshooting](wsl2-troubleshooting.md) |

Credentials are never read or printed. The agent reports that an SSH key or token exists and whether authentication works, not what it contains.

## Working with other departments

| With | For |
|---|---|
| CEO | Readiness status and blockers before project execution is authorized |
| `project-manager` | Setup work that must be scheduled before other tasks |
| `sre-engineer` | Runtime and infrastructure validation beyond the workstation |
| `platform-engineer`, `kubernetes-engineer` | Containers, kubectl, Helm and cluster access tooling |
| `security-architect` | Permissions, credential handling, host security |
| Language engineers | Toolchain versions and build problems specific to a language |
| `linux-systems-engineer` | Server-side host problems; the environment engineer owns the developer's machine |
| `technical-writer` | Keeping the project's setup guide in step with what was found |

## Model

The agent file declares `sonnet`, for troubleshooting and remediation. A plain inventory (steps A to C) is routine work and can run on `haiku`: the CEO asks for it when starting the agent. See [model selection](../models/model-selection.md).
