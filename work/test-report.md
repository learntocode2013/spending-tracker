# Test report

## Task 3: Clear message for a wrong file (try 1)

**Verdict: pass**

## Done means

I uploaded each file with Streamlit's test tool. A wrong file had to show one message with the right reason, no code error, and no total or list.

| Done means | Result | What the page said |
|---|---|---|
| A file with a missing column | pass | "Missing column: amount." I also tried it without `date` and without `description`. Each time it named the right column. |
| An empty file | pass | "This file is empty." Also for a file with only blank lines. |
| A file with column names but no payments | pass | "This file has column names, but no payments." |
| A file with a word where an amount should be | pass | "The amount on line 3 is not a number." The line number was right. |
| A file that is not really a CSV | pass | "This file is not a CSV text file. It may be a picture or another kind of file." I tried a real small PNG picture, and the first bytes of a JPG and a ZIP file. |
| After a wrong file, uploading `data/sample_statement.csv` still works | pass | After each wrong file in the new tests, the sample showed 42 payments and $1,933.68, and the message was gone. |

## The user's decisions

| Decision | Result | What the page said |
|---|---|---|
| A negative amount makes the file wrong | pass | "The amount on line 3 is negative." Tried with -5.00 and -0.01. |
| A missing date makes the file wrong | pass | "The date is missing on line 3." |
| A date that is not real makes the file wrong | pass | "The date on line 3 is not a real date in the form year-month-day, like 2026-11-30." Tried with February 30, February 29 in 2026, month 13, and a word. |

## Good files are not refused

Eight versions of a small fake file were accepted. By hand, 10.25 + 4.50 = 14.75, and the page showed 2 payments and $14.75 each time. The versions included Windows line ends, blank lines, a comma inside quote marks, accents, and a real leap day.

## Tasks 1 and 2 still work

All their tests pass: the sample button, 42 payments, $1,933.68, dollar signs, uploading a different file, the "Demo only" message, and not saving the upload.

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 23 tests ran, 23 passed.
- `tests/test_task1_sample_data.py`: 4 passed
- `tests/test_task2_upload.py`: 7 passed
- `tests/test_task3_wrong_file.py`: 12 passed (new)

I also checked that the new tests can fail. In temporary copies outside the project, I used the app from before this task, and a version with the negative amount and date checks weakened. The tests failed for both, as they should.

## Steps from the build notes

- **Start the app:** it started on a free port, and the page address and health check answered without errors. I then stopped it.
- **Upload the wrong files, then the sample:** all worked, using Streamlit's test tool.

## Not checked

- I did not look at the page or upload a file in a real browser. The uploads and clicks were simulated.

## Notes, not failures

No Done means or decision covers these.

1. **Wrong line number for a missing quote mark.** I opened a quote on line 2 of a 5-line file and never closed it. The message gave the right reason, a quote mark that is missing or in the wrong place, but said line 5. In a long file this could send the user to the wrong place. A small fix would be to leave out the line number in this message.
2. **Two stray quote marks can hide payments.** With one stray quote on line 2 and another on line 4, the app joined lines 2 to 4 into one payment. It showed 2 payments and $12.25 with no message, though the file had 4 payment lines worth $23.50. CSV files allow text in quotes to cover several lines, so this is hard to detect.
3. **An accented file saved in an older format** is refused with "It may be a picture or another kind of file." That part is not true for this file, but the advice to save it again as "CSV UTF-8" is right.
4. **A very long description** (140,000 letters) is refused with the quote mark message, which is the wrong reason. A real statement is very unlikely to have this.
5. **The Builder's question:** a payment with an empty description is accepted, and so is an amount of 0 (total $0.00). The user can decide if this is right.
6. **An amount written as `1_000`** is accepted as $1,000.00.

## Summary

**pass**: all Done means and both decisions are met, good files are accepted, tasks 1 and 2 still work, and all 23 tests pass.
