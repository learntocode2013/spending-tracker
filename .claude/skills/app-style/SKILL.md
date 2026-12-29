---
name: app-style
description: How every screen in the Spending Tracker should look and sound. Use it whenever a task adds or changes something the user sees.
---

# App style

The readers are students and young professionals, not bank experts. `SPEC.md` decides what the app does. This skill decides how it looks and sounds.

## Layout
- Keep one page, in this order: title, warning, upload box, "Try the sample data" button, results.
- Show results in this order: total, chart by category, unusual charges, all payments.
- Give each result section an `st.subheader`. Put the count in brackets for lists: "Unusual charges (4)".
- Use Streamlit's own parts and default colors. No custom CSS or HTML.
- Check that everything fits on a wide screen and on a phone (about 390 wide).

## Words
- Use short sentences and everyday words. Write "payment", not "transaction".
- Start titles, labels and buttons with one capital letter: "Spending by category".
- Stay calm. Flags are hints, so write "Possible double charge", not "Fraud".
- No jokes, blame, emojis or exclamation marks.

## Numbers and dates
- Show money in dollars with two decimals, and a comma for thousands: $1,933.68.
- A limit from `SPEC.md` can be a whole number: "over $200".
- Write dates as year-month-day: 2026-11-30.
- Sort the chart with the biggest category first, and write the amount next to each bar.

## Messages
- **Wrong file:** use `st.error`. Start with "This file cannot be used." Then say what is wrong, on which line if known, and how to fix it if that helps.
- **Unusual charge:** one bordered box per charge, with the date, shop and amount first. Below, give each reason its own line: the name of the rule, a colon, then why.
- **Nothing to show:** say so in one sentence: "Nothing unusual was found in this file."
- Show text from the file with `st.text`, so symbols like * and $ appear as they are.

## Examples
**Good:** "This file cannot be used. The amount on line 2 is not a number. Use only digits and a dot, like 12.50."
It says what is wrong, where, and how to fix it.

**Bad:** "ValueError: Invalid transaction data!!!"
It uses code words, does not say where the problem is, and sounds alarming.

## Never
- Never remove, hide or reword the warning: "Demo only. Do not upload a real bank statement."
- Never show a code error to the user.
- Never flag a charge without a reason.
- Never ask for real bank data, passwords or personal details.
- Never add a screen, button or text for something under "Not in version 1" in `SPEC.md`.
