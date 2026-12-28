# AGENTS.md

## Repository Overview

This repository provides a comprehensive set of automation tools for system administration and infrastructure management. For a complete summary, please refer to **README.md**.

# Git Tasks

- create a descriptive git commit using git diff (including a [component] prefix depending on what code was changed).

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
