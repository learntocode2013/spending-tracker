"""Task 1: the "Try the sample data" button. All answers come from SPEC.md and work/tasks.md."""
import csv
import json
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"


class SampleDataTest(unittest.TestCase):
    def setUp(self):
        # Open the page and click the sample button. Nothing is uploaded.
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.dataframe), 0)  # no list before the click
        button = [b for b in self.page.button if b.label == "Try the sample data"][0]
        button.click().run()

    def test_button_works_without_upload(self):
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.dataframe), 1)

    def test_list_has_42_payments_matching_the_file(self):
        with open(SAMPLE, newline="", encoding="utf-8") as file:
            expected = [
                (row["date"], row["description"], float(row["amount"]))
                for row in csv.DictReader(file)
            ]
        shown = self.page.dataframe[0].value
        rows = [
            (str(d), s, float(a))
            for d, s, a in zip(shown["date"], shown["description"], shown["amount"])
        ]
        self.assertEqual(len(rows), 42)
        self.assertEqual(rows, expected)

    def test_total(self):
        self.assertEqual([m.value for m in self.page.metric], ["$1,933.68"])

    def test_list_amounts_are_in_dollars(self):
        # The page tells the browser how to show each column.
        columns = json.loads(self.page.dataframe[0].proto.columns)
        # Dollars, two decimals and a comma for thousands (app-style skill), like $1,250.00.
        self.assertEqual(columns["amount"]["type_config"]["format"], "$%,.2f")
        for name in ("date", "description", "amount"):
            self.assertFalse(columns.get(name, {}).get("hidden", False))


if __name__ == "__main__":
    unittest.main()
