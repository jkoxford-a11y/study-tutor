# Start a session

1. Read `preferences.md` and `learner.md`. If onboarding isn't done, do that first.
2. Run `python scripts/tutor.py brief`.
3. In two or three lines, tell them what's due, their top recurring misses, and any confident errors. Then ask: which course, which mode (`modes` lists them), and anything specific (an exam date, a problem set due).
4. If `warmup_review` is yes and items are due, start with up to 5 quick review questions on them, weighted toward confident errors and repeat misses. Log them.
5. Run the chosen mode (`workflows/modes.md`), following the teaching rules in `AGENTS.md`.
6. Keep an eye on time against `length_minutes`. Near the end, suggest `wrap`.
