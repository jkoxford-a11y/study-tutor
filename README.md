# Tutor

A study partner that runs inside a coding agent (Codex or Claude Code). It quizzes you on your own course materials, logs every miss with why you missed it, and uses spaced review to bring weak spots back until they stick.

There's no app here. It's plain text files and one small Python script. The agent reads the rules, runs the script, and keeps notes. Everything is yours to read, change, or break.

## Setup (Windows)

1. Install [Python](https://www.python.org/downloads/) if you don't have it. Check by running `python --version` or `py --version`.
2. Get this folder onto your machine: clone it with git, or just download it.
3. Open the folder in Codex (CLI, app, or VS Code extension) or Claude Code.
4. Say `start`. The first time, it'll ask a few questions to set your preferences.

Codex reads `AGENTS.md`. Claude Code reads `CLAUDE.md`, which just points to `AGENTS.md`. Same rules, either agent. In Claude Code you can also type `/start`, `/wrap`, `/add-course`.

## Using it

- `add course`: set up a course and drop materials into `courses/<id>/materials/`
- `start`: opens with what's due and your recurring misses, then you pick a mode
- `modes`: learn, practice, review, exam, problem set, teach back, figure
- `wrap`: end of session. Logs it, writes a summary, updates the tutor's notes on you
- `brief`: quick status across courses

## What's where

| File | What it is | Who edits it |
|---|---|---|
| `AGENTS.md` | The rulebook: how the tutor teaches and logs | You |
| `preferences.md` | Your settings: strictness, style, session length | You (set up at first run) |
| `learner.md` | Tutor's notes on what works for you | Tutor, at `wrap` (you can edit) |
| `workflows/` | Step-by-step for each command | You |
| `scripts/tutor.py` | Mastery tracking and spaced review (Leitner boxes) | You, if you want |
| `courses/<id>/` | Concept map, mastery data, miss log, session notes | Tutor, through the script |

Course materials are gitignored (big files, copyrighted slides). Everything else is worth committing so you have a history.

## Make it yours

If a rule gets in the way, change it. Then see `docs/agent-challenges.md`. It's a set of upgrades that double as a crash course in how agents actually work.
