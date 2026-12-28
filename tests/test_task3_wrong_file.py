"""Task 3: clear message for a wrong file. Answers come from work/tasks.md and the user's decisions."""
import struct
import unittest
import zlib
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
HEAD = "date,description,amount\n"
GOOD = "2026-04-01,Blue Kite Shop,10.25\n"


def small_picture():
    """Make a real 1x1 PNG picture."""
    def part(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return (
        b"\x89PNG\r\n\x1a\n"
        + part(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + part(b"IDAT", zlib.compress(b"\0\xff\0\0"))
        + part(b"IEND", b"")
    )


class WrongFileTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()

    def upload(self, content):
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.page.file_uploader[0].set_value(("fake.csv", content, "text/csv")).run()

    def check_refused(self, content, *words):
        """One message with the expected words, no crash, no payments. Then the sample works."""
        self.upload(content)
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.error), 1)
        message = self.page.error[0].value.lower()
        for word in words:
            self.assertIn(word, message)
        for code_word in ("traceback", "error:", "exception", "nan"):
            self.assertNotIn(code_word, message)
        self.assertEqual(len(self.page.dataframe), 0)
        self.assertEqual(len(self.page.metric), 0)

        self.upload(SAMPLE.read_bytes())
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.error), 0)
        self.assertEqual(len(self.page.dataframe[0].value), 42)
        self.assertEqual(self.page.metric[0].value, "$1,933.68")

    def check_accepted(self, content, count, total):
        self.upload(content)
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual([e.value for e in self.page.error], [])
        self.assertEqual(len(self.page.dataframe[0].value), count)
        self.assertEqual(self.page.metric[0].value, total)

    # The five kinds of wrong file in the Done means.
    def test_missing_column(self):
        rows = {
            "date": "description,amount\nBlue Kite Shop,10.25\n",
            "description": "date,amount\n2026-04-01,10.25\n",
            "amount": "date,description\n2026-04-01,Blue Kite Shop\n",
        }
        for name, content in rows.items():
            with self.subTest(missing=name):
                self.check_refused(content, f"missing column: {name}.")

    def test_empty_file(self):
        for content in ("", "\n\n", "  \n"):
            with self.subTest(content=content):
                self.check_refused(content, "empty")

    def test_no_payments(self):
        for content in (HEAD, HEAD.strip(), HEAD + "\n\n"):
            with self.subTest(content=content):
                self.check_refused(content, "no payments")

    def test_word_as_amount(self):
        # The wrong amount is on line 3.
        for word in ("banana", "nan", "inf", "12 euros"):
            with self.subTest(word=word):
                self.check_refused(
                    HEAD + GOOD + f"2026-04-02,Moon Taxi,{word}\n", "amount", "line 3", "not a number"
                )

    def test_not_really_a_csv(self):
        files = {
            "png": small_picture(),
            "jpg start": b"\xff\xd8\xff\xe0\x00\x10JFIF\x00",
            "zip start": b"PK\x03\x04\x14\x00\x00\x00",
        }
        for name, content in files.items():
            with self.subTest(kind=name):
                self.check_refused(content, "not a csv", "picture")

    # The user's two decisions.
    def test_negative_amount(self):
        for amount in ("-5.00", "-0.01"):
            with self.subTest(amount=amount):
                self.check_refused(
                    HEAD + GOOD + f"2026-04-02,Refund,{amount}\n", "amount", "line 3", "negative"
                )

    def test_missing_date(self):
        for date in ("", "  "):
            with self.subTest(date=date):
                self.check_refused(
                    HEAD + GOOD + f"{date},Moon Taxi,4.00\n", "date is missing", "line 3"
                )

    def test_impossible_date(self):
        # 2026 is not a leap year, so it has no February 29.
        for date in ("2026-02-30", "2026-02-29", "2026-13-01", "hello"):
            with self.subTest(date=date):
                self.check_refused(
                    HEAD + GOOD + f"{date},Moon Taxi,4.00\n", "line 3", "not a real date"
                )

    # Other wrong files.
    def test_missing_amount(self):
        self.check_refused(HEAD + "2026-04-01,Blue Kite Shop,\n", "amount is missing", "line 2")

    def test_too_few_or_many_values(self):
        self.check_refused(HEAD + "2026-04-01,Blue Kite Shop\n", "line 2", "comma")
        self.check_refused(HEAD + "2026-04-01,Blue, Kite,1.00\n", "line 2", "comma")

    def test_sample_button_works_after_wrong_file(self):
        self.upload("")
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()
        self.assertEqual(len(self.page.error), 0)
        self.assertEqual(self.page.metric[0].value, "$1,933.68")

    # Good files must not be refused.
    def test_good_files(self):
        two = HEAD + GOOD + "2026-04-02,Moon Taxi,4.50\n"  # 10.25 + 4.50 = 14.75
        files = {
            "plain": two,
            "Windows line ends": two.replace("\n", "\r\n"),
            "no last line end": two.strip(),
            "Excel UTF-8 mark": "\ufeff" + two,
            "blank lines": two.replace("\n", "\n\n"),
            "comma in quotes": two.replace("Moon Taxi", '"Moon, Taxi"'),
            "accents": two.replace("Moon", "M\u00f6\u00f6n"),
            "leap day": two.replace("2026-04-02", "2028-02-29"),
        }
        for name, content in files.items():
            with self.subTest(kind=name):
                self.check_accepted(content, 2, "$14.75")


if __name__ == "__main__":
    unittest.main()
