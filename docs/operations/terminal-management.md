# Terminal management

**A subagent does not need its own terminal.** Subagents run inside the session that started them. In-process teammates also share the lead's terminal.

Use a separate terminal (or tmux window) when:

| Purpose | Why separate |
|---|---|
| An independent Claude Code session | It has its own context, working directory and permissions |
| A different project | One session per repository keeps instructions and memory apart |
| Manual operational work | Commands you run yourself should not interleave with an agent's |
| Watching Kubernetes or CI/CD | `kubectl get -w`, `argocd app wait`, `gh run watch`, log tails |
| An independent development environment | A dev server, a database, a test watcher |
| Agent Team split panes | Optional; tmux gives each teammate a pane |

Suggested layout for one project: one terminal for the CEO session; one for your own commands; one for watching the cluster or CI. Add a second Claude session only for a genuinely separate workstream, and tell each session what the other owns.

Each Claude session is a separate process. On a machine with little memory, prefer subagents over many parallel sessions, and do not run heavy builds in several sessions at once.
