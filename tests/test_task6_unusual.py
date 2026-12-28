"""Task 6: large purchases and new subscriptions. All answers come from SPEC.md,
work/tasks.md and the decisions in work/status.md, or were worked out by hand.

These tests only look at the reasons of these two rules. Other reasons and other
flagged charges are allowed, so task 7 can add its own rules.
"""
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
HEAD = "date,description,amount\n"
LARGE = "large purchase"
NEW_SUB = "new subscription"

SAMPLE_FLAGS = [
    ("2026-11-22", "TechWorld Electronics", "$489.00", [LARGE]),
    ("2026-11-27", "StreamMax Premium", "$19.99", [NEW_SUB]),
]

# A fake statement. The comments say what should happen to each payment.
FAKE_CSV = HEAD + (
    "2026-04-01,April RENT,1200.00\n"            # rent: not flagged
    "2026-04-02,Car rent,900.00\n"               # rent too (user's decision)
    "2026-04-03,TechWorld Electronics,200.00\n"  # exactly $200: not flagged
    "2026-04-04,Purple Teapot Shop,200.01\n"     # large
    "2026-04-05,Lidl,1350.50\n"                  # large
    "2026-04-06,card 12 STREAMMAX basic,4.99\n"  # new subscription
    "2026-04-07,StreamMax Premium,250.00\n"      # both
    "2026-04-08,netflix gift,240.00\n"           # large, but a known subscription
    "2026-04-09,SPOTIFY,9.99\n"                  # known subscription
    "2026-04-10,Cloud Storage Plus,2.99\n"       # known subscription
    "2026-04-11,StreamMaxi,5.00\n"               # not the whole word StreamMax
    "2026-04-12,Parents gift,300.00\n"           # large: "Parents" is not rent
)
FAKE_FLAGS = [
    ("2026-04-04", "Purple Teapot Shop", "$200.01", [LARGE]),
    ("2026-04-05", "Lidl", "$1,350.50", [LARGE]),
    ("2026-04-06", "card 12 STREAMMAX basic", "$4.99", [NEW_SUB]),
    ("2026-04-07", "StreamMax Premium", "$250.00", [LARGE, NEW_SUB]),
    ("2026-04-08", "netflix gift", "$240.00", [LARGE]),
    ("2026-04-12", "Parents gift", "$300.00", [LARGE]),
]

# Breaks none of the four rules in SPEC.md, so it stays normal after task 7.
NORMAL_CSV = HEAD + (
    "2026-05-01,May rent,700.00\n"
    "2026-05-02,Lidl,20.00\n"
    "2026-05-03,Netflix,13.99\n"
    "2026-05-04,Zara,45.00\n"
)


def find_boxes(block):
    """Return the texts of each box on the page. Each flagged charge has one box."""
    boxes = []
    texts = []
    for child in block.children.values():
        if hasattr(child, "children"):
            boxes += find_boxes(child)
        elif child.type == "text":
            texts.append(child.value)
    if texts:
        boxes.append(texts)
    return boxes


class UnusualChargesTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()

    def upload(self, content):
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def click_sample(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()

    def check_flags(self, expected):
        """Check which charges these two rules flag, and the reasons in each box."""
        self.assertEqual(len(self.page.exception), 0)
        headings = [h.value for h in self.page.subheader]
        self.assertTrue(any("Unusual charges" in h for h in headings))

        found = []
        for charge, *reasons in find_boxes(self.page.main):
            text = "\n".join(reasons).lower()
            rules = [rule for rule in (LARGE, NEW_SUB) if rule in text]
            for rule in rules:
                self.assertEqual(text.count(rule), 1)  # each reason only once
            if rules:
                found.append((charge, rules))

        # One box for each expected charge, in any order.
        self.assertEqual(len(found), len(expected), found)
        for date, name, amount, rules in expected:
            same = [r for charge, r in found
                    if date in charge and name in charge and charge.endswith(amount)]
            self.assertEqual(same, [rules], name)

    def test_sample_button(self):
        self.click_sample()
        self.check_flags(SAMPLE_FLAGS)

    def test_uploaded_sample(self):
        self.upload(SAMPLE.read_bytes())
        self.check_flags(SAMPLE_FLAGS)

    def test_different_file(self):
        self.upload(FAKE_CSV)
        self.check_flags(FAKE_FLAGS)

    def test_switch_between_file_and_sample(self):
        self.upload(FAKE_CSV)
        self.click_sample()
        self.check_flags(SAMPLE_FLAGS)
        self.upload(FAKE_CSV)
        self.check_flags(FAKE_FLAGS)

    def test_nothing_unusual(self):
        self.upload(NORMAL_CSV)
        self.check_flags([])
        self.assertEqual(find_boxes(self.page.main), [])
        self.assertEqual(len(self.page.dataframe[0].value), 4)

    def test_no_flags_for_wrong_file(self):
        self.upload(HEAD + "2026-06-01,Lidl,500.00\n2026-06-02,Lidl,banana\n")
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.error), 1)
        self.assertEqual(find_boxes(self.page.main), [])


if __name__ == "__main__":
    unittest.main()
