"""PASS/FAIL list from the attendance form export.

Usage: python scripts/attendance.py responses.csv
"""
import csv
import sys
from datetime import date, datetime, timedelta

REQUIRED = 16  # 80% of 20 sessions
# Tuesdays and Thursdays, Jan 5 to Mar 11 2027. Edit for a new term.
SESSIONS = {d for d in (date(2027, 1, 5) + timedelta(i) for i in range(66)) if d.weekday() in (1, 3)}


def column(headers, word):
    hits = [h for h in headers if h.strip().lower() == word] or [h for h in headers if word in h.lower()]
    if len(hits) != 1:
        sys.exit(f"Need exactly one '{word}' column, found {hits} in {headers}")
    return hits[0]


def parse_date(text):
    for fmt in ("%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(text.split()[0], fmt).date()
        except (ValueError, IndexError):
            pass
    return None


def tally(rows, headers):
    email_col, name_col, date_col = (column(headers, w) for w in ("email", "name", "date"))
    students, ignored = {}, []
    for line, row in enumerate(rows, start=2):
        email = (row[email_col] or "").strip().lower()
        day = parse_date(row[date_col] or "")
        if not email or day not in SESSIONS:
            ignored.append(f"row {line}: email={email!r} date={row[date_col]!r}")
            continue
        student = students.setdefault(email, {"name": "", "days": set()})
        student["name"] = (row[name_col] or "").strip() or student["name"]
        student["days"].add(day)  # a second scan on the same day counts once
    return students, ignored


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        students, ignored = tally(reader, reader.fieldnames or [])
    ordered = sorted(students.items(), key=lambda item: item[1]["name"].lower())
    passed = [(e, s) for e, s in ordered if len(s["days"]) >= REQUIRED]
    failed = [(e, s) for e, s in ordered if len(s["days"]) < REQUIRED]
    print(f"PASS ({len(passed)})")
    for email, s in passed:
        print(f"  {s['name']} <{email}>")
    print(f"\nFAIL ({len(failed)})")
    for email, s in failed:
        print(f"  {s['name']} <{email}>: {len(s['days'])} sessions")
    if ignored:
        print(f"\nIGNORED ({len(ignored)} rows without an email or a session date). Check these by hand.")
        print("\n".join("  " + item for item in ignored))


if __name__ == "__main__":
    main()
