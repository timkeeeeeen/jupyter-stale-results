"""Exercise the actual notebook cells in different orders, offline."""
import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path


notebook = json.loads(Path(__file__).with_name("stale-results.ipynb").read_text(encoding="utf-8"))
cells = {c["id"]: "".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code"}


def run(state, order, selection="IT"):
    output = StringIO()
    with redirect_stdout(output):
        for key in order:
            source = cells[key]
            if key == "B":
                source = source.replace("industry = IT", f"industry = {selection}")
            exec(compile(source, f"Cell {key}", "exec"), state)
    return output.getvalue()


class TestNotebook(unittest.TestCase):
    def test_clean_runs(self):
        self.assertEqual(list(cells), list("ABCDE"))
        self.assertIn("IT & security | 849 of 5,926 ads were video (14.33%)", run({}, cells))
        self.assertIn("Healthcare technology and services | 301 of 1,690 ads were video (17.81%)",
                      run({}, cells, "HEALTHCARE"))

    def test_skipped_cell_and_recovery(self):
        state = {}
        run(state, cells)
        preview = run(state, "BD", "HEALTHCARE")
        self.assertIn("Healthcare technology and services | 14.33% video", preview)
        with self.assertRaisesRegex(RuntimeError, "Stale result"):
            run(state, "E")
        self.assertIn("17.81%", run(state, "CDE"))

    def test_changed_data(self):
        state = {}
        run(state, cells, "HEALTHCARE")
        state["counts"][state["HEALTHCARE"]] = (302, 1690)
        with self.assertRaisesRegex(RuntimeError, "Stale result"):
            run(state, "E")

    def test_same_percentage_different_group(self):
        state = {}
        run(state, cells)
        state["counts"][state["HEALTHCARE"]] = state["counts"][state["IT"]]
        run(state, "B", "HEALTHCARE")
        with self.assertRaisesRegex(RuntimeError, "Stale result"):
            run(state, "E")
