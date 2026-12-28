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

## Task 6: Flag large purchases and new subscriptions (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added the two rules from `SPEC.md` near the top of the file: the $200 limit and the list of known subscriptions.
  - Added `find_reasons`. It checks one payment and returns a list of reasons. An empty list means the payment is normal.
  - Added `show_unusual_charges`. It shows an "Unusual charges" part between the chart and the payment list. Each flagged payment has one box with its date, description, amount and every reason, so a payment that breaks two rules appears once.
  - If nothing is flagged, the page says "Nothing unusual was found in this file."
  - The sample button and uploaded files use the same functions.
- **How to try it:**
  1. Run `uv run streamlit run app.py`, open the page and click "Try the sample data". You should see two unusual charges: TechWorld Electronics $489.00 (large purchase) and StreamMax Premium $19.99 (new subscription).
  2. Upload `data/sample_statement.csv`. You should see the same two.
  3. Upload a fake file with payments of 200 and 200.01. Only the $200.01 payment should be flagged.
- **What I checked:**
  - The app starts and answers without errors, and all 36 existing tests pass.
  - With Streamlit's test tool, the button and the uploaded sample file both flagged only the two charges above. Rent was not flagged.
  - In a fake file, $200.00 and a $900 "Car rent" were not flagged, but $200.01 was. A "STREAMMAX" payment of $1,250.00 appeared once with both reasons. A $250 "netflix gift" was flagged only as large.
  - A fake file with one normal payment showed the "Nothing unusual" message.
  - I looked at a picture of the page in Chrome at a narrow size (500 wide), with the sample button counted as already pressed. The wide picture was taken before the page loaded, so I did not see the wide page.
- **Unsure about:**
  - With today's shop lists, only StreamMax can be flagged as a new subscription. Any other new service, such as "Hulu", goes in Other, so it is not flagged. This follows `SPEC.md`.
  - The app does not check if a subscription is really new to the user. Every StreamMax payment in a file is flagged.

## Task 7: Flag much higher charges and double charges (try 1)

- **Files changed:** `app.py`
- **What changed and why:**
  - Added the limits for the "much higher" rule near the top of the file: more than 3 times the typical amount, and at least 3 payments at the shop.
  - Added `find_shop`. It returns the shop's name from `SPEC.md`, or the full description for other shops, as the user decided.
  - Added the two new rules to `find_reasons`. The amounts are compared as exact decimal numbers (the small helper `exact`), so tiny rounding errors cannot flag a payment of exactly 3 times the typical amount.
  - `show_unusual_charges` now groups payments with the same day, shop and amount. Each group gets one box with every reason, and the reason says "twice", "3 times" and so on. If the group is also large, much higher or a new subscription, those reasons are in the same box.
  - If the payments in a double charge are written differently, such as "WOLT 1" and "card wolt", the box shows both names with a "/" between them.
- **How to try it:**
  1. Run `uv run streamlit run app.py`, open the page and click "Try the sample data". You should see "Unusual charges (4)": Wolt $21.40 (twice on this day), TechWorld Electronics $489.00, Bolt ride $63.80 and StreamMax Premium $19.99.
  2. Upload `data/sample_statement.csv`. You should see the same four.
  3. Upload a fake file with payments of 10, 10 and 30.01 at one shop on different days. Only the $30.01 should be flagged. Change it to 30.00, and nothing should be flagged.
- **What I checked:**
  - The app starts and answers without errors, and all 42 existing tests pass.
  - With Streamlit's test tool, I tried fake files for each "Done means" point, and each gave the right result. I also tried 399 made-up shops, each with one payment of exactly 3 times its usual price. None was flagged.
  - Two $300.00 payments at Lidl on one day, after five of $10.00, appeared as one box with three reasons.
  - In a real browser (Chrome, without a window), I clicked the sample button, and in separate visits uploaded the sample file and a wrong file.
  - Every point under "Done means" in `SPEC.md` was met: 42 payments and $1,933.68, a category for every payment, the chart, exactly the four unusual charges, and a clear message for a wrong file.
- **Unsure about:**
  - For shops not in `SPEC.md`, the full descriptions must be exactly the same, including capital letters. So "Gym" and "GYM" count as two shops. The decision does not say if capital letters matter here.
  - All descriptions with the word "rent" count as one shop, so "Car rent" and "May rent" are compared with each other. `SPEC.md` excludes rent only from the large purchase rule, so the two new rules can flag rent.
  - The typical amount is worked out from all payments at the shop, including the one being checked. This follows the $10.00, $10.00, $30.01 example.
  - Two real purchases of the same price on one day, such as two bus tickets, are also flagged. That is why the page says "possible".
