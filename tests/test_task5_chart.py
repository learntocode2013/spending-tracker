"""Task 5: chart by category. All answers come from SPEC.md and work/tasks.md, or were added up by hand."""
import json
import unittest
from pathlib import Path

import pyarrow as pa
from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
HEAD = "date,description,amount\n"

# From work/tasks.md, biggest first.
SAMPLE_CHART = [
    ("Rent", 650.00),
    ("Shopping", 580.15),
    ("Food", 455.61),
    ("Transport", 150.76),
    ("Other", 49.20),
    ("Subscriptions", 47.96),
]

# A fake statement with a different order than the sample, the alphabet and the file.
FAKE_CSV = HEAD + (
    "2026-06-01,June rent,55.05\n"
    "2026-06-02,Lidl,40.25\n"
    "2026-06-03,Wolt,30.50\n"
    "2026-06-04,Coffee Corner,4.25\n"
    "2026-06-05,Netflix,120.10\n"
    "2026-06-06,Purple Teapot Shop,60.10\n"
    "2026-06-07,Bolt ride,90.00\n"
    "2026-06-08,Zara,1234.56\n"
    "2026-06-09,Spotify,80.20\n"
    "2026-06-10,Monthly bus pass,60.50\n"
)
FAKE_CHART = [
    ("Shopping", 1234.56),
    ("Subscriptions", 200.30),  # 120.10 + 80.20
    ("Transport", 150.50),      # 90.00 + 60.50
    ("Food", 75.00),            # 40.25 + 30.50 + 4.25
    ("Other", 60.10),
    ("Rent", 55.05),
]
FAKE_TOTAL = "$1,775.51"


def drawn_order(names, amounts, sort):
    """Work out the order of the bars from the chart's sort setting."""
    if isinstance(sort, list):   # the order is written out
        return sorted(names, key=sort.index)
    if sort == "-x":             # biggest amount first
        return sorted(names, key=lambda name: -amounts[name])
    if sort is None:             # the order of the data
        return names
    return sorted(names)         # no setting: the alphabet


class ChartTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()
        self.assertEqual(len(self.page.get("vega_lite_chart")), 0)

    def upload(self, content):
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def click_sample(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()

    def check_chart(self, expected):
        """Check the categories, the amounts, the order and the dollar signs."""
        self.assertEqual(len(self.page.exception), 0)
        charts = self.page.get("vega_lite_chart")
        self.assertEqual(len(charts), 1)
        chart = charts[0].proto
        self.assertEqual(len(chart.datasets), 1)
        rows = pa.ipc.open_stream(chart.datasets[0].data.data).read_all().to_pylist()
        names = [row["category"] for row in rows]
        amounts = {row["category"]: row["amount"] for row in rows}
        self.assertEqual(len(names), len(expected))  # one bar for each category
        for name, amount in expected:
            self.assertAlmostEqual(amounts[name], amount, places=6)

        layers = json.loads(chart.spec)["layer"]
        self.assertEqual([layer["mark"]["type"] for layer in layers], ["bar", "text"])
        for layer in layers:
            show = layer["encoding"]
            self.assertEqual(show["y"]["field"], "category")
            self.assertEqual(show["x"]["field"], "amount")
            order = drawn_order(names, amounts, show["y"].get("sort", "ascending"))
            self.assertEqual(order, [name for name, _ in expected])
            # Dollars on the scale and next to the bars.
            self.assertEqual(show["x"]["axis"]["format"], "$,.2f")
            self.assertEqual(show["text"]["field"], "amount")
            self.assertEqual(show["text"]["format"], "$,.2f")

    def test_sample_button(self):
        self.click_sample()
        self.check_chart(SAMPLE_CHART)

    def test_uploaded_sample(self):
        self.upload(SAMPLE.read_bytes())
        self.check_chart(SAMPLE_CHART)

    def test_different_file(self):
        self.upload(FAKE_CSV)
        self.check_chart(FAKE_CHART)
        self.assertEqual(self.page.metric[0].value, FAKE_TOTAL)

    def test_switch_between_file_and_sample(self):
        self.upload(FAKE_CSV)
        self.click_sample()
        self.check_chart(SAMPLE_CHART)
        self.upload(FAKE_CSV)
        self.check_chart(FAKE_CHART)

    def test_file_with_only_some_categories(self):
        self.upload(HEAD + "2026-06-01,Lidl,3.10\n2026-06-02,Bolt ride,9.90\n")
        self.check_chart([("Transport", 9.90), ("Food", 3.10)])

    def test_no_chart_for_wrong_file(self):
        self.upload(HEAD + "2026-06-01,Lidl,banana\n")
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.error), 1)
        self.assertEqual(len(self.page.get("vega_lite_chart")), 0)


if __name__ == "__main__":
    unittest.main()
