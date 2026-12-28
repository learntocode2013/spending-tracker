# Test report

## Task 2: Upload a CSV file (try 1)

**Verdict: pass**

## Done means

| Done means | Result | How I checked it |
|---|---|---|
| Uploading `data/sample_statement.csv` shows 42 payments and a total of $1,933.68. | pass | A simulated upload showed 42 payments and $1,933.68. |
| Uploading a different fake file shows that file's payments and total, not the sample's. | pass | I made a fake file with 4 payments. By hand, 12.50 + 7.25 + 1000.00 + 0.05 = 1019.80. The page showed those 4 payments and $1,019.80, even when the file was named `sample_statement.csv`. |
| The page says: "Demo only. Do not upload a real bank statement." | pass | The exact words were there when the page opened, after an upload, and after clicking the sample button. |
| The code does not save the uploaded file. | pass | I read `app.py`: it only reads the file from memory. A test also watched every file Python opened for writing during an upload. Nothing was written, not counting Python's own compiled files (`.pyc`). |

## Task 1 still works

| Done means | Result | How I checked it |
|---|---|---|
| "Try the sample data" works without uploading. | pass | A simulated click with no upload showed the list. |
| 42 payments, each with date, description and amount. | pass | All 42 rows matched the sample file. |
| The total shows $1,933.68. | pass | Read from the page. |
| All amounts are shown in dollars ($). | pass | The total has a $ sign, and the amount column is set to show $ and two decimals. I checked the setting, not the drawn list. |

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 11 tests ran, 11 passed.
- `tests/test_task1_sample_data.py`: 4 passed
- `tests/test_task2_upload.py`: 7 passed

There were no older tests. Both files are new.

I also checked that the tests can fail. In temporary copies outside the project, I made one app that saves the upload and one that always shows the sample. The tests failed for both, as they should.

## Steps from the build notes

- **Start the app:** it started on a free port, and the page address and health check both answered without errors. I then stopped it.
- **Upload the sample, upload a fake file, click the sample button:** all worked, using Streamlit's test tool.

## Not checked

- I did not look at the page or upload a file in a real browser. The clicks and uploads were simulated.

## Notes, not failures

- If a file is uploaded and the sample button is clicked, the page does not say which one it is showing. The Builder noted this too. No Done means asks for it.
- Clear messages for wrong files are task 3, so I did not test them.

## Summary

**pass**: all four Done means are met, task 1 still works, and all 11 tests pass.
