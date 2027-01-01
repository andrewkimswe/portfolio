"""Small synthetic examples for the MES case studies. No production dependencies."""
from pathlib import Path
import random
import sqlite3
import unittest

HERE = Path(__file__).resolve().parent
ACTIVE = (HERE / "fab-active-minutes.sql").read_text(encoding="utf-8")
RECONCILE = (HERE / "reconcile-materials.sql").read_text(encoding="utf-8")


class CaseStudy(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_fab_intervals_by_wafer(self):
        # A nested interval, a partial overlap, and a gap for W01.
        self.assertEqual(self.db.execute(ACTIVE).fetchall(), [("W01", 270), ("W02", 180)])

    def test_fab_interval_union(self):
        # Keep the published SQL, substituting a table of inputs for the sample CTE.
        self.db.execute("""
            CREATE TABLE events (
                wafer TEXT, id INTEGER PRIMARY KEY, start_min INTEGER, end_min INTEGER
            )
        """)
        query = "WITH prior_end AS (" + ACTIVE.split("prior_end AS (", 1)[1]
        inputs = [
            [(0, 100), (5, 10), (90, 120)],   # the preceding row ends too early
            [(10, 20), (20, 30)],              # touching
            [(5, 15), (5, 15), (5, 9)],       # duplicate and tied start
            [(0, 10), (20, 25)],               # idle time is excluded
            [(10, None), (20, 20), (40, 25)],  # no completed positive interval
        ]
        rng = random.Random(17)
        for _ in range(100):
            starts = [rng.randrange(600) for _ in range(rng.randrange(1, 16))]
            inputs.append([(s, s + rng.randrange(130)) for s in starts])

        # Reference each minute once, independently of the window-function logic.
        expected = {}
        for i, segments in enumerate(inputs):
            wafer = f"W{i}"
            minutes = set()
            for start, end in segments:
                self.db.execute("INSERT INTO events VALUES (?, NULL, ?, ?)", (wafer, start, end))
                if end is not None:
                    minutes.update(range(start, end))
            if minutes:
                expected[wafer] = len(minutes)
        self.assertEqual(dict(self.db.execute(query)), expected)

    def material_data(self):
        self.db.executescript("""
            CREATE TABLE material_issue (issue_id INTEGER PRIMARY KEY, issued_qty INTEGER NOT NULL);
            CREATE TABLE material_use (
                issue_id INTEGER NOT NULL, lot TEXT NOT NULL, qty INTEGER NOT NULL,
                cancelled INTEGER NOT NULL, PRIMARY KEY (issue_id, lot)
            );
            INSERT INTO material_issue VALUES (1, 100), (2, 100), (4, 50);
            INSERT INTO material_use VALUES
                (1, 'A', 70, 0), (1, 'B', 30, 0), (2, 'A', 70, 0),
                (3, 'C', 20, 0), (4, 'D', 50, 1);
        """)

    def test_reconciliation_statuses(self):
        self.material_data()
        # Issue 4 has no active usage and is deliberately outside the report.
        self.assertCountEqual(self.db.execute(RECONCILE).fetchall(), [
            (1, 100, 100, "OK"), (2, 70, 100, "MISMATCH"), (3, 20, None, "MISSING")
        ])

    def test_partial_cancellation_checkpoints(self):
        self.material_data()

        def issue_one():
            return [r for r in self.db.execute(RECONCILE) if r[0] == 1]

        self.assertEqual(issue_one(), [(1, 100, 100, "OK")])
        self.db.execute("UPDATE material_use SET cancelled=1 WHERE issue_id=1 AND lot='B'")
        self.assertEqual(issue_one(), [(1, 70, 100, "MISMATCH")])
        self.db.execute("UPDATE material_issue SET issued_qty=70 WHERE issue_id=1")
        self.assertEqual(issue_one(), [(1, 70, 70, "OK")])
        self.assertEqual(1000 - issue_one()[0][2], 930)
        self.db.execute("UPDATE material_use SET cancelled=1 WHERE issue_id=1 AND lot='A'")
        self.db.execute("DELETE FROM material_issue WHERE issue_id=1")
        self.assertEqual(issue_one(), [])


if __name__ == "__main__":
    unittest.main()
