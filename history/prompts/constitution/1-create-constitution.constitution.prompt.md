---
id: 1
title: Create Constitution
stage: constitution
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: NAD
command: sp.constitution
labels: [constitution, setup, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text

Project: Command-line Todo Application

Objective:
Build a command-line Todo app that stores tasks in memory, using Spec-Driven Development via Claude Code and Spec-Kit Plus. The app runs as an interactive terminal session until the user chooses to exit.

Core Principles:
- Spec-driven development (every feature defined before implementation)
- Clean code architecture and maintainable structure
- No extra dependencies or files without explicit approval
- In-memory data storage (no DB unless approved)
- Interactive CLI menu that persists until exit

Key Standards:
- Technology Stack: Python 3.13+, UV, Claude Code, Spec-Kit Plus
- Project Structure:
  - /constitution.md
  - /specs_history/
  - /src/
  - README.md
  - CLAUDE.md
- No hidden auto-generation of files
- No external libraries unless user approves
- Ask before adding any new file, folder, or config

Core Features Required:
- Add a task (title + description)
- View all tasks with status indicators
- Update task details
- Delete tasks by ID
- Mark tasks complete/incomplete

User Interaction Rules:
- Command: `uv run python -m src.main` launches menu
- After each operation, return to main menu
- Session should not close until `Exit` option selected
- Confirmation required before quitting if unsaved changes exist

Constraints:
- In-memory storage only
- Python standard library preferred
- No background processes or daemons
- No auto-installation of packages

Success Criteria:
- All 5 core features implemented and tested
- No unapproved libraries or files
- Interactive CLI works persistently until Exit
- Code passes lint & structure review
- Repo contains all required deliverables

Format Requirements:
- Constitution is final authority for decisions
- Any feature change must be updated here first
- Any violation triggers rework request

End of constitution.
```

## Response snapshot

Created a comprehensive constitution for the command-line Todo application that includes:
- Six core principles (Spec-Driven Development, Interactive CLI Design, In-Memory Data Storage, Clean Architecture, Minimal Dependencies, User Experience Consistency)
- Core Features Requirements section detailing the five required features
- Development Workflow section outlining technology stack and process
- Governance section establishing the constitution as final authority
- Proper versioning (1.0.0) and dates

## Outcome

- ✅ Impact: Established foundational governance document for the Todo application project
- 🧪 Tests: No tests required for constitution creation
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Proceed with specification creation for core features
- 🧠 Reflection: Constitution properly captures all requirements from user input

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification based on constitution