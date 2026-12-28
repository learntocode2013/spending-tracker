# Spending Tracker: Version 1 Spec

## Problem
Students don't know where their money goes each month.

## Users
Students and young professionals who download their bank statement as a CSV file.

## Must-have features
1. **Upload a CSV file** with three columns: `date,description,amount`. A wrong file shows a clear message. A "Try the sample data" button works without uploading.
2. **Sort each payment into one category:**
   - Food: Maxi Market, Lidl, Wolt, Glovo, Coffee Corner, Bean & Leaf Cafe
   - Transport: Bolt, bus pass
   - Rent
   - Shopping: Zara, H&M, Bookstore, TechWorld Electronics
   - Subscriptions: Netflix, Spotify, Cloud Storage Plus, StreamMax
   - Other: everything else
3. **Show where the money went:** the total, a chart by category (biggest first), and a list of all payments. Amounts are shown in dollars ($).
4. **Flag unusual charges**, with a short reason for each:
   - Large purchase: over $200, except rent
   - Much higher than usual: more than 3 times the typical (median) amount for that shop, if it appears at least 3 times
   - Possible double charge: same shop, same amount, same day
   - New subscription: a payment in the Subscriptions category that is not Netflix, Spotify or Cloud Storage Plus

## Not in version 1
- Connecting to a bank
- User accounts and logins
- A mobile app
- Budgets or savings goals
- Other file types and layouts
- AI sorting
- Saved history or comparing months
- Changing categories on screen

## Tech choices
- Python with Streamlit for the page.
- uv to install packages and run the code.
- Streamlit Community Cloud to put it online for free.
- Only fake sample data. Online, uploaded files go to Streamlit's server, so the page says: "Demo only. Do not upload a real bank statement." Our code does not save uploaded files.

## Done means
Using `data/sample_statement.csv`:
- [ ] I can upload the file and see 42 payments with a total of $1,933.68.
- [ ] Every payment has a category, and there is a chart by category.
- [ ] Four unusual charges are flagged, and nothing else:
  - TechWorld Electronics, $489.00: large purchase
  - Bolt ride, $63.80: much higher than usual
  - Wolt, $21.40, twice on November 19: possible double charge
  - StreamMax Premium, $19.99: new subscription
- [ ] A wrong file shows a clear message instead of crashing.
