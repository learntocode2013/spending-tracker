# Status

## Goal
Build version 1 so that every check under 'Done means' in SPEC.md passes.

## Now
- **Current task:** Task 7: Flag much higher charges and double charges (not started yet)
- **Tries used:** 0 out of 3
- **Last verdict:** None yet
- **Next owner:** Me (say when to start task 7), then Builder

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

## Waiting for my approval
- Start the loop on task 7.
- Upload tasks 4, 5 and 6 to GitHub.

## Open questions
1. Is putting the app online part of version 1? Suggested: do it as a separate step after all tasks pass, with my OK.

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
