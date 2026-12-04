# Versioning and releases

Semantic versioning. The current version is in `VERSION`; the installer records which version is installed locally.

| Part | Bump when | Examples |
|---|---|---|
| MAJOR | A change breaks an existing setup | An agent renamed or removed; an approval gate or the lifecycle changed; installer behavior or local paths changed |
| MINOR | Something is added | A new agent, department, skill, command or template |
| PATCH | A fix | Wording, documentation, a corrected rule, a script bug |

## Releasing

1. Update `VERSION` and add a `## [x.y.z] - date` section to `CHANGELOG.md` (validation checks they agree). For a MAJOR version include **Migration** notes.
2. Open a pull request; CI must pass; merge to `main`.
3. Tag and publish:

```bash
git switch main && git pull --ff-only
git tag -a vX.Y.Z -m "vX.Y.Z"
git push origin vX.Y.Z
gh release create vX.Y.Z --title "vX.Y.Z" --notes-file <(sed -n '/^## \[X.Y.Z\]/,/^## \[/p' CHANGELOG.md | sed '$d')
```

4. Install it locally when ready: `./scripts/update.sh`.

## Rollback

Local, to the state before the last install:

```bash
ls ~/.claude/backups/                       # every install writes one first
./scripts/restore.sh ~/.claude/backups/workforce-<time>.tgz
```

Local, to an earlier released version:

```bash
git switch --detach vX.Y.Z
./scripts/install.sh
git switch main
```

Repository: revert the merge commit with a pull request and release a new PATCH version. Tags are not moved or deleted.

## Migration instructions

Written per MAJOR release in `CHANGELOG.md`. The usual cases: an agent that was renamed or removed stays on disk as an orphan (shown by `scripts/status.sh`) until you delete it; a local path that moved is listed with its old and new location.
