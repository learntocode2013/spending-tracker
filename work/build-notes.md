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

## Task 3: Clear message for a wrong file (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added `read_statement`. It reads an uploaded file line by line and checks it. Two small helpers, `read_date` and `read_amount`, check one value each.
  - If something is wrong, the page shows a red message starting with "This file cannot be used." and then the reason. No total or list is shown for that file.
  - Problems it explains: a missing or repeated column, an empty file, column names but no payments, a missing amount or one that is not a number, a file that is not a CSV text file, a line with too many or too few values, and a misplaced quote mark.
  - From the user's decisions: a negative amount, a missing date, or a date that is not real also makes the file wrong.
  - Where it helps, the message gives the line number. Only the first problem in the file is shown.
- **How to try it:**
  1. Run `uv run streamlit run app.py` and open the page.
  2. Upload a fake file with the word `abc` as an amount. You should see a message with the line number.
  3. Do the same with an empty file, or a picture renamed to `.csv`. Each should show its own message.
  4. Upload `data/sample_statement.csv`. You should see 42 payments and a total of $1,933.68.
- **What I checked:**
  - The app starts and answers without errors, and all 11 existing tests pass.
  - With Streamlit's test tool, I uploaded 23 wrong fake files, including every kind listed in the task. Each showed one message and no code error. After each one, the sample file still gave 42 payments and $1,933.68.
  - Six unusual but usable files were accepted, such as one with blank lines and one with a comma inside quote marks. I did not look at the page in a real browser.
- **Unsure about:**
  - Dates must be year-month-day, like 2026-11-30. A date like 30/11/2026 is refused, because `SPEC.md` allows only one layout.
  - Extra columns are now ignored. Before, they were shown in the list.
  - A payment with an empty description, or an amount of 0, is accepted. No decision covers these.

## Task 4: Sort payments into categories (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added the shop lists from `SPEC.md` near the top of the file.
  - Added `find_category`, which gives a payment one category. A small helper, `has_shop_name`, looks for the shop's name as whole words anywhere in the description and ignores capital letters, as the user decided. If no shop matches, the category is Other.
  - The payment list now has a fourth column, `category`. The sample button and uploaded files use the same function, so both show it.
- **How to try it:**
  1. Run `uv run streamlit run app.py`, open the page and click "Try the sample data". The list should have a `category` column. "Pharmacy" should be in Other, and "Bolt ride" in Transport.
  2. Upload `data/sample_statement.csv`. You should see the same categories.
- **What I checked:**
  - The app starts and answers without errors, and all 23 existing tests pass. The new column did not break any of them.
  - With Streamlit's test tool, the button and the uploaded sample file both gave Food 21, Transport 10, Rent 1, Shopping 4, Subscriptions 4, Other 2. The total is still $1,933.68.
  - I uploaded a fake file with 20 tricky names. For example, "BOLT RIDE" is Transport and "Card 12 h&m Store" is Shopping, but "Thunderbolt" and "Parents" are Other. I did not look at the page in a real browser.
- **Unsure about:**
  - If a description names shops from two categories, such as "Bolt gift for Zara", the first category in the `SPEC.md` order is used (here Transport). No decision covers this.
  - Any description with the word "rent" is in Rent, so "Car rent" is too. This follows the whole-word decision. It matters for task 6, because rent is never flagged as a large purchase.
  - A name written differently, such as "H & M" with spaces or "Bean and Leaf Cafe", goes in Other.

## Task 5: Chart by category (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added `show_category_chart`. It adds up the payments in each category and draws one bar per category, between the total and the payment list.
  - Charts sort names by the alphabet by default. So the code gives the chart the order itself, worked out from the file's own totals, with the biggest first.
  - The exact amount is written next to each bar, like $650.00. The scale under the chart is in dollars too.
  - The sample button and uploaded files use the same function, so both show the chart.
- **How to try it:**
  1. Run `uv run streamlit run app.py`, open the page and click "Try the sample data". From top to bottom you should see Rent $650.00, Shopping $580.15, Food $455.61, Transport $150.76, Other $49.20, Subscriptions $47.96.
  2. Upload `data/sample_statement.csv`. You should see the same chart.
  3. Upload a different fake file. The bars, amounts and order should follow that file.
- **What I checked:**
  - The app starts and answers without errors, and all 30 existing tests pass.
  - I opened the page in a real browser (Chrome, without a window) and looked at pictures of it. The sample button gave the amounts and order above, on a wide and a narrow screen.
  - In the same browser I uploaded a fake file where Subscriptions was the biggest. The chart showed Subscriptions first. Files with one category, or with only $0.00 payments, also worked.
  - With Streamlit's test tool, the uploaded sample file gave the same chart data and order as the button.
- **Unsure about:**
  - The chart uses `altair`. It is already installed because Streamlit needs it, so nothing was installed. Like `pandas`, it is not listed by itself in `pyproject.toml`.
  - A category with no payments in the file is not shown in the chart.
