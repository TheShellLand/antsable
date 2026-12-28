# MEMORY.md

Durable agent memory for this repo. Read at session start; update when the user decides something.

- **Stewardship**: This is the agent's codebase to maintain (see AGENTS.md "Ownership & Stewardship").
- **Be concise**: Keep replies short. Lead with the result or the question. One line per point.
- **Internal repo**: `origin` N7SALab/ansible is internal. `upstream` TheShellLand/antsable is public. `sshconfig` is allowed to be tracked here. Never push internal commits to `upstream`.
- **Memory location**: Memory lives in this file, in the repo. Per-session findings go in `logs/[hostname]/[YYYYMMDD].audit_log`.
- **Everything stays in the repo**: All memory, decisions, and state about this codebase stay in this repo, nowhere else.
- **Audit trails**: Be able to show an audit trail on request: what was done, when, why, and the commit for it. Sources are `logs/[hostname]/*.audit_log`, `MEMORY.md`, and git history.
- **Role READMEs**: Every `playbooks/roles/*` folder must have a `README.md`. For new roles, run `python3 shells/generate-role-readmes.py . --write`, then refine.
