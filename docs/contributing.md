# Contributing and governance

Every change goes through a branch and a pull request, and CI must pass before it is merged to `main`. A repository ruleset enforces this: direct pushes to `main` are rejected, and the `validate`, `windows-install` and `build` checks are required. Run the same checks locally first:

```bash
./scripts/validate.sh
python3 -m unittest discover -s tests
```

## Add a new agent

1. Check [the agent matrix](workforce/agent-matrix.md): if an agent already owns that responsibility, extend it instead.
2. Create `agents/<department>/<name>.md`. The name is lowercase words joined by hyphens and equals the filename.
3. Frontmatter: `name`, `description` (one sentence, 20–200 characters, quoted if it contains a colon), `model` (`opus`, `sonnet`, `haiku`, `fable`, `inherit` or a full model ID), `tools` (the minimum), `color`.
4. Body sections: `## Responsibilities`, `## Scope` (use for / hand off), `## Operating rules`, `## Response format`.
5. Add it to the agent matrix and, if it leads or joins a department, to [engineering teams](workforce/engineering-teams.md).
6. Run `python3 scripts/workforce.py catalog`, then validate.
7. `CHANGELOG.md`: a MINOR version.

## Modify an existing agent

Edit the file, keep its name, validate. Widening an agent's tools or changing its model is called out in the pull request description. Renaming or removing an agent is a MAJOR version: add migration notes to `CHANGELOG.md`, because the installer leaves the old file in place as an orphan.

## Create a new department

1. Add the folder under `agents/` and its name to `GROUPS` in `scripts/workforce.py`.
2. Name a lead and an escalation path in [engineering teams](workforce/engineering-teams.md) and add it to the chart in [organizational structure](workforce/organizational-structure.md).
3. Add a section to the agent matrix. A department with its own standards gets its own page, as [ServiceNow](workforce/servicenow.md) has.
4. MINOR version.

## Add a skill or command

New workflows are skills. Add the workflow to `SK` in `scripts/sync-skills.py` (or add a template in `templates/` and reference it there), run the script, and commit the generated `skills/<name>/SKILL.md` with it. Add the skill to [templates and skills](projects/project-templates.md). MINOR version.

## Change model assignments

Change the `model:` line of the agent, regenerate the catalog, and explain the reason against the matrix in [model selection](models/model-selection.md). Global model, provider and authentication settings are personal and are not changed through this repository.

## Propose a workforce architecture change

For a change to roles, lifecycle, gates or the way agents cooperate: open an issue describing the problem, the proposed change, the alternatives and what it would break. After the owner agrees, change the relevant pages in `docs/` in one pull request. Changing an approval gate or the installer's safety behavior is a MAJOR version.

## Review rules

- The author of a change does not approve it.
- A pull request that changes an agent's tools, a gate, the installer, or `.github/` needs the owner's review.
- Nothing personal or machine-specific is committed; validation enforces it.
- Merging does not install anything. The owner runs `scripts/update.sh` when they choose to.
