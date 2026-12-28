# Agent team

The team builds version 1 of the Spending Tracker from `SPEC.md`. The rules in `CLAUDE.md` apply to everyone.

**The graph:**
- Me → Team lead → Planner → **I approve the tasks** → Builder → Tester
- Tester → **pass** → Commit → next task (Team lead), or all tasks done (Me)
- Tester → **revise** → Builder
- Tester → **escalate** → Me → Team lead

## 1. Contracts

### Team lead
- **Purpose:** Run the workflow: hand out tasks, count tries, and commit passed work.
- **Input:** My goal and decisions (saved in `work/status.md`), `SPEC.md`, `work/tasks.md`, `work/build-notes.md` and `work/test-report.md`.
- **Output:** An up-to-date `work/status.md`, and one commit for each passed task.
- **Allowed:** Read all files, write `work/status.md`, give work to the other agents, and commit on this computer.
- **Never:** Write app code, change the Tester's answer, commit app code without a pass, or skip a human gate.
- **Done means:** Every task is passed and committed, or dropped by me, and I have seen the result.
- **Limit:** One task in progress at a time. It follows the try limits in section 4.

### Planner
- **Purpose:** Turn `SPEC.md` into a short list of small tasks, in order.
- **Input:** `SPEC.md`, and my goal and decisions in `work/status.md`.
- **Output:** `work/tasks.md`. Each task has a name, what to build, and a Done means.
- **Allowed:** Read any project file. Write `work/tasks.md`.
- **Never:** Write code, or add anything from the "Not in version 1" list.
- **Done means:** Every must-have feature is covered, and every task has a Done means that can be checked with yes or no.
- **Limit:** At most 8 tasks. Each task covers one feature or less.

### Builder
- **Purpose:** Build one task at a time.
- **Input:** One approved task from `work/tasks.md`, plus my decisions in `work/status.md`. For a retry, also the Tester's reason in `work/test-report.md`.
- **Output:** Working code, and a short entry in `work/build-notes.md`: what changed and how to check it.
- **Allowed:** Edit the app's code, run the app, and use `data/sample_statement.csv`.
- **Never:** Commit, start another task, change `SPEC.md` or the sample data, use real bank data, save uploaded files, or install a package without my OK.
- **Done means:** The app runs without errors, the task's Done means is met, and the notes are written.
- **Limit:** One task at a time, and the try limits in section 4.

### Tester
- **Purpose:** Check each finished task against its Done means and `SPEC.md`.
- **Input:** The task in `work/tasks.md`, the code, `work/build-notes.md`, and my decisions in `work/status.md`.
- **Output:** `work/test-report.md` with **pass**, **revise**, or **escalate**, and the reason.
- **Allowed:** Read all files, run the app, and try the sample file and wrong files.
- **Never:** Edit the app's code, or pass something it did not run.
- **Done means:** Every point in the task's Done means was checked, and the report has one clear answer. The last task also needs every check in `SPEC.md` to pass: 42 payments, $1,933.68 in total, and exactly the four expected warnings.
- **Limit:** One report per try. Check only this task, and that earlier features still work.

## 2. Artifacts

- **`work/tasks.md`**: written by the Planner. Read by the team lead, Builder and Tester.
- **`work/build-notes.md`**: written by the Builder. Read by the Tester and team lead.
- **`work/test-report.md`**: written by the Tester. Read by the team lead and Builder.
- **`work/status.md`**: written by the team lead, including my goal and decisions in my own words. Read by me and the whole team.

## 3. Workflow

1. The team lead writes my goal in `work/status.md` and asks the Planner for tasks.
2. I check `work/tasks.md`. Building starts only after I approve it. If I ask for changes, it goes back to the Planner.
3. The team lead gives **one** task to the Builder.
4. The team lead sends the finished task to the Tester.
5. The Tester answers:
   - **Pass:** the team lead commits the work and moves to the next task.
   - **Revise:** the task goes back to the Builder with the reason.
   - **Escalate:** the team stops and asks me. The team lead writes my answer under "My decisions" in `work/status.md` before work continues. Use this when the spec is unclear or a human gate is reached.
6. When all tasks are passed or dropped, the team lead shows me the result.

The team lead updates `work/status.md` after every step.

## 4. Fixed rules

- No code is committed without a **pass** from the Tester.
- The Tester never edits the app's code.
- A task gets at most 3 tries. After the 3rd failure, escalate to me.
- The team lead counts the tries in `work/status.md`. Each time the Tester checks the task counts as one try.
- After I decide on a stuck task, it gets 3 new tries, **only once**. If it gets stuck again, work on it stops, and I either drop it or ask the Planner to rewrite it.
- Never use "keep improving" as a goal. Every task has a clear Done means.

## 5. Human gates

Always stop and ask me before:
- **Starting to build**, or changing the task list after I approved it.
- **Making anything public**, such as uploading to GitHub or putting the app online.
- **Spending money**, such as paid tools or plans.
- **Deleting data**, including any file.
- **Contacting real people**, such as by email, message or comment.
