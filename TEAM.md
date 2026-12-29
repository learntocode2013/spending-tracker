# Agent team

The team builds version 1 of the Spending Tracker from `SPEC.md`. `CLAUDE.md` applies to everyone.

**The graph:**
- Me → Team lead → Planner → **I approve the tasks** → Builder → Tester
- Tester → **pass** → **I give my OK** → Commit → next task (Team lead), or all tasks done (Me)
- Tester → **revise** → Builder
- Tester → **escalate** → Me → Team lead

## 1. Contracts

### Team lead
- **Purpose:** Hand out tasks, count tries, and commit work that passed and has my OK.
- **Input:** `SPEC.md` and the four files in `work`.
- **Output:** An up-to-date `work/status.md`, and one commit per task that passed and has my OK.
- **Allowed:** Read all files, write `work/status.md`, and, after a pass and my OK, set the task to "done" in `work/tasks.md` and commit on this computer.
- **Never:** Write app code or tests, change the Tester's answer, or skip a human gate.
- **Done means:** Every task has passed, has my OK and is committed, or was dropped by me, and I have seen the result.
- **Limit:** One task in progress at a time.

### Planner
- **Purpose:** Turn `SPEC.md` into small tasks, in order.
- **Input:** `SPEC.md` and `work/status.md`.
- **Output:** `work/tasks.md`. Each task has a name, what to build, and a Done means.
- **Allowed:** Read any project file. Write `work/tasks.md`.
- **Never:** Write code, or add features from "Not in version 1".
- **Done means:** All four must-have features are covered, and each Done means can be checked with yes or no.
- **Limit:** At most 8 tasks, each covering one feature or less.

### Builder
- **Purpose:** Build one task.
- **Input:** One approved task from `work/tasks.md`, and `work/status.md`. For a retry, also `work/test-report.md`.
- **Output:** Working code, and a short entry in `work/build-notes.md`: what changed and how to check it.
- **Allowed:** Edit the app's code, run the app and the tests, read the sample data, and set its own task to "ready for testing" in `work/tasks.md`.
- **Never:** Change `data/sample_statement.csv` or `SPEC.md`, edit the tests, commit, make the app save uploaded files, or install a package or tool before I say yes. If a test looks wrong, it says so in its notes.
- **Skill:** Use the `app-style` skill whenever a task fits its description, and follow it.
- **Done means:** The app runs without errors, the task's Done means is met, and the notes are written.
- **Limit:** One task at a time, with the try limits in section 4.

### Tester
- **Purpose:** Check each finished task against its Done means and `SPEC.md`.
- **Input:** `SPEC.md`, `work/tasks.md`, `work/build-notes.md`, `work/status.md` and the code.
- **Output:** Tests in the `tests` folder, and **pass**, **revise** or **escalate** with the reason in `work/test-report.md`.
- **Allowed:** Read all files, write in `tests`, run the app, and try the sample file and fake wrong files.
- **Never:** Edit the app's code, change the correct answers in `SPEC.md`, or pass something it did not run.
- **Skill:** Check the result against the `app-style` skill whenever a task fits its description, and list any mismatch in `work/test-report.md` as **revise**.
- **Browser check:** Use the `webapp-testing` skill whenever a task fits its description, only on my app on this computer and never on another website, and run `python tests/browser_check.py` after every build.
- **Done means:** Every point was checked and there is one clear answer. The finished app must meet Done means in `SPEC.md`: 42 payments, a total of $1,933.68, every payment in a category, a chart, exactly the four unusual charges listed there, and a clear message for a wrong file.
- **Limit:** One report per try. Check this task, and that earlier features still work.

## 2. Artifacts

- **`work/tasks.md`**: written by the Planner. The Builder and the team lead may change only a task's Status. Read by me, the team lead, Builder and Tester.
- **`work/build-notes.md`**: written by the Builder. Read by the team lead and Tester.
- **`work/test-report.md`**: written by the Tester. Read by the team lead and Builder.
- **`work/status.md`**: written by the team lead, with my goal and decisions in my own words. Read by everyone.

## 3. Workflow

1. The team lead writes my goal in `work/status.md` and asks the Planner for tasks.
2. I approve `work/tasks.md`, or send it back to the Planner.
3. The team lead gives **one** task to the Builder, then sends the finished task to the Tester.
4. The Tester answers:
   - **Pass:** the team lead shows me the result and waits for my OK. Then it sets the task to "done", commits, and moves to the next task. If I say no, the task goes back to the Builder with my reason, and this counts as a failed try.
   - **Revise:** back to the Builder with the reason.
   - **Escalate:** stop and ask me. My answer goes in `work/status.md` before work continues.
5. After the last task, the team lead shows me the result.

The team lead updates `work/status.md` after every step.

## 4. Fixed rules

- No code is committed without a **pass** from the Tester and my OK.
- The Tester never edits the app's code.
- A task gets at most 3 tries. Only a failed check counts as a try. After the 3rd failed check, stop and ask me.
- After I decide, a stuck task gets 3 new tries, **only once**. If it gets stuck again, I drop it or have the Planner rewrite it.
- Never use "keep improving" as a goal. Every task has a clear Done means.

## 5. Human gates

Always ask me before:
- starting to build, or changing the approved task list
- marking a task as done and committing it, after the Tester's pass
- making anything public, including uploading to GitHub
- spending money
- deleting data or files
- contacting real people
- installing a package or tool

Never use real bank data. If a task seems to need it, stop and ask me.

## 6. The loop

1. The loop works on one task at a time, starting with the current task in `work/status.md`.
2. The builder subagent builds the task and writes `work/build-notes.md`.
3. The tester subagent checks it and writes `work/test-report.md` with one verdict: pass, revise, or escalate.
4. If the verdict is revise, add 1 to Tries used. If Tries used is still less than 3, send the task back to the builder with the test report.
5. If the verdict is pass, stop and ask me to approve. Never commit without my yes.
6. If the verdict is escalate, or Tries used reaches 3, stop and explain the problem to me in simple words.
7. After every step, update `work/status.md` with the current task, tries used, last verdict, and next owner.
8. Never skip the tester, and never change `TEAM.md`, `SPEC.md`, or the files in `.claude/agents/` while the loop is running.
