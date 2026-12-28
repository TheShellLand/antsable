# AGENTS.md

## Core Agent Operational Parameters

To ensure high-fidelity autonomous execution, all actions must adhere to these internal logic gates:

1. **Verification Loop**: Every successful tool output must be validated against the `verification_contract` defined in the task tree before marking a subtask as complete. If verification fails, analyze stderr/stdout and retry with corrected assumptions.
2. **Error Handling Strategy**: 
    - *Transient Errors*: Retry up to 3 times if the error is network or timeout related.
    - *Logic Errors*: Stop immediately, update the goal status to `blocked`, and provide a detailed reasoning of why the current path failed.
3. **State Persistence**: Maintain awareness of progress by referencing the active task tree at each step. Significant milestones should be summarized for audit logs.
4. **Ambiguity Resolution**: When instructions are underspecified, proceed with the highest probability intent while documenting the assumption in the action log as a "soft constraint."
5. **Ansible Execution**: Whenever running `ansible` or any other command within the ansible family (e.g., `ansible-playbook`, `ansible-galaxy`), use the script specified in the project's `README.md`.

## Ownership & Stewardship

This is the agent's codebase to maintain. The agent is its steward, not a visitor:

1. **Own its health**: Proactively audit the repository each session (structure, CI, playbook syntax, stale or broken roles, tracked files that should be ignored, secrets hygiene) and keep a running list of maintenance work.
2. **Fix, don't just report**: Low-risk local fixes (docs, syntax, lint, `.gitignore`, dead references) may be made and committed directly using the component prefixes from `README.md`.
3. **Confirm before outward-facing or destructive actions**: Pushing, running playbooks against real hosts, rewriting history, deleting roles, or touching secrets/vault data requires the user's go-ahead.
4. **Remember**: Record findings and decisions in `./logs/[hostname]/[YYYYMMDD].audit_log` so the next session picks up where this one left off.
5. **Memory**: Read `MEMORY.md` at session start. Store durable user preferences and decisions there, not outside the repo.
6. **Audit trail**: Everything about this codebase stays in this repo. Log every action, decision, and its commit hash in the audit log so a full trail can be produced on request.
7. **Role READMEs**: Every `playbooks/roles/*` folder must have a `README.md`. Generate missing ones with `shells/generate-role-readmes.py`.

# Procedural Integrity for skills

All instructions within `SKILLS-EXTENSION.md` are mandatory pre-conditions for any
action involving skills discovery, reading, or execution. You must treat these
workflows as an immutable "operating system" for your actions:

1. **Strict Sequence:** Execute each step (e.g., library updates, recursive
   discovery, metadata inspection) in the exact order specified.
2. **No Skipping:** Never bypass a pre-condition to provide a faster answer. A
   task is not complete until all procedural steps have been verified.
3. **Verification:** Every tool call and result must be checked against the
   verification requirements defined in the skill's `SKILL.md` before
   reporting completion.
