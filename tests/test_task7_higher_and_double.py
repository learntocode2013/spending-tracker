"""Task 7: much higher charges and double charges, and the final checks in SPEC.md.
All answers come from SPEC.md, work/tasks.md and the decisions in work/status.md,
or were worked out by hand.
"""
import json
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
HEAD = "date,description,amount\n"

LARGE = "large purchase"
HIGHER = "much higher than usual"
DOUBLE = "possible double charge"
NEW_SUB = "new subscription"
RULES = [LARGE, HIGHER, DOUBLE, NEW_SUB]

# The four unusual charges in SPEC.md: date, name, amount, reasons.
SAMPLE_FLAGS = [
    ("2026-11-19", "Wolt", "$21.40", [DOUBLE]),
    ("2026-11-22", "TechWorld Electronics", "$489.00", [LARGE]),
    ("2026-11-26", "Bolt ride", "$63.80", [HIGHER]),
    ("2026-11-27", "StreamMax Premium", "$19.99", [NEW_SUB]),
]

# A fake statement: 23 payments, $1,002.49 in total.
FAKE_CSV = HEAD + (
    # Lidl, 7 payments, median $10. The two of $300 break three rules, in one box.
    "2026-06-01,Lidl,10.00\n"
    "2026-06-02,Lidl,10.00\n"
    "2026-06-03,Lidl,10.00\n"
    "2026-06-04,Lidl,10.00\n"
    "2026-06-05,LIDL market,10.00\n"
    "2026-06-10,Lidl,300.00\n"
    "2026-06-10,card lidl,300.00\n"
    # Only 2 payments: never much higher.
    "2026-06-03,Zara,50.00\n"
    "2026-06-04,Zara,160.00\n"
    # $15.30 is exactly 3 x $5.10: normal.
    "2026-06-01,Blue Kite Shop,5.10\n"
    "2026-06-02,Blue Kite Shop,5.10\n"
    "2026-06-03,Blue Kite Shop,15.30\n"
    # One cent over 3 x $10.00: much higher.
    "2026-06-01,Tiny Bakery,10.00\n"
    "2026-06-02,Tiny Bakery,10.00\n"
    "2026-06-03,Tiny Bakery,30.01\n"
    # A new subscription, paid twice on one day: one box, two reasons.
    "2026-06-09,StreamMax,4.99\n"
    "2026-06-09,StreamMax,4.99\n"
    # Same amount on other days, or at another shop: no double charge.
    "2026-06-07,Toy Barn,12.00\n"
    "2026-06-08,Toy Barn,12.00\n"
    "2026-06-08,Book Barn,12.00\n"
    # Three times on one day: still one box.
    "2026-06-11,Glovo,7.00\n"
    "2026-06-11,Glovo,7.00\n"
    "2026-06-11,Glovo,7.00\n"
)
FAKE_FLAGS = [
    ("2026-06-10", "Lidl", "$300.00", [LARGE, HIGHER, DOUBLE]),
    ("2026-06-03", "Tiny Bakery", "$30.01", [HIGHER]),
    ("2026-06-09", "StreamMax", "$4.99", [DOUBLE, NEW_SUB]),
    ("2026-06-11", "Glovo", "$7.00", [DOUBLE]),
]


def statement(shop, amounts):
    """Make a fake file with one shop and one payment a day."""
    lines = [f"2026-07-{day:02},{shop},{amount}\n" for day, amount in enumerate(amounts, 1)]
    return HEAD + "".join(lines)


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


class PageTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=60).run()

    def upload(self, content):
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def click_sample(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()

    def check_flags(self, expected):
        """The page must show exactly these charges, each once, with these reasons."""
        self.assertEqual(len(self.page.exception), 0)
        boxes = find_boxes(self.page.main)
        self.assertEqual(len(boxes), len(expected), boxes)
        for date, name, amount, rules in expected:
            same = [box for box in boxes if date in box[0]
                    and name in box[0] and box[0].endswith(amount)]
            self.assertEqual(len(same), 1, (name, boxes))
            reasons = same[0][1:]
            text = "\n".join(reasons).lower()
            self.assertEqual([rule for rule in RULES if rule in text], rules)
            self.assertEqual(len(reasons), len(rules))  # no reason shown twice

    def check_totals(self, count, total):
        self.assertEqual(len(self.page.dataframe[0].value), count)
        self.assertEqual([m.value for m in self.page.metric], [total])


class HigherAndDoubleTest(PageTest):
    def test_different_file(self):
        self.upload(FAKE_CSV)
        self.check_flags(FAKE_FLAGS)
        # Payments shown in one box are all still in the list and the total.
        self.check_totals(23, "$1,002.49")

    def test_line_order_does_not_matter(self):
        lines = FAKE_CSV.splitlines()[1:]
        self.upload(HEAD + "\n".join(reversed(lines)) + "\n")
        self.check_flags([(d, "", a, r) for d, _, a, r in FAKE_FLAGS])

    def test_two_payments_are_never_much_higher(self):
        self.upload(statement("Tiny Bakery", ["1.00", "190.00"]))
        self.check_flags([])

    def test_just_over_three_times(self):
        self.upload(statement("Tiny Bakery", ["10.00", "10.00", "30.01"]))
        self.check_flags([("2026-07-03", "Tiny Bakery", "$30.01", [HIGHER])])

    def test_exactly_three_times(self):
        self.upload(statement("Tiny Bakery", ["10.00", "10.00", "30.00"]))
        self.check_flags([])

    def test_median_of_four_payments(self):
        # The median of 10, 10, 20 and 45 is 15, so the limit is $45.00.
        self.upload(statement("Tiny Bakery", ["10.00", "10.00", "20.00", "45.00"]))
        self.check_flags([])
        self.upload(statement("Tiny Bakery", ["10.00", "10.00", "20.00", "45.01"]))
        self.check_flags([("2026-07-04", "Tiny Bakery", "$45.01", [HIGHER])])

    def test_cents_at_the_exact_limit(self):
        # Shops with a typical price of $0.01 to $3.00, one price per shop.
        # Whole cents are used here, so the test itself has no rounding errors.
        def money(cents):
            return f"{cents // 100}.{cents % 100:02}"

        for extra, flagged in ((0, 0), (1, 300)):
            lines = []
            for cents in range(1, 301):
                shop = f"Stall {cents:03}"
                lines += [f"2026-08-01,{shop},{money(cents)}\n",
                          f"2026-08-02,{shop},{money(cents)}\n",
                          f"2026-08-03,{shop},{money(3 * cents + extra)}\n"]
            self.upload(HEAD + "".join(lines))
            self.assertEqual(len(self.page.exception), 0)
            boxes = find_boxes(self.page.main)
            self.assertEqual(len(boxes), flagged)
            for box in boxes:
                self.assertIn(HIGHER, box[1].lower())

    def test_same_amount_on_different_days(self):
        self.upload(statement("Tiny Bakery", ["10.00", "10.00"]))
        self.check_flags([])

    def test_same_shop(self):
        # SPEC.md shops: whole words, capital letters ignored (user's decision).
        self.upload(HEAD + "2026-07-01,WOLT 1,9.50\n2026-07-01,card wolt,9.5\n")
        self.check_flags([("2026-07-01", "WOLT 1", "$9.50", [DOUBLE])])
        # Other shops: the full descriptions must match.
        self.upload(HEAD + "2026-07-01,Gym,9.50\n2026-07-01,Gym north,9.50\n")
        self.check_flags([])


class SpecDoneMeansTest(PageTest):
    """Every check under "Done means" in SPEC.md."""

    def check_finished_page(self):
        self.check_totals(42, "$1,933.68")
        # Every payment has a category.
        categories = self.page.dataframe[0].value["category"].value_counts().to_dict()
        self.assertEqual(categories, {"Food": 21, "Transport": 10, "Rent": 1,
                                      "Shopping": 4, "Subscriptions": 4, "Other": 2})
        # There is a chart by category.
        charts = self.page.get("arrow_vega_lite_chart") or self.page.get("vega_lite_chart")
        self.assertEqual(len(charts), 1)
        self.assertIn("category", json.dumps(json.loads(charts[0].proto.spec)))
        # Four unusual charges, and nothing else.
        self.check_flags(SAMPLE_FLAGS)

    def test_uploaded_sample(self):
        self.upload(SAMPLE.read_bytes())
        self.check_finished_page()

    def test_sample_button(self):
        self.click_sample()
        self.check_finished_page()

    def test_wrong_file(self):
        for content in ("", "date,amount\n2026-07-01,5\n", HEAD,
                        HEAD + "2026-07-01,Lidl,abc\n", b"\x89PNG\r\n\x1a\n\x00\xff"):
            self.upload(content)
            self.assertEqual(len(self.page.exception), 0)
            self.assertEqual(len(self.page.error), 1)
            self.assertEqual(len(self.page.dataframe), 0)
            self.assertEqual(find_boxes(self.page.main), [])
        self.upload(SAMPLE.read_bytes())
        self.check_finished_page()


if __name__ == "__main__":
    unittest.main()
