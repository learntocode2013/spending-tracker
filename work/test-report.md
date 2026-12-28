# Test report

## Task 4: Sort payments into categories (try 1)

**Verdict: pass**

## Done means

I checked the page with Streamlit's test tool, using both the sample button and an uploaded file.

| Done means | Result | How I checked it |
|---|---|---|
| Every payment in the list has exactly one category | pass | All 42 sample payments had one category, and it was the one I expected from `SPEC.md`. The `category` column is not hidden. |
| The counts are Food 21, Transport 10, Rent 1, Shopping 4, Subscriptions 4, Other 2 | pass | The button and the uploaded sample file both gave exactly these counts. |
| "Pharmacy" and "Gym membership" are in Other | pass | Checked by name in the sample list. |
| "StreamMax Premium" is in Subscriptions, and "Bolt ride" is in Transport | pass | Checked by name in the sample list. |

## The user's decision on shop names

I uploaded fake statements with all 16 shops in `SPEC.md`, plus Rent.

| Part of the decision | Result | How I checked it |
|---|---|---|
| The name can be anywhere in the description | pass | Each name was found with other words or signs around it, such as "Card 123 Lidl City 9" and "PAY*Lidl, (May)". |
| Only whole words count | pass | With a letter added to the start or end of each name, the payment went in Other. So did "Thunderbolt Cinema", "Parents gift", "Rental car" and "TechWorld" alone. |
| Capital letters do not matter | pass | Each name worked in all capitals and in all small letters. |

## Tasks 1, 2 and 3 still work

All their 23 tests pass.

## Tests

Command: `uv run python -m unittest discover -s tests -v`

Result: 30 tests ran, 30 passed.
- `tests/test_task1_sample_data.py`: 4 passed
- `tests/test_task2_upload.py`: 7 passed
- `tests/test_task3_wrong_file.py`: 12 passed
- `tests/test_task4_categories.py`: 7 passed (new)

I also checked that the new tests can fail. I used three temporary copies outside the project: the app from before this task, one that also matched parts of words, and one where capital letters mattered. Some tests failed for each copy, as they should.

## Steps from the build notes

- **Start the app:** it started on a free port, and the page address and health check answered. I then stopped it.
- **Click the sample button, then upload the sample file:** both worked, using Streamlit's test tool.

## Not checked

- I did not look at the page in a real browser. The clicks and uploads were simulated.

## Notes, not failures

No Done means, `SPEC.md` rule or decision clearly covers notes 1 and 3. Note 2 follows the decision, but the user may not expect it.

1. **Two shops in one description.** "Bolt gift for Zara" is in Transport, because the app uses the first match in the `SPEC.md` order.
2. **Any description with the word "rent" is in Rent**, such as "Car rent" and "Rent-a-car". This matters for task 6, because rent is never flagged as a large purchase. A "Car rent" of $500 would not be flagged.
3. **Names written a little differently are in Other:** "H & M" with spaces, "Bean and Leaf Cafe", "Maxi  Market" with two spaces, "BOLT_RIDE" with an underscore, and "Netflix2".

## Summary

**pass**: every Done means and the user's decision on shop names are met, tasks 1 to 3 still work, and all 30 tests pass.
