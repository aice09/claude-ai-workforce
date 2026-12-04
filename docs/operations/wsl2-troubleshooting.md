---
description: "WSL2 disk troubleshooting: compacting an ext4.vhdx, sparse VHDX, and fixing ERROR_SHARING_VIOLATION on wsl --manage."
---

# WSL2 troubleshooting

How `environment-engineer` handles WSL2 storage problems. Command options change between WSL versions: check `wsl --version` and `wsl --help` on the machine, and the current Microsoft documentation, before relying on any `wsl --manage` example here.

## Where each command runs

| Context | Examples | Runs in |
|---|---|---|
| WSL management | `wsl --list --verbose`, `wsl --shutdown`, `wsl --manage` | Windows (PowerShell or Command Prompt), never inside the distribution |
| PowerShell | `Get-ChildItem`, `Get-DiskImage` | Windows PowerShell 5.1 or PowerShell 7 |
| DiskPart | `select vdisk`, `attach vdisk`, `compact vdisk`, `detach vdisk` | Inside `diskpart`, started from an elevated prompt |
| Linux | `df`, `du`, `fstrim` | Inside the named distribution |

A DiskPart command typed into PowerShell fails, and so does a Linux command typed into PowerShell. Every instruction names its context. Windows PowerShell 5.1 has no `&&`; use separate lines.

## Two sizes

A WSL2 distribution lives in a virtual disk file, usually `ext4.vhdx`.

- **Maximum size**: how large the virtual disk may grow. Linux reports it as the size of the root filesystem.
- **Physical size**: how much space the `.vhdx` file takes on the Windows drive.

The file grows as Linux writes data and does not shrink when data is deleted. Reclaiming Windows disk space therefore takes two things: freeing space inside Linux, then compacting the file (or using a sparse VHDX, which releases space automatically).

## Procedure

1. **List distributions.**

    ```powershell
    wsl --list --verbose
    wsl --version
    ```

2. **Find where each distribution is installed and how large its disk file is.**

    ```powershell
    Get-ChildItem HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss |
      ForEach-Object { Get-ItemProperty $_.PSPath } |
      Select-Object DistributionName, BasePath

    $vhdx = 'D:\WSL\Ubuntu\ext4.vhdx'
    '{0:N1} GB' -f ((Get-Item $vhdx).Length / 1GB)
    ```

3. **Check free space on the Windows drive that holds it.**

    ```powershell
    Get-PSDrive -PSProvider FileSystem |
      Select-Object Name, @{n='FreeGB';e={[math]::Round($_.Free/1GB,1)}}
    ```

4. **See what uses space inside Linux** (inside the distribution).

    ```bash
    df -h /
    sudo du -xh --max-depth=1 / 2>/dev/null | sort -h | tail -15
    ```

5. **Free space inside Linux** following [developer workstation cleanup](developer-workstation-cleanup.md), then trim so that freed blocks are marked unused:

    ```bash
    sudo fstrim -av
    ```

6. **Stop WSL and confirm it stopped.**

    ```powershell
    wsl --shutdown
    wsl --list --running
    ```

7. **Confirm nothing holds the disk file** (see "Finding what holds the file" below). Do this before compaction and before any `wsl --manage` operation.

8. **Compact.** This needs an elevated prompt and the owner's approval. In DiskPart:

    ```text
    select vdisk file="D:\WSL\Ubuntu\ext4.vhdx"
    attach vdisk readonly
    compact vdisk
    detach vdisk
    exit
    ```

    `detach vdisk` is not optional. A disk left attached stays locked.

9. **Validate.** Compare the file size with step 2, start the distribution, and check that it works.

    ```powershell
    '{0:N1} GB' -f ((Get-Item $vhdx).Length / 1GB)
    wsl -d Ubuntu -- df -h /
    ```

## Different operations, often confused

