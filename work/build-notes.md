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
