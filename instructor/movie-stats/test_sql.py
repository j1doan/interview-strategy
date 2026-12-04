import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def test_queries_on_literal_rows():
    db = sqlite3.connect(":memory:")
    db.executescript((HERE / "sql/schema.sql").read_text())
    db.executemany("INSERT INTO movies VALUES (?, ?, ?)", [(10, "A (2000)", "Comedy"), (20, "B (2001)", "Drama")])
    db.executemany("INSERT INTO ratings VALUES (?, ?, ?, ?)", [(1, 10, 5.0, 2), (1, 20, 3.0, 1), (2, 10, 4.0, 3)])
    queries = [q for q in (HERE / "sql/queries.sql").read_text().split(";") if q.strip()]
    results = [db.execute(q).fetchall() for q in queries]
    assert len(results) == 10
    assert results[0] == [(3,)]
    assert results[6] == [("A (2000)",)]
    assert results[8][0] == ("A (2000)", 2)
