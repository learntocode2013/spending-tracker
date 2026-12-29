---
name: app-style
description: How every screen in the Spending Tracker should look and sound, also on a phone. Use it whenever a task adds, changes, or checks a page, a button, a color, or a message. Not for changes to calculations or data.
---

# App style

## Colors
- Use Streamlit's default colors. No custom theme, CSS or HTML.
- Yellow box (`st.warning`): only for the demo warning.
- Red box (`st.error`): only for a file that cannot be used.
- Unusual charges: a plain box with a border, not red. They are hints, not errors.
- Chart: all bars in the same default blue, with the amounts in gray.
- Never let color alone carry the meaning. Always say it in words too.

## Layout
- Keep one page, in this order: title, warning, upload box, "Try the sample data" button, results.
- Show results in this order: total, chart by category, unusual charges, all payments.
- Chart: biggest category first, with the amount next to each bar.
- Unusual charge: one box each, with the date, shop and amount first, then each reason on its own line.
- Phone: check the page at about 390 pixels wide. Text must wrap, and nothing may be cut off or overlap. The payment list may scroll inside its box.

## Fonts
- Use Streamlit's default font and sizes everywhere.
- Page name: `st.title`, once. Each result section: `st.subheader`. The total: `st.metric`.
- Show text from the file with `st.text`, so symbols like * and $ appear as they are.
- No words in all capitals, except short names like CSV.

## Words
- Use short, calm sentences and everyday words. Write "payment", not "transaction".
- Start titles, labels and buttons with one capital letter: "Spending by category".
- Put the count in list titles: "Unusual charges (4)".
- Money: dollars, two decimals and a comma for thousands, like $1,933.68. Limits can be whole numbers: "over $200".
- Dates: year-month-day, like 2026-11-30.
- Wrong file: start with "This file cannot be used." Then say what is wrong, on which line if known, and how to fix it if that helps.
- Unusual charge: the name of the rule, a colon, then why: "Large purchase: this is over $200."

## Example
- **Good:** "This file cannot be used. The amount on line 2 is not a number. Use only digits and a dot, like 12.50." It says what is wrong, where, and how to fix it.
- **Bad:** "ValueError: INVALID TRANSACTION DATA!!!" It uses code words and capitals, sounds alarming, and does not help.

## Never
- Never remove, hide or reword the warning: "Demo only. Do not upload a real bank statement."
- Never show a code error to the user.
- Never flag a charge without a reason.
- Never use emojis, jokes, blame or exclamation marks.
- Never ask for real bank data, passwords or personal details.
- Never add anything on screen for a feature under "Not in version 1" in `SPEC.md`.
