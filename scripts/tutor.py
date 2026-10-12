"""Tutor memory: tracks concept mastery and misses so sessions can adapt.

The agent calls this instead of hand-editing JSON, so the log format stays
consistent over a whole semester. Standard library only.

  python scripts/tutor.py new-course biochem2
  python scripts/tutor.py concept biochem2 mm-kinetics "Michaelis-Menten kinetics" --prereq enzyme-basics
  python scripts/tutor.py hit  biochem2 mm-kinetics --conf 4 --hint 0
  python scripts/tutor.py miss biochem2 mm-kinetics --type misconception --conf 5 \
      --q "What does a low Km mean?" --answer "low affinity" --fix "Low Km = high apparent affinity"
  python scripts/tutor.py brief [course]
  python scripts/tutor.py list biochem2
"""

import argparse
import json
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSES = ROOT / "courses"

# Leitner boxes: days until next review. Box 0 = not yet introduced.
INTERVALS = {1: 1, 2: 2, 3: 4, 4: 8, 5: 16}
MAX_BOX = max(INTERVALS)


def course_dir(course):
    d = COURSES / course
    if not d.is_dir():
        sys.exit(f"No course '{course}'. Run: python scripts/tutor.py new-course {course}")
    return d


def load(course):
    return json.loads((course_dir(course) / "mastery.json").read_text(encoding="utf-8"))


def save(course, data):
    path = course_dir(course) / "mastery.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def get_concept(data, course, cid):
    if cid not in data["concepts"]:
        sys.exit(f"No concept '{cid}' in {course}. Add it with: tutor.py concept {course} {cid} \"Name\"")
    return data["concepts"][cid]


def schedule(c):
    c["next_review"] = (date.today() + timedelta(days=INTERVALS[c["box"]])).isoformat()


def cmd_new_course(a):
    d = COURSES / a.course
    for sub in ("materials", "sessions"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    if not (d / "mastery.json").exists():
        (d / "mastery.json").write_text(json.dumps({"concepts": {}}, indent=2) + "\n", encoding="utf-8")
    (d / "misses.jsonl").touch()
    print(f"Created {d.relative_to(ROOT)}")


def cmd_concept(a):
    data = load(a.course)
    c = data["concepts"].setdefault(a.id, {"box": 0, "attempts": 0, "correct": 0,
                                            "last_seen": None, "next_review": None})
    c["name"] = a.name
    c["prereqs"] = [p for p in (a.prereq or "").split(",") if p]
    save(a.course, data)
    print(f"Concept '{a.id}' saved")


def record(a, correct):
    data = load(a.course)
    c = get_concept(data, a.course, a.concept)
    c["attempts"] += 1
    c["last_seen"] = date.today().isoformat()
    if correct:
        c["correct"] += 1
        # Correct with heavy hints holds the box; clean recall moves it up.
        if a.hint <= 1:
            c["box"] = min(MAX_BOX, c["box"] + 1)
        c["box"] = max(c["box"], 1)
    else:
        c["box"] = 1
    schedule(c)
    save(a.course, data)
    return c


def cmd_hit(a):
    c = record(a, True)
    print(f"{a.concept}: box {c['box']}, next review {c['next_review']}")


def cmd_miss(a):
    c = record(a, False)
    entry = {
        "ts": datetime.now().isoformat(timespec="seconds"),
        "concept": a.concept, "type": a.type, "confidence": a.conf, "hint_level": a.hint,
        "question": a.q, "answer": a.answer, "fix": a.fix,
    }
    with open(course_dir(a.course) / "misses.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    flag = "  << CONFIDENT ERROR" if (a.conf or 0) >= 4 else ""
    print(f"Logged miss on {a.concept} ({a.type}); back to box 1{flag}")


def read_misses(course):
    path = course_dir(course) / "misses.jsonl"
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def brief_course(course):
    data = load(course)
    today = date.today().isoformat()
    concepts = data["concepts"]
    due = sorted((c["next_review"], cid) for cid, c in concepts.items()
                 if c["box"] > 0 and c["next_review"] and c["next_review"] <= today)
    unseen = [cid for cid, c in concepts.items() if c["box"] == 0]
    misses = read_misses(course)
    recent = misses[-50:]

    print(f"== {course} ==")
    boxes = Counter(c["box"] for c in concepts.values())
    print(f"Concepts: {len(concepts)} | unseen {boxes[0]} | "
          + " ".join(f"box{b}:{boxes[b]}" for b in range(1, MAX_BOX + 1)))
    print(f"Due for review ({len(due)}): " + (", ".join(cid for _, cid in due) or "none"))
    if unseen:
        print(f"Not yet introduced: {', '.join(unseen[:10])}{' ...' if len(unseen) > 10 else ''}")
    if recent:
        top = Counter((m["concept"], m["type"]) for m in recent).most_common(3)
        print("Recurring misses: " + "; ".join(f"{c} [{t}] x{n}" for (c, t), n in top))
        confident = [m for m in recent if (m.get("confidence") or 0) >= 4][-3:]
        for m in confident:
            print(f"Confident error: {m['concept']} -- said \"{m['answer']}\"; fix: {m['fix']}")
    sessions = sorted((course_dir(course) / "sessions").glob("*.md"))
    if sessions:
        print(f"Last session notes: {sessions[-1].relative_to(ROOT)}")
    print()


def cmd_brief(a):
    courses = [a.course] if a.course else sorted(
        p.name for p in COURSES.iterdir() if (p / "mastery.json").exists())
    if not courses:
        print("No courses yet. Say 'add course' to set one up.")
    for c in courses:
        brief_course(c)


def cmd_list(a):
    for cid, c in load(a.course)["concepts"].items():
        acc = f"{c['correct']}/{c['attempts']}" if c["attempts"] else "-"
        print(f"{cid:28} box {c['box']}  {acc:>6}  next {c['next_review'] or '-'}  {c.get('name', '')}")


def main():
    p = argparse.ArgumentParser(description="Tutor memory")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("new-course"); s.add_argument("course"); s.set_defaults(f=cmd_new_course)

    s = sub.add_parser("concept")
    s.add_argument("course"); s.add_argument("id"); s.add_argument("name")
    s.add_argument("--prereq", help="comma-separated concept ids")
    s.set_defaults(f=cmd_concept)

    for name, fn in (("hit", cmd_hit), ("miss", cmd_miss)):
        s = sub.add_parser(name)
        s.add_argument("course"); s.add_argument("concept")
        s.add_argument("--conf", type=int, help="his confidence 1-5 before answering")
        s.add_argument("--hint", type=int, default=0, help="hint level used 0-3")
        if name == "miss":
            s.add_argument("--type", required=True, help="error type, see AGENTS.md")
            s.add_argument("--q", required=True, help="the question")
            s.add_argument("--answer", required=True, help="what he said")
            s.add_argument("--fix", required=True, help="the correct idea, one line")
        s.set_defaults(f=fn)

    s = sub.add_parser("brief"); s.add_argument("course", nargs="?"); s.set_defaults(f=cmd_brief)
    s = sub.add_parser("list"); s.add_argument("course"); s.set_defaults(f=cmd_list)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
