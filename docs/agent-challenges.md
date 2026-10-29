# Agent challenges

Each of these improves the tutor and teaches one idea about how agents work. Do them in any order. You can ask the agent to help, but make it explain what it's doing.

## 1. Change a rule, watch behavior change
Edit something in `AGENTS.md` or `preferences.md`, like "always ask me to predict before explaining." Start a new session.
**Idea:** an agent's behavior is mostly the instructions in its context. Rules files are code.

## 2. Same memory, different brain
Run a review session in Codex, then one in Claude Code on the same course. Compare.
**Idea:** the model doesn't remember anything. The files do. Memory is external, so you can swap agents.

## 3. Add a mode
Invent one (e.g., "flashcard blitz", "essay outline critique", or "MCAT/GRE-style passage"). Add it to `workflows/modes.md`.
**Idea:** prompt design. Vague modes get vague behavior. Check what you actually got.

## 4. Make the briefing automatic
Right now the agent runs `tutor.py brief` because a workflow tells it to. Make it happen automatically at session start with a hook. Claude Code has `SessionStart` hooks; find out what Codex offers.
**Idea:** deterministic automation (hooks, scripts) vs asking the model nicely. Know when you need each.

## 5. Give the tutor a new tool
Extend `scripts/tutor.py`: export misses to an Anki deck, plot mastery over time, or flag concepts whose prerequisites are weak.
**Idea:** agents are as capable as the tools you give them. A good tool beats a long prompt.

## 6. A second agent that checks the first
Have a subagent (Claude Code) or a second session write exam questions from your materials *without* seeing your miss log. Or have one fact-check the tutor's explanations against your slides.
**Idea:** multi-agent setups and independent verification. An agent grading its own work is biased.

## 7. Test the tutor
Write 10 questions where you know the answer cold, including a few traps. Run them through the tutor and score its accuracy and its feedback.
**Idea:** evals. Never trust an agent you haven't measured.

## 8. Package it
Turn a workflow into a skill (both Codex and Claude Code support skills) so it works in any folder.
**Idea:** reusable capabilities, and how agents decide when to load them.
