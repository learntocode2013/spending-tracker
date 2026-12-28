"""Task 2: upload a CSV file. All answers come from SPEC.md and work/tasks.md."""
import os
import sys
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

PROJECT = Path(__file__).resolve().parent.parent
APP = PROJECT / "app.py"
SAMPLE = PROJECT / "data" / "sample_statement.csv"
WARNING = "Demo only. Do not upload a real bank statement."

# A small fake statement. By hand: 12.50 + 7.25 + 1000.00 + 0.05 = 1019.80
FAKE_ROWS = [
    ("2026-03-02", "Purple Teapot Shop", 12.50),
    ("2026-03-03", "Moon Taxi", 7.25),
    ("2026-03-04", "Castle Hire", 1000.00),
    ("2026-03-05", "Tiny Sweet", 0.05),
]
FAKE_CSV = (
    b"date,description,amount\n"
    b"2026-03-02,Purple Teapot Shop,12.50\n"
    b"2026-03-03,Moon Taxi,7.25\n"
    b"2026-03-04,Castle Hire,1000.00\n"
    b"2026-03-05,Tiny Sweet,0.05\n"
)

# This hook notes every file opened for writing while "watching" is on.
watching = False
written = []


def note_writes(event, args):
    if not watching or event != "open":
        return
    path, mode, flags = args
    can_write = os.O_WRONLY | os.O_RDWR | os.O_CREAT
    if (mode and any(c in mode for c in "wax+")) or (flags or 0) & can_write:
        written.append(str(path))


sys.addaudithook(note_writes)


class UploadTest(unittest.TestCase):
    def setUp(self):
        self.page = AppTest.from_file(str(APP), default_timeout=30).run()

    def upload(self, name, content):
        self.page.file_uploader[0].set_value((name, content, "text/csv")).run()

    def click_sample(self):
        [b for b in self.page.button if b.label == "Try the sample data"][0].click().run()

    def check_sample_shown(self):
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.dataframe[0].value), 42)
        self.assertEqual([m.value for m in self.page.metric], ["$1,933.68"])

    def check_fake_shown(self):
        self.assertEqual(len(self.page.exception), 0)
        self.assertEqual(len(self.page.dataframe), 1)
        shown = self.page.dataframe[0].value
        rows = [
            (str(d), s, float(a))
            for d, s, a in zip(shown["date"], shown["description"], shown["amount"])
        ]
        self.assertEqual(rows, FAKE_ROWS)
        self.assertEqual([m.value for m in self.page.metric], ["$1,019.80"])

    def test_upload_sample_file(self):
        self.upload("sample_statement.csv", SAMPLE.read_bytes())
        self.check_sample_shown()

    def test_upload_different_file(self):
        self.upload("fake.csv", FAKE_CSV)
        self.check_fake_shown()

    def test_file_name_does_not_matter(self):
        # A different file with the sample's name must still show its own payments.
        self.upload("sample_statement.csv", FAKE_CSV)
        self.check_fake_shown()

    def test_file_still_shown_when_page_runs_again(self):
        self.upload("fake.csv", FAKE_CSV)
        self.page.run()
        self.check_fake_shown()

    def test_switch_between_files_and_sample(self):
        self.upload("fake.csv", FAKE_CSV)
        self.click_sample()
        self.check_sample_shown()
        self.upload("fake.csv", FAKE_CSV)
        self.check_fake_shown()
        self.upload("sample_statement.csv", SAMPLE.read_bytes())
        self.check_sample_shown()

    def test_warning_is_always_on_the_page(self):
        self.assertIn(WARNING, [w.value for w in self.page.warning])
        self.upload("fake.csv", FAKE_CSV)
        self.assertIn(WARNING, [w.value for w in self.page.warning])
        self.click_sample()
        self.assertIn(WARNING, [w.value for w in self.page.warning])

    def test_uploaded_file_is_not_saved(self):
        global watching
        written.clear()
        watching = True
        try:
            # First prove that the hook notices writing.
            with open(os.devnull, "w"):
                pass
            self.assertEqual(written, [os.devnull])
            written.clear()
            self.upload("fake.csv", FAKE_CSV)
        finally:
            watching = False
        self.check_fake_shown()
        # Python may save its own compiled files (.pyc). Those are not the upload.
        others = [p for p in written if ".pyc" not in p]
        self.assertEqual(others, [])


if __name__ == "__main__":
    unittest.main()
