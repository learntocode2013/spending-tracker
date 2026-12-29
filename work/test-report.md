# Test report

## Task 8: Match every screen to the app-style skill (try 3)

**Verdict: pass**

The problem from try 2 is fixed. The sorted "Amount" heading is now complete on a phone, and nothing else broke. Every screen I checked matches the skill.

## Done means

| Done means | Result | How I checked it |
|---|---|---|
| The build notes list each screen, what did not match, and what was fixed | pass | I read the notes for all three tries. |
| Every screen matches the skill, wide and on a phone | pass | My own Chrome pictures at 1200 (mouse) and 390 (touch), compared with the skill's rules. |
| Nothing that already matched was changed | pass | I compared `app.py` with the last commit. Only the payment list changed, and the changes fix real mismatches. The side effects are explained below. |
| The sample still gives 42 payments, $1,933.68 and the same four unusual charges | pass | Button and upload, with the tests and in Chrome: Wolt $21.40, TechWorld Electronics $489.00, Bolt ride $63.80, StreamMax Premium $19.99. |
| All older tests still pass | pass | See "Tests". |

## The payment list

- **Sorted headings:** all four, sorted up and down, are complete at 390 and 1200, from the button and the upload.
- **Sample at 390:** it does not scroll sideways, from the button or the upload (the columns and the box are both 356 wide). I looked at all 42 payments from the button. Nothing is cut.
- **Long descriptions:** 86, 115 and 298 characters, normal and in capitals, as payment 21 of 22. All six can be read to the end at both sizes.
- **Large amounts and categories:** $1,234,567.89 and "Subscriptions" are complete at both sizes. In these files you must scroll sideways to see them at 390, and for the longer descriptions also at 1200.
- **Narrower Description column:** I estimated the lines for 80,000 made-up descriptions. 39 seemed to need a 4th line. I put some of these in real files, and they all fitted in 3 lines at 390. A long word can be split over two lines, such as "SUPERMARKE / T". It is still complete. This also happened in try 2.

## The Builder's two open points

Both are about a 390-wide window on a computer with a mouse.

1. **The sample scrolls sideways a little: not a mismatch.** I measured 20 pixels, and 1 pixel before this task. The skill says: "The payment list may scroll inside its box." The page itself does not scroll sideways, and everything can be reached. The old list needed less space because it cut off text, such as "TechWorld Electron".
2. **Streamlit's three-dot menu covers part of "Amount" while the mouse is on it: not a mismatch.** The skill's rule "nothing may be cut off or overlap" is about the phone. When I tapped at phone size, the menu did not appear. With a mouse, the word is complete again when the mouse moves away. The list from before this task did the same, and also covered part of "category".

## Other screens

| Screen | Result | What I saw |
|---|---|---|
| Start page | pass | Right order, yellow warning with the exact words |
| Sample button and uploaded sample file | pass | Right order, words, colors and amounts |
| Nothing unusual | pass | "Unusual charges (0)" and a calm sentence, no red box |
| Wrong files, all 12 kinds of message | pass | Each starts with "This file cannot be used.", with no code error |

Nothing went past the edge of the page on any of these screens.

## Tests

Command: `uv run --offline python -m unittest discover -s tests`

- Before I added a test: 63 ran, 63 passed.
- I added 1 test to `tests/test_task8_style.py`: the sample's columns fit in the list on a phone.
- Now: 64 ran, 64 passed.
- The tests only check the sizes the page asks for. I checked how it looks in the pictures.

## Steps from the build notes (try 3)

1. **Open the sample at 390:** done.
2. **Tap "Amount" twice:** done. The arrow points up, then down, and the whole word can be read.
3. **No sideways scrolling, and "TechWorld Electronics" is complete on two lines:** done.

## Not checked

- A real phone (I used Chrome's phone mode), other browsers such as Safari, dark mode and the live app.

I stopped the app and the Chrome I started.

## For the user to know

Rows in the payment list are taller than before this task, so about 6 payments show at once instead of about 10. This breaks no rule. It is the price for showing every name completely.

## Summary

**pass**: the sorted "Amount" heading is fixed, long text is still complete, the sample gives the right answers, and all 64 tests pass.
