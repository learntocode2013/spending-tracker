# Test report

## Task 7: Flag much higher charges and double charges (try 1)

**Verdict: pass**

## Done means

I checked the page in two ways: with Streamlit's test tool, and in Chrome without a window, where I looked at pictures of the page.

| Done means | Result | How I checked it |
|---|---|---|
| Bolt ride, $63.80, is flagged as much higher than usual | pass | Its box says "more than 3 times the typical $7.23". By hand, the middle of the 9 Bolt amounts is $7.23. |
| Wolt, $21.40, twice on November 19, is one possible double charge | pass | There is one Wolt box, and it says "twice on this day". Both payments are still in the list. |
| A shop that appears only 2 times is never flagged as much higher | pass | Fake files with $1.00 and $190.00, and with $50.00 and $160.00. Nothing was flagged. |
| $10.00, $10.00 and $30.01 flags the $30.01. With $30.00, it is not flagged | pass | I uploaded both fake files. Only $30.01 was flagged. |
| Same shop and amount on different days is not a double charge | pass | A fake file with $10.00 on two days. Nothing was flagged. |
| The sample shows exactly four unusual charges, each with a short reason | pass | The button and the uploaded sample file both showed the same four, each with the right reason. |
| Every check under "Done means" in `SPEC.md` passes on the finished page | pass | See the next table. |

## Done means in SPEC.md

I checked each one with the test tool and in Chrome. I did not tick the boxes in `SPEC.md`.

| Check | Result | What I saw |
|---|---|---|
| I can upload the file and see 42 payments with a total of $1,933.68 | pass | "All payments (42)" and $1,933.68 |
| Every payment has a category, and there is a chart by category | pass | Food 21, Transport 10, Rent 1, Shopping 4, Subscriptions 4, Other 2. The chart shows the biggest first. |
| Four unusual charges are flagged, and nothing else | pass | "Unusual charges (4)", with the four below |
| - TechWorld Electronics, $489.00: large purchase | pass | "Large purchase: this is over $200." |
| - Bolt ride, $63.80: much higher than usual | pass | "Much higher than usual: this is more than 3 times the typical $7.23 at this shop." |
| - Wolt, $21.40, twice on November 19: possible double charge | pass | "Possible double charge: this shop charged $21.40 twice on this day." |
| - StreamMax Premium, $19.99: new subscription | pass | "New subscription: not one of the usual ones (Netflix, Spotify, Cloud Storage Plus)." |
| A wrong file shows a clear message instead of crashing | pass | Five kinds of wrong file each gave one message and no code error. I saw one of them in Chrome, a word instead of an amount. |

## The user's decisions

| Decision | Result | How I checked it |
|---|---|---|
| Shops in `SPEC.md`: whole words, and capital letters do not matter | pass | "WOLT 1" and "card wolt" counted as one shop. |
| Other shops: the full descriptions must match | pass | "Gym" and "Gym north" counted as two shops. |
| A payment that breaks two rules is shown once, with both reasons | pass | Two StreamMax payments on one day gave one box with two reasons. Two $300.00 Lidl payments gave one box with three reasons. |

## Exact limits and fake files

- **Fake statement with 23 payments:** by hand, I expected 4 flagged charges and a total of $1,002.49. The page showed exactly that, so the answers are not written into the code. All 23 payments were in the list. With the lines in reverse order, the same charges were flagged.
- **Cents:** I tried 300 made-up shops with typical prices from $0.01 to $3.00. A payment of exactly 3 times the price was never flagged. One cent more was always flagged.
- **An even number of payments:** for $10, $10, $20 and a fourth payment, the limit is $45.00. $45.00 was not flagged, and $45.01 was.

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 54 tests ran, 54 passed. Tasks 1 to 6 still work.
- Tasks 1 to 6: the 42 older tests passed
- `tests/test_task7_higher_and_double.py`: 12 passed (new)

I also ran the new tests on 10 copies of the app, outside the project, each with one mistake added:
- Nine copies failed, as they should.
- The copy that needs only 2 payments instead of 3 still passed. This is not a gap: with 2 payments, neither can be more than 3 times their median, so that change makes no difference.

## Steps from the build notes

1. **Click the sample button:** done in Chrome, on a wide screen (1280) and a narrow one (420). Both showed the four charges, and the text fitted.
2. **Upload the sample file:** done in Chrome. It showed the same four.
3. **Upload 10, 10 and 30.01, then 30.00:** done with the test tool. In Chrome, I saw the $30.01 flagged as part of the 23-payment file.

I stopped the app and the Chrome I started.

## Not checked

- Other browsers, such as Safari and Firefox.
- In Chrome, I saw only the first rows of the payment list, because it scrolls. The test tool checked that all rows are there.
- The other kinds of wrong file were checked with the test tool, not in Chrome.

## Notes, not failures

1. **Capital letters for shops not in `SPEC.md`:** "Gym" and "GYM" count as two shops, so the same amount at both on one day is not flagged. The decision says the full descriptions must match, but not if capital letters matter. The user can decide this later.
2. **Rent:** the two new rules can flag rent. This follows `SPEC.md`, which leaves rent out of only the large purchase rule. One effect: all descriptions with the word "rent" count as one shop, so after two "Car rent" payments of $50, a $700 "July rent" is flagged as much higher.
3. If a shop's typical amount is $0.00, any payment above $0 there is flagged as much higher. Two $0.00 payments on one day are flagged as a double charge.
4. An extra space at the end of a description makes it a different shop, if the shop is not in `SPEC.md`.

## Summary

**pass**: every Done means for this task and every check in `SPEC.md` is met, in the tests and on the page in Chrome. Tasks 1 to 6 still work, and all 54 tests pass.
