# Test report

## Task 6: Flag large purchases and new subscriptions (try 1)

**Verdict: pass**

## Done means

I checked the page in two ways: with Streamlit's test tool, and in Chrome without a window, where I looked at pictures of the page.

| Done means | Result | How I checked it |
|---|---|---|
| TechWorld Electronics, $489.00, is flagged as a large purchase | pass | With the sample button and the uploaded sample file, its box says "Large purchase: this is over $200." |
| StreamMax Premium, $19.99, is flagged as a new subscription | pass | With the button and the upload, its box says "New subscription: not one of the usual ones (Netflix, Spotify, Cloud Storage Plus)." |
| These two rules flag nothing else in the sample data. Rent ($650.00) is not flagged | pass | The page shows only those two boxes. Rent, Bolt ride $63.80 and Wolt $21.40 are not flagged. The last two belong to task 7. |
| In a fake test file, $200.00 is not flagged, and $200.01 is | pass | I uploaded a fake file with both amounts. Only $200.01 was flagged, as a large purchase. |

## The user's decisions

| Decision | Result | How I checked it |
|---|---|---|
| A payment that breaks two rules is shown once, with both reasons | pass | A fake StreamMax Premium payment of $250.00 had one box with both reasons. |
| Shop names are whole words, and capital letters do not matter | pass | "card 12 STREAMMAX basic" was flagged as a new subscription. "StreamMaxi" was not. "SPOTIFY" and "netflix gift" counted as known subscriptions. |
| Rent is never flagged as a large purchase, even "Car rent" | pass | "April RENT" $1,200.00 and "Car rent" $900.00 were not flagged. "Parents gift" $300.00 was flagged, because "Parents" is not the word "rent". |

## The fake files

- **12 payments:** by hand, I expected 6 flagged charges and a total of $4,663.48. The page showed exactly those 6, each with the right reason, and that total. So the answers are not written into the code.
- **4 normal payments:** nothing was flagged, and the page said "Nothing unusual was found in this file."

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 42 tests ran, 42 passed. Tasks 1 to 5 still work.
- `tests/test_task1_sample_data.py`: 4 passed
- `tests/test_task2_upload.py`: 7 passed
- `tests/test_task3_wrong_file.py`: 12 passed
- `tests/test_task4_categories.py`: 7 passed
- `tests/test_task5_chart.py`: 6 passed
- `tests/test_task6_unusual.py`: 6 passed (new)

I also checked the new tests on temporary copies of the app, outside the project:
- Eight copies with a mistake, such as flagging rent or swapping the two reasons, all failed, as they should.
- One copy that also flagged Bolt and Wolt, like task 7 will, still passed. So task 7 can add its flags without breaking these tests.

## Steps from the build notes

1. **Click the sample button:** done in Chrome, on a wide screen (1440) and a narrow one (420). Both showed the two charges, and the text fitted in the boxes.
2. **Upload the sample file:** done in Chrome. It showed the same two charges.
3. **Upload a fake file with 200 and 200.01:** done in Chrome, as part of the 12-payment file. Only $200.01 was flagged.

I stopped the app and the Chrome I started.

## Not checked

- Other browsers, such as Safari and Firefox.
- Switching between an uploaded file and the sample button was checked with the test tool, not in Chrome.

## Notes, not failures

No Done means, `SPEC.md` rule or decision clearly covers these.

1. An amount with more than two decimals, such as 200.004, is flagged as over $200 but shown as $200.00. Real statements rarely have such amounts.
2. A description that names both a known and a new subscription, such as "Netflix StreamMax", is not flagged.
3. "StreamMax rent" is in Rent, so it is not flagged as a new subscription either.
4. A flagged payment with an empty description shows only its date and amount.

## Summary

**pass**: every Done means and decision for this task is met, in the tests and on the page in Chrome. Tasks 1 to 5 still work, and all 42 tests pass.