| Operation | What it does | Shrinks the file? |
|---|---|---|
| Linux filesystem cleanup | Frees space inside the distribution | No |
| `fstrim` | Tells the virtual disk which blocks are free | Not by itself; it makes compaction effective |
| `wsl --shutdown` | Stops the WSL virtual machine and all distributions | No |
| VHDX compaction (`compact vdisk`, or `Optimize-VHD` where the Hyper-V module is installed) | Rewrites the file without the free blocks | Yes, once |
| Sparse VHDX (`wsl --manage <distribution> --set-sparse true`) | Lets Windows release free blocks continuously | Yes, ongoing |
| Attach and detach | Mounts or unmounts the disk file in Windows | No; a forgotten attach blocks everything else |

Success of one says nothing about another. A compaction that succeeded does not show that a sparse conversion succeeded.

## Finding what holds the file

`ERROR_SHARING_VIOLATION` means another process has the file open. Repeating the command will not help, and neither will `--allow-unsafe`: that option overrides WSL's safety check on sparse disks, it does not break a file lock.

Check, in this order:

1. **Is the disk still attached?** The most common cause after a manual compaction is an `attach vdisk` that was never followed by `detach vdisk`, or a DiskPart window that is still open.

    ```powershell
    Get-DiskImage -ImagePath 'D:\WSL\Ubuntu\ext4.vhdx' | Select-Object ImagePath, Attached
    ```

    If `Attached` is `True`, detach it (elevated; approval required), then close any open DiskPart window:

    ```powershell
    Dismount-DiskImage -ImagePath 'D:\WSL\Ubuntu\ext4.vhdx'
    ```

2. **Is WSL really stopped?**

    ```powershell
    wsl --list --running
    Get-Process -Name vmmem*, vmwp -ErrorAction SilentlyContinue | Select-Object Name, Id
    ```

3. **Is Docker Desktop running?** It uses WSL and can restart it. Quit Docker Desktop from its tray icon, then run `wsl --shutdown` again.

4. **Is another program reading the file?** Explorer with the folder open, backup or sync software, antivirus scanning a large file. Close or pause it.

5. **Still locked?** Identify the holder instead of guessing: Resource Monitor → CPU → Associated Handles → search for `ext4.vhdx`, or Sysinternals `handle.exe ext4.vhdx` from an elevated prompt.

6. **Last resort before a reboot:** restarting the WSL service stops every distribution and needs administrator rights and the owner's approval. A reboot clears any remaining handle.

Only when the file is free, retry the operation that failed.

## Reference case

Environment: Windows PowerShell, WSL2, Ubuntu, disk file at `D:\WSL\Ubuntu\ext4.vhdx`.

| Observed | How to read it |
|---|---|
| A PowerShell command failed with an unmatched closing parenthesis | A syntax error in that command. Separate from everything below; fix the command and move on. |
| DiskPart attached the disk read-only and compacted it | Compaction worked. It says nothing about sparse mode. |
| `wsl --manage Ubuntu --set-sparse true` returned `ERROR_SHARING_VIOLATION` | Something still has the file open. |
| The error persisted after `wsl --shutdown` | The holder is not the running distribution. After a DiskPart session, first suspect the disk is still attached. |
| The same failure with `--allow-unsafe` | Expected: that option is not about file locks. |

Recovery sequence:

1. Stop repeating `--set-sparse`.
2. Run the `Get-DiskImage` check. If attached, detach and close DiskPart.
3. Quit Docker Desktop if it is running; `wsl --shutdown`; confirm with `wsl --list --running`.
4. If still locked, find the holder with Resource Monitor or `handle.exe`.
5. Check `wsl --version` against the current documentation for sparse disk support and its warnings before retrying. Sparse mode is optional: the disk has already been compacted, so leaving it non-sparse and compacting again when needed is a valid outcome.
6. Start the distribution and verify it works.

## Never, as part of cleanup

- DiskPart `clean`, `format`, `delete partition`, `delete vdisk`.
- `wsl --unregister`, which deletes the distribution and its data.
- Deleting, moving or renaming a `.vhdx` file to "fix" a lock.
- Any of these without a verified backup and the owner's explicit authorization for that exact action.
