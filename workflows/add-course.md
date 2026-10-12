# Add a course

1. Ask for a short course id (e.g., `biochem2`, `ochem2`, `pchem`) and run `python scripts/tutor.py new-course <id>`.
2. Ask him to put materials in `courses/<id>/materials/`: syllabus, lecture slides, notes, problem sets, old exams, photos of whiteboards. PDFs, images, and text all work. Exams and problem sets are the most useful because they show how he'll be tested.
3. Read the materials. Build `courses/<id>/concepts.md`:
   - Group by unit or exam, in course order.
   - One line per concept: `concept-id`: short description (prereqs: ids).
   - Concepts should be testable units (e.g., `pdh-regulation`), not chapter titles.
   - Note what the old exams emphasize, if he provided any.
4. Register each concept with `python scripts/tutor.py concept <id> <concept-id> "Name" --prereq a,b`. Write a small script or loop if there are many.
5. Show him the map and ask what's wrong or missing, and when the next exam is and what it covers. Add the exam date and scope to the top of `concepts.md`.
6. Optional: a 5-question diagnostic across the current unit, logged like any practice, to seed the mastery data.

When new materials arrive later, update `concepts.md` and register any new concepts. Don't rebuild from scratch.
