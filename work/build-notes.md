# Build notes

_The Builder writes here after each task._

## Task 1: Show the sample data (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added a "Try the sample data" button. Clicking it reads `data/sample_statement.csv`, so no upload is needed.
  - Added a small function, `show_payments`, that shows the total and the list of all payments. Amounts are shown in dollars.
  - Removed the old "Hello! The page works." line, because the page now has real content.
- **How to try it:** Run `uv run streamlit run app.py`, open the page and click "Try the sample data". You should see a total of $1,933.68 and 42 payments.
- **What I checked:**
  - The app starts and answers without errors.
  - A simulated click on the button gave a total of $1,933.68 and 42 payments with date, description and amount. I did not look at the page in a real browser.
- **Unsure about:** The code uses `pandas` to read the file. It is already installed because Streamlit needs it, so nothing was installed. It is not listed by itself in `pyproject.toml`.

## Task 2: Upload a CSV file (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added a box for uploading a CSV file. The file is shown with the same function as the sample data, so the total and the list look the same.
  - Added the message "Demo only. Do not upload a real bank statement." It is always on the page.
  - The code reads the uploaded file from memory and never writes it to disk.
  - The "Try the sample data" button still works. If a file is uploaded and the button is clicked, the page shows the sample data. Uploading another file shows that file.
- **How to try it:**
  1. Run `uv run streamlit run app.py` and open the page. Check the "Demo only" message.
  2. Upload `data/sample_statement.csv`. You should see 42 payments and a total of $1,933.68.
  3. Upload a different fake file with the columns `date,description,amount`. You should see that file's payments and total.
  4. Click "Try the sample data". You should see the sample data again.
- **What I checked:**
  - The app starts and answers without errors.
  - With Streamlit's test tool, I simulated steps 1 to 4. The sample file gave 42 payments and $1,933.68. A fake file with 2 payments gave 2 payments and $1,010.50. I did not look at the page in a real browser.
- **Unsure about:**
  - A wrong file can still show a code error on the page. That is task 3, so I did not build it here.
  - If a file is uploaded and the sample button is clicked, the page does not say which of the two it is showing. To go back to the uploaded file, upload it again.
