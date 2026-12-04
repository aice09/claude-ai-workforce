# Developer workstation cleanup

Rule one: old or large does not mean safe to delete. `environment-engineer` measures first, classifies every proposed action, and acts only within the class it is allowed.

## Classes

| Class | Meaning | Who decides |
|---|---|---|
| 1. Safe inspection | Measuring and listing; changes nothing | The agent, freely |
| 2. Low-risk cleanup | Download caches that are refilled on demand; cost is a slower next build | The agent, when the task asks for cleanup; otherwise it proposes |
| 3. Cleanup requiring approval | Things that take real time to rebuild, or that someone may still want | The owner, per item, shown with its size |
| 4. Destructive | Data that cannot be rebuilt | The owner, explicitly, for that exact action |

Never deleted automatically, and never included in a cleanup command: user data, repositories, databases, Docker volumes, WSL distributions, virtual disks, Kubernetes persistent volumes.

## Class 1: inspection

Linux or inside WSL:

```bash
df -h
du -xh --max-depth=1 "$HOME" 2>/dev/null | sort -h | tail -15
du -sh "$HOME/.cache" "$HOME/.npm" "$HOME/.cargo/registry" 2>/dev/null
find "$HOME" -maxdepth 4 -type d \( -name target -o -name node_modules -o -name .venv \) -prune -exec du -sh {} + 2>/dev/null | sort -h | tail -20
docker system df
pip cache info
```

Windows PowerShell:

```powershell
Get-PSDrive -PSProvider FileSystem |
  Select-Object Name, @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}}, @{n='UsedGB';e={[math]::Round($_.Used/1GB,1)}}

Get-ChildItem $env:TEMP -Recurse -File -ErrorAction SilentlyContinue |
  Measure-Object Length -Sum |
  ForEach-Object { '{0:N1} GB in TEMP' -f ($_.Sum / 1GB) }

Get-ChildItem $env:USERPROFILE -Directory -Force -ErrorAction SilentlyContinue |
  ForEach-Object {
    $size = (Get-ChildItem $_.FullName -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
    [pscustomobject]@{ Folder = $_.Name; GB = [math]::Round($size / 1GB, 1) }
  } | Sort-Object GB -Descending | Select-Object -First 15
```

## Class 2: low-risk cleanup

Each of these removes only data the tool downloads again when needed.

```bash
pip cache purge
npm cache clean --force
go clean -cache
docker builder prune
sudo apt-get clean
```

`docker builder prune` removes build cache only, and asks for confirmation. `sudo apt-get clean` needs administrator rights, so it is proposed, not run unasked.

## Class 3: approval required

Proposed one by one with the measured size and what it costs to get back.

| Item | Command (after approval) | Cost |
|---|---|---|
| Cargo build output of one project | `cargo clean` in that project | Full rebuild, which can be long and memory-heavy |
| `node_modules` of one project | remove the directory in that project | `npm ci` again |
| Unused Docker images | `docker image prune -a` | Images are pulled or rebuilt; anything not pushed is lost |
| Stopped containers | `docker container prune` | Their writable layers are lost |
| Old journal logs | `sudo journalctl --vacuum-time=14d` | Older logs are gone |
| Windows temporary files | remove files in `$env:TEMP` older than a chosen age | An installer in progress may break |
| WSL disk file compaction | See [WSL2 troubleshooting](wsl2-troubleshooting.md) | WSL is stopped while it runs |

A build directory that belongs to another running session or agent is not cleaned without asking that owner.

## Class 4: destructive

Only with the owner's explicit authorization for the exact action, after confirming a backup:

- `docker volume rm`, `docker volume prune`, `docker system prune --volumes`
- dropping or deleting a database or its data directory
- deleting a repository or a directory with uncommitted or unpushed work
- `wsl --unregister`, deleting or replacing a `.vhdx`
- DiskPart `clean`, `format`, `delete partition`
- deleting Kubernetes persistent volumes or claims

`docker system prune` without `--volumes` is class 3. With `--volumes` it is class 4.

## Reporting

Cleanup recommendations appear in the environment report as a table: item, size, class, command, what is lost, and whether administrator rights are needed. Nothing in class 3 or 4 is run from a recommendation; it needs the owner's reply.
