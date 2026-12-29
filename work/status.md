# Status

## Goal
Build version 1 so that every check under 'Done means' in SPEC.md passes.

## Now
- **Version:** 1.0, approved by me on 2026-12-29
- **Current task:** None. All 8 tasks are done.
- **Live app:** https://spending-tracker-ma.streamlit.app/
- **Tries used:** 0 out of 3
- **Last verdict:** Pass (task 8)
- **Next owner:** Me (decide what comes next)

## History
_Every step of the loop adds one short line at the end: the task, which agent worked, and what happened._

- Task 3: Team lead started the loop and gave the task to the Builder.
- Task 3: Builder built it, ready for testing.
- Task 3: Tester checked it, verdict pass, 0 out of 3 tries used.
- Task 3: I gave my OK. Team lead marked it done and committed it.
- Task 4: I answered the shop-name question. Team lead gave the task to the Builder.
- Task 4: Builder built it, ready for testing.
- Task 4: Tester checked it, verdict pass, 0 out of 3 tries used.
- Task 4: I gave my OK. Team lead marked it done and committed it.
- Task 5: Team lead gave the task to the Builder.
- Task 5: Builder built it, ready for testing.
- Task 5: Tester checked it, verdict pass, 0 out of 3 tries used.
- Task 5: I gave my OK. Team lead marked it done and committed it.
- Task 6: Team lead gave the task to the Builder.
- Task 6: Builder built it, ready for testing.
- Task 6: Tester checked it, verdict pass, 0 out of 3 tries used.
- Task 6: I gave my OK. Team lead marked it done and committed it.
- Task 7: I said to start. Team lead gave the task to the Builder.
- Task 7: Builder built it, ready for testing.
- Task 7: Tester checked it, verdict pass, 0 out of 3 tries used.
- Task 7: I gave my OK. Team lead marked it done and committed it. All tasks are done.
- Online: I put the app online. Team lead checked the live page in Chrome with fake data, and everything tested worked.
- Task 8: I asked for this task and said to start. Team lead added it to work/tasks.md and gave it to the Builder.
- Task 8: Builder built it, ready for testing. One older test fails, because it expects amounts without a comma. The Tester will judge this.
- Task 8: Tester checked it, verdict revise, 1 out of 3 tries used. The end of a very long description is cut off in the payment list. The Tester also updated the out-of-date test.
- Task 8: Team lead sent it back to the Builder with the test report.
- Task 8: Builder fixed it (try 2), ready for testing.
- Task 8: Tester checked it, verdict revise, 2 out of 3 tries used. Long descriptions are fixed, but on a phone the sorted "Amount" heading is cut by about 1 pixel.
- Task 8: Team lead sent it back to the Builder with the test report.
- Task 8: Builder fixed it (try 3), ready for testing.
- Task 8: Tester checked it, verdict pass, 2 out of 3 tries used. Waiting for my OK.
- Task 8: I gave my OK. Team lead marked it done and committed it.
- Version 1.0: I approved it. Team lead marked it here, committed it and tagged it v1.0.

## Waiting for my approval
Nothing right now

## Open questions
None right now

## My decisions
- 2026-12-28: I approved the plan in work/tasks.md (7 tasks).
- 2026-12-28: I checked task 1 myself, and it meets its Done means. It was committed without a Tester pass, because the Tester does not exist yet.
- 2026-12-28: After each Tester pass, the team lead waits for my OK before marking a task done and committing it.
- 2026-12-28: Task 2 passed the Tester on try 1, and I gave my OK.
- 2026-12-28: If a file has a negative amount, such as a refund, treat the file as wrong and show a clear message.
- 2026-12-28: If a date is missing or is not a real date, treat the file as wrong and show a clear message.
- 2026-12-28: Task 3 passed the Tester on the first check, and I gave my OK.
- 2026-12-28: To match shop names, look for the shop's name as whole words anywhere in the description, and ignore capital letters. For shops not in SPEC.md, payments are from the same shop only if their full descriptions match.
- 2026-12-28: If one payment breaks two rules, show it once, with both reasons.
- 2026-12-28: Run the loop for tasks 4, 5 and 6, one at a time. Stop at every human gate and wait for my answer.
- 2026-12-28: Task 4 passed the Tester on the first check, and I gave my OK.
- 2026-12-28: Task 5 passed the Tester on the first check, and I gave my OK.
- 2026-12-28: Keep the rent rule as it is. Any description with the word "rent" counts as Rent, even "Car rent", so it is never flagged as a large purchase.
- 2026-12-28: Task 6 passed the Tester on the first check, and I gave my OK.
- 2026-12-28: Task 7 passed the Tester on the first check, and I gave my OK.
- 2026-12-28: I put the app online myself, as a separate step after all 7 tasks passed.
- 2026-12-29: I added task 8: check every screen against the app-style skill, and fix only what does not match. The sample file must still give 42 payments, $1,933.68, and four unusual charges.
- 2026-12-29: Task 8 passed the Tester on the third check, and I gave my OK, including the taller rows in the payment list.
- 2026-12-29: I approved version 1.0.
