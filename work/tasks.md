# Tasks

1. **Show the sample data**
   - **Goal:** Add a "Try the sample data" button. It reads `data/sample_statement.csv` and shows the total and a list of all payments.
   - **Done means:**
     - Clicking "Try the sample data" works without uploading a file.
     - The list shows 42 payments, each with its date, description and amount.
     - The total shows $1,933.68.
     - All amounts are shown in dollars ($).
   - **Depends on:** none
   - **Status:** done

2. **Upload a CSV file**
   - **Goal:** Let the user upload a CSV file with the columns `date,description,amount`, and show it the same way as the sample data.
   - **Done means:**
     - Uploading `data/sample_statement.csv` shows 42 payments and a total of $1,933.68.
     - Uploading a different fake file shows that file's payments and total, not the sample's.
     - The page says: "Demo only. Do not upload a real bank statement."
     - The code does not save the uploaded file.
   - **Depends on:** 1
   - **Status:** done

3. **Clear message for a wrong file**
   - **Goal:** When an uploaded file cannot be used, show a message in simple words that says what is wrong.
   - **Done means:**
     - Each of these fake files shows a message that says what is wrong, with no crash and no code error on the page:
       - a file with a missing column
       - an empty file
       - a file with column names but no payments
       - a file with a word where an amount should be
       - a file that is not really a CSV, such as a picture renamed to `.csv`
     - After a wrong file, uploading `data/sample_statement.csv` still works.
   - **Depends on:** 2
   - **Status:** done

4. **Sort payments into categories**
   - **Goal:** Give each payment one category, using the shop lists in `SPEC.md`, and show it in the payment list.
   - **Done means:**
     - Every payment in the list has exactly one category.
     - The sample data gives these counts: Food 21, Transport 10, Rent 1, Shopping 4, Subscriptions 4, Other 2.
     - "Pharmacy" and "Gym membership" are in Other.
     - "StreamMax Premium" is in Subscriptions, and "Bolt ride" is in Transport.
   - **Depends on:** 1
   - **Status:** done

5. **Chart by category**
   - **Goal:** Show a chart of how much was spent in each category, with the biggest first.
   - **Done means:**
     - With the sample data, the chart shows these amounts in this order: Rent $650.00, Shopping $580.15, Food $455.61, Transport $150.76, Other $49.20, Subscriptions $47.96.
     - The chart shows amounts in dollars ($).
     - The chart works for both the sample button and an uploaded file.
   - **Depends on:** 2, 4
   - **Status:** done

6. **Flag large purchases and new subscriptions**
   - **Goal:** Add an "Unusual charges" part to the page, with a short reason for each charge. Start with two rules: payments over $200 (except rent), and payments in Subscriptions that are not Netflix, Spotify or Cloud Storage Plus.
   - **Done means:**
     - TechWorld Electronics, $489.00, is flagged as a large purchase.
     - StreamMax Premium, $19.99, is flagged as a new subscription.
     - These two rules flag nothing else in the sample data. Rent ($650.00) is not flagged.
     - In a fake test file, a payment of exactly $200.00 is not flagged, and one of $200.01 is.
   - **Depends on:** 2, 4
   - **Status:** done

7. **Flag much higher charges and double charges**
   - **Goal:** Add the last two rules: payments more than 3 times the typical (median) amount for a shop that appears at least 3 times, and payments with the same shop, amount and day.
   - **Done means:**
     - Bolt ride, $63.80, is flagged as much higher than usual.
     - Wolt, $21.40, twice on November 19, is shown as one possible double charge.
     - In a fake test file, a shop that appears only 2 times is never flagged as much higher than usual.
     - In a fake test file, a shop with payments of $10.00, $10.00 and $30.01 on different days has the $30.01 flagged as much higher than usual. With $30.00 instead (exactly 3 times), it is not flagged.
     - In a fake test file, two payments with the same shop and amount on different days are not flagged as a double charge.
     - The sample data shows exactly four unusual charges, each with a short reason: TechWorld Electronics, Bolt ride, Wolt and StreamMax Premium.
     - Every check under "Done means" in `SPEC.md` passes on the finished page.
   - **Depends on:** 3, 5, 6
   - **Status:** done

8. **Match every screen to the app-style skill**
   - **Goal:** Check every screen against `.claude/skills/app-style/SKILL.md`, and fix only what does not match. The screens are: the start page, the results from the sample button, the results from an uploaded file, a file with nothing unusual, and a wrong file.
   - **Done means:**
     - `work/build-notes.md` lists each screen, what did not match, and what was fixed.
     - Every screen matches the skill, on a wide screen and on a phone (about 390 wide).
     - Nothing that already matched the skill was changed.
     - The sample file still gives 42 payments, $1,933.68, and the same four unusual charges.
     - All older tests still pass.
   - **Depends on:** 7
   - **Status:** done
