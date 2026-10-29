# Tutor

A study partner that runs inside a coding agent (Codex or Claude Code). It quizzes you on your own course materials, logs every miss with why you missed it, and uses spaced review to bring weak spots back until they stick.

There's no app here. It's plain text files and one small Python script. The agent reads the rules, runs the script, and keeps notes. Everything is yours to read, change, or break.

Works for any course: you bring the materials, it builds the concept map.

## Setup

1. Install [Python](https://www.python.org/downloads/) if you don't have it. Check with `python --version` (Windows: `py --version`; Mac: `python3 --version`).
2. Get the folder:
   - With git: `git clone https://github.com/jkoxford-a11y/study-tutor.git`
   - Without git: green **Code** button on GitHub → **Download ZIP**, then unzip.
3. Open the folder in an AI coding agent: Codex (CLI, app, or VS Code extension), Claude Code, or another agent that reads `AGENTS.md`.
4. Say `start`. The first time, it asks a few questions about you and how you want to be tutored.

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

**Your copy is yours.** Your preferences, notes, and miss logs live in this folder. If you put it on GitHub, make your repo **private**. Don't push your logs to a public fork.

## Make it yours

If a rule gets in the way, change it. Then see `docs/agent-challenges.md`. It's a set of upgrades that double as a crash course in how agents actually work.
