"""Task 8: the screens match the app-style skill. Answers come from the skill and SPEC.md."""
import json
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
WARNING = "Demo only. Do not upload a real bank statement."

# A small fake statement. By hand: 1250 + 12345.67 + 4.50 = 13600.17
BIG_CSV = (
    b"date,description,amount\n"
    b"2026-03-01,Castle Hire,1250\n"
    b"2026-03-02,Moon *Taxi* $5,12345.67\n"
    b"2026-03-03,Lidl,4.5\n"
)
QUIET_CSV = b"date,description,amount\n2026-03-01,Purple Teapot Shop,12.50\n"
WRONG_CSV = b"date,description,amount\n2026-03-01,Lidl,abc\n"


class StyleTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()

    def upload(self, content):
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def click_sample(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()

    def check_list_style(self):
        """The headings start with a capital letter, and money has a comma for thousands."""
        columns = json.loads(self.page.dataframe[0].proto.columns)
        names = ["date", "description", "amount", "category"]
        self.assertEqual(
            [columns[name]["label"] for name in names],
            ["Date", "Description", "Amount", "Category"],
        )
        self.assertEqual(columns["amount"]["type_config"]["format"], "$%,.2f")

    def check_every_screen(self):
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual([t.value for t in self.page.title], ["Spending Tracker"])
        self.assertEqual([w.value for w in self.page.warning], [WARNING])

    def check_sample(self):
        self.check_every_screen()
        self.check_list_style()
        self.assertEqual(len(self.page.dataframe[0].value), 42)
        self.assertEqual([m.value for m in self.page.metric], ["$1,933.68"])
        self.assertEqual(
            [s.value for s in self.page.subheader],
            ["Spending by category", "Unusual charges (4)", "All payments (42)"],
        )
        first_lines = [t.value for t in self.page.text if t.value.startswith("2026-")]
        self.assertEqual(
            [line.split("   ") for line in first_lines],
            [
                ["2026-11-19", "Wolt", "$21.40"],
                ["2026-11-22", "TechWorld Electronics", "$489.00"],
                ["2026-11-26", "Bolt ride", "$63.80"],
                ["2026-11-27", "StreamMax Premium", "$19.99"],
            ],
        )

    def test_start_page(self):
        self.check_every_screen()
        self.assertEqual(len(self.page.error), 0)
        self.assertEqual(len(self.page.dataframe), 0)

    def test_sample_button(self):
        self.click_sample()
        self.check_sample()

    def test_uploaded_sample(self):
        self.upload(SAMPLE.read_bytes())
        self.check_sample()

    def test_big_amounts(self):
        self.upload(BIG_CSV)
        self.check_every_screen()
        self.check_list_style()
        self.assertEqual([m.value for m in self.page.metric], ["$13,600.17"])
        lines = [t.value for t in self.page.text if t.value.startswith("2026-")]
        self.assertEqual(
            lines,
            ["2026-03-01   Castle Hire   $1,250.00", "2026-03-02   Moon *Taxi* $5   $12,345.67"],
        )

    def test_nothing_unusual(self):
        self.upload(QUIET_CSV)
        self.check_every_screen()
        self.check_list_style()
        self.assertIn("Unusual charges (0)", [s.value for s in self.page.subheader])
        # A hint, so no red box.
        self.assertEqual(len(self.page.error), 0)

    def check_long_text_fits(self, text):
        """A long text far down the list must get enough room, on up to 3 lines.

        This only checks the sizes the page asks for. How the text really looks
        must still be checked in a browser.
        """
        rows = "".join(f"2026-03-{day:02d},Shop {day},5\n" for day in range(1, 21))
        content = f"date,description,amount\n{rows}2026-03-21,{text},1234567.89\n"
        self.upload(content.encode())
        self.check_every_screen()
        # The text itself is complete, with symbols as they are in the file.
        self.assertEqual(self.page.dataframe[0].value["description"].iloc[-1], text)

        table = self.page.dataframe[0].proto
        columns = json.loads(table.columns)
        # Streamlit only wraps text in rows taller than 64.
        self.assertGreater(table.row_height, 64)
        # Normal letters are about 7 pixels wide. A column has 16 pixels of empty space.
        self.assertGreaterEqual(3 * (columns["description"]["width"] - 16), 7 * len(text))
        # "$1,234,567.89" is about 80 pixels wide, and "Subscriptions" too.
        self.assertGreaterEqual(columns["amount"]["width"], 96)
        self.assertGreaterEqual(columns["category"]["width"], 96)

    def test_long_descriptions_far_down(self):
        start = "Garden *branch* $5 near the old town station "
        for length in (90, 120, 300):
            with self.subTest(length=length):
                self.setUp()
                self.check_long_text_fits((start * 7)[: length - 4] + "END9")

    def test_sorted_amount_heading_fits(self):
        """After a click on "Amount", the heading is an arrow and the word.

        Measured in Chrome: 58 pixels wide, after 8 pixels of empty space.
        """
        self.click_sample()
        columns = json.loads(self.page.dataframe[0].proto.columns)
        self.assertGreaterEqual(columns["amount"]["width"], 8 + 58)

    def test_sample_fits_on_a_phone(self):
        """The sample's columns fit in the list on a phone, without sideways scrolling.

        Measured in Chrome: the list is 356 wide on a phone, and Date needs 81.
        """
        self.click_sample()
        columns = json.loads(self.page.dataframe[0].proto.columns)
        names = ["description", "amount", "category"]
        self.assertLessEqual(81 + sum(columns[name]["width"] for name in names), 356)

    def test_empty_descriptions(self):
        self.upload(b"date,description,amount\n2026-03-01,,5\n2026-03-02,,7\n")
        self.check_every_screen()
        self.assertEqual(len(self.page.dataframe[0].value), 2)

    def test_wrong_file(self):
        self.upload(WRONG_CSV)
        self.check_every_screen()
        self.assertEqual(
            [e.value for e in self.page.error],
            [
                "This file cannot be used. The amount on line 2 is not a number. "
                "Use only digits and a dot, like 12.50."
            ],
        )


if __name__ == "__main__":
    unittest.main()
