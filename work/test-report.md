# Test report

## Task 5: Chart by category (try 1)

**Verdict: pass**

## Done means

I checked the page in two ways: with Streamlit's test tool, and in Chrome without a window, where I looked at pictures of the drawn chart.

| Done means | Result | How I checked it |
|---|---|---|
| With the sample data, the chart shows Rent $650.00, Shopping $580.15, Food $455.61, Transport $150.76, Other $49.20, Subscriptions $47.96, in this order | pass | The tests check the amounts and the order setting of the chart. In Chrome, the bars were drawn in this order from top to bottom, with these amounts next to them. I also added up the sample file without the app and got the same amounts. |
| The chart shows amounts in dollars ($) | pass | In Chrome, the amounts next to the bars and on the scale all had a dollar sign. |
| The chart works for both the sample button and an uploaded file | pass | In Chrome, the button and the uploaded sample file showed the same chart. A different fake file showed its own chart. |

## The different fake file

I made a statement with 10 payments and added up the answers by hand. Its order is different from the sample, the alphabet and the order in the file.

The chart showed what I expected: Shopping $1,234.56, Subscriptions $200.30, Transport $150.50, Food $75.00, Other $60.10, Rent $55.05. The total was $1,775.51. So the answers are not written into the code.

## Tasks 1 to 4 still work

All their 30 tests pass.

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 36 tests ran, 36 passed.
- `tests/test_task1_sample_data.py`: 4 passed
- `tests/test_task2_upload.py`: 7 passed
- `tests/test_task3_wrong_file.py`: 12 passed
- `tests/test_task4_categories.py`: 7 passed
- `tests/test_task5_chart.py`: 6 passed (new)

I also checked that the new tests can fail. I used five temporary copies outside the project: the app from before this task, one sorted by the alphabet, one with the smallest first, one with the sample's order written into the code, and one without dollar signs. Some tests failed for each copy, as they should.

## Steps from the build notes

1. **Click the sample button:** done in Chrome, on a wide and a narrow screen. The amounts and order were correct on both.
2. **Upload the sample file:** done in Chrome. It showed the same chart.
3. **Upload a different fake file:** done in Chrome. The bars, amounts and order followed that file.

I stopped the app and the Chrome I started.

## Not checked

- The small box that should appear when you point at a bar. No Done means asks for it.
- Other browsers, such as Safari and Firefox.
- Switching between an uploaded file and the sample button was checked with the test tool, not in Chrome.

## Notes, not failures

No Done means, `SPEC.md` rule or decision covers these.

1. A category with no payments in the file is not shown in the chart.
2. In the payment list, an amount over $1,000 has no comma ($1234.56), but the chart and the total do ($1,234.56). The list was already like this before this task.
3. The name of the first bar is drawn a few pixels lower than its bar. It is still easy to read.

## Summary

**pass**: every Done means is met, both in the tests and in the drawn page. Tasks 1 to 4 still work, and all 36 tests pass.
