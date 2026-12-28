"""Task 4: sort payments into categories. Answers come from SPEC.md, work/tasks.md and the user's decisions."""
import csv
import io
import json
import unittest
from collections import Counter
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"

# Every shop in SPEC.md, typed here by hand.
SPEC_SHOPS = {
    "Maxi Market": "Food",
    "Lidl": "Food",
    "Wolt": "Food",
    "Glovo": "Food",
    "Coffee Corner": "Food",
    "Bean & Leaf Cafe": "Food",
    "Bolt": "Transport",
    "bus pass": "Transport",
    "Rent": "Rent",
    "Zara": "Shopping",
    "H&M": "Shopping",
    "Bookstore": "Shopping",
    "TechWorld Electronics": "Shopping",
    "Netflix": "Subscriptions",
    "Spotify": "Subscriptions",
    "Cloud Storage Plus": "Subscriptions",
    "StreamMax": "Subscriptions",
}

# The descriptions in the sample that are not exactly a shop name.
SAMPLE_CATEGORIES = {
    **SPEC_SHOPS,
    "Rent - November": "Rent",
    "Bolt ride": "Transport",
    "Monthly bus pass": "Transport",
    "StreamMax Premium": "Subscriptions",
    "Pharmacy": "Other",
    "Gym membership": "Other",
}

SAMPLE_COUNTS = {
    "Food": 21, "Transport": 10, "Rent": 1, "Shopping": 4, "Subscriptions": 4, "Other": 2,
}


class CategoriesTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()

    def shown_rows(self):
        """Return (description, category) for each payment in the list."""
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual([e.value for e in self.page.error], [])
        self.assertEqual(len(self.page.dataframe), 1)
        shown = self.page.dataframe[0].value
        return list(zip(shown["description"], shown["category"]))

    def upload(self, content):
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def check_descriptions(self, expected):
        """Upload a fake statement with these descriptions and compare the categories."""
        text = io.StringIO()
        writer = csv.writer(text)
        writer.writerow(["date", "description", "amount"])
        for description in expected:
            writer.writerow(["2026-05-01", description, "1.00"])
        self.upload(text.getvalue().encode("utf-8"))
        self.assertEqual(self.shown_rows(), list(expected.items()))

    def check_sample(self):
        rows = self.shown_rows()
        self.assertEqual(len(rows), 42)
        self.assertEqual(Counter(category for _, category in rows), SAMPLE_COUNTS)
        for description, category in rows:
            self.assertEqual(category, SAMPLE_CATEGORIES[description], description)
        # The category column must not be hidden.
        columns = json.loads(self.page.dataframe[0].proto.columns)
        self.assertFalse(columns.get("category", {}).get("hidden", False))
        self.assertEqual(self.page.metric[0].value, "$1,933.68")

    def test_sample_button(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()
        self.check_sample()

    def test_uploaded_sample(self):
        self.upload(SAMPLE.read_bytes())
        self.check_sample()

    def test_every_shop_in_spec(self):
        self.check_descriptions(SPEC_SHOPS)

    def test_capital_letters_do_not_matter(self):
        self.check_descriptions({shop.upper(): c for shop, c in SPEC_SHOPS.items()})
        self.check_descriptions({shop.lower(): c for shop, c in SPEC_SHOPS.items()})

    def test_name_anywhere_in_description(self):
        self.check_descriptions({f"Card 123 {s} City 9": c for s, c in SPEC_SHOPS.items()})
        self.check_descriptions({f"PAY*{s}, (May)": c for s, c in SPEC_SHOPS.items()})

    def test_part_of_a_word_does_not_count(self):
        # A letter touches the name, so the shop's name is not there as whole words.
        self.check_descriptions({f"x{s}": "Other" for s in SPEC_SHOPS})
        self.check_descriptions({f"{s}x": "Other" for s in SPEC_SHOPS})

    def test_tricky_names(self):
        self.check_descriptions({
            "Thunderbolt Cinema": "Other",
            "Parents gift": "Other",
            "Current account fee": "Other",
            "Rental car": "Other",
            "Bus ticket": "Other",       # only part of "bus pass"
            "Coffee House": "Other",     # only part of "Coffee Corner"
            "TechWorld": "Other",        # only part of "TechWorld Electronics"
            "Cloud Storage": "Other",    # only part of "Cloud Storage Plus"
            "Purple Teapot Shop": "Other",
            "BOLT.EU 0415": "Transport",
            "May rent": "Rent",
            "Netflix.com": "Subscriptions",
        })


if __name__ == "__main__":
    unittest.main()
