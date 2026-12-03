from attendance import SESSIONS, tally

HEADERS = ["Timestamp", "Email Address", "Name", "Date of attendance"]


def row(email, day):
    return dict(zip(HEADERS, ["", email, "Student", day.strftime("%m/%d/%Y")]))


def test_counts_distinct_session_days():
    days = sorted(SESSIONS)
    assert len(days) == 20
    rows = [row(f"s{n}@example.edu", d) for n in range(100) for d in days]
    rows += [row("S0@example.edu ", days[0])]  # duplicate scan, different case
    rows += [row("low@example.edu", d) for d in days[:15]] * 2
    rows += [row("low@example.edu", days[0].replace(day=6))]  # a Wednesday
    students, ignored = tally(rows, HEADERS)
    assert len(students) == 101 and len(ignored) == 1
    assert len(students["s0@example.edu"]["days"]) == 20
    assert len(students["low@example.edu"]["days"]) == 15
