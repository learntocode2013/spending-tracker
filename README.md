# Spending Tracker

Spending Tracker reads a bank statement file, sorts your spending into categories and warns you about unusual charges. It is for students and young professionals who want to control their monthly budget.

**Try it online:** https://spending-tracker-ma.streamlit.app/

> Demo only. Do not upload a real bank statement.

# Part 1: The product

## Screenshots

<img src="work/browser_check.png" alt="The full page with the sample statement: total, chart, unusual charges and payment list" width="500">

*The full page with the fake sample statement: 42 payments, $1,933.68 in total and four unusual charges.*

<img src="screenshots/phone.png" alt="The page at phone size: the total and the chart by category" width="260">

*The page at phone size, with the total and the chart by category.*

<img src="screenshots/wrong-file.png" alt="A red message that says the amount on line 3 is not a number" width="500">

*The clear message you get for a file that cannot be used.*

## Features

- **Upload a CSV file**, or click "Try the sample data" to start without a file.
- **Automatic categories:** Food, Transport, Rent, Shopping, Subscriptions and Other. Shops are matched by name from a fixed list.
- **See where the money went:** the total, a chart with the biggest category first, and a list of all payments.
- **Unusual charges**, each with a short reason:
  - a large purchase (over $200, except rent)
  - a charge much higher than usual for that shop
  - a possible double charge
  - a new subscription
- **Clear messages** when a file cannot be used.

The app's code does not save uploaded files.

## How to run it

1. **Install uv.** It is a free tool that installs what the app needs. Follow the [uv install guide](https://docs.astral.sh/uv/getting-started/installation/).
2. **Get the project.** On this GitHub page, click **Code**, then **Download ZIP**, and unzip it.
3. **Open a terminal in the unzipped folder.** It is the folder that contains `app.py`.
4. **Start the app:**

   ```
   uv run streamlit run app.py
   ```

   The first start takes longer, because uv downloads what is missing, including Python 3.14 if you don't have it. If Streamlit asks for your email, leave it empty and press Enter.
5. **Open the page.** If it does not open by itself, go to http://localhost:8501 in your browser.
6. **Click "Try the sample data".** You should see 42 payments and a total of $1,933.68.

To stop the app, press `Ctrl+C` in the terminal.

**To use your own test file**, make a CSV file with made-up payments that looks like this:

```
date,description,amount
2026-11-02,Maxi Market,50.23
2026-11-03,Wolt,23.32
```

# Part 2: How it was built

This project was built by an AI agent team in Claude Code, with a human approving every release. A Planner split the work into small tasks, a Builder built them one at a time, and a Tester checked the results. A team lead handed out the work and kept track of it. The full rules are in [TEAM.md](TEAM.md).

## How the team works

"Me" is the human. The yellow boxes are human gates, where the work stops until I say yes.

```mermaid
flowchart TD
    Me([Me]) -->|goal and decisions| Lead[Team lead]
    Lead -->|status.md| Planner[Planner]
    Planner -->|tasks.md| Gate1{{I approve the tasks}}
    Gate1 -->|no| Planner
    Gate1 -->|yes| Builder[Builder]
    Lead -->|next task| Builder
    Builder -->|code and<br/>build-notes.md| Tester[Tester]
    Tester -->|revise:<br/>test-report.md| Builder
    Tester -->|pass: test-report.md| Gate2{{I give my OK}}
    Tester -->|escalate, or 3 failed checks| Me
    Gate2 -->|no, with my reason| Builder
    Gate2 -->|yes| Commit[Commit]
    Commit -->|next task| Lead
    Commit -->|all tasks done| Me
    Commit --> Gate3{{I approve the upload}}
    Gate3 -->|yes| GitHub[(GitHub)]

    classDef gate fill:#fff3bf,stroke:#b08900,color:#000
    class Gate1,Gate2,Gate3 gate
```

The four `.md` files in the diagram are in the [work](work) folder.

## The team

| Agent | Job | May never |
|---|---|---|
| Team lead | Hands out tasks, counts tries, and commits work that passed and has my OK | Write app code or tests, change the Tester's answer, or skip a human gate |
| Planner | Turns `SPEC.md` into small tasks, in order | Write code, or add features that are not in version 1 |
| Builder | Builds one task at a time | Change the sample file or `SPEC.md`, edit the tests, commit, make the app save uploaded files, or install anything before I say yes |
| Tester | Checks each finished task and answers pass, revise or escalate | Edit the app's code, change the correct answers in `SPEC.md`, or pass something it did not run |

## Skills and hooks

**Skills** are instructions an agent opens when a task needs them:

- `app-style`: how every screen should look and sound, also on a phone.
- `webapp-testing`: how to test the app in a real browser.

**Hooks** are small scripts that run by themselves when Claude Code does something:

- `block_dangerous.py`: blocks dangerous commands, such as `rm -rf`, `sudo` and `git push --force`.
- `protect_files.py`: blocks edits to secret files, the Claude Code settings and the hooks.
- `log_command.py`: writes each command that ran in a log that stays on the computer.

## Build numbers

| What | Number |
|---|---|
| Tasks built | 8 |
| Passed the Tester on the first check | 6 (tasks 2 to 7) |
| Needed a revise | 1 (task 8: two revises, then a pass on the third check) |
| Checked by me instead of the Tester | 1 (task 1, because the Tester did not exist yet) |
| Automated tests | 64, all passing |
| Extra checks in a real browser | 5, all passing |

These numbers come from [work/status.md](work/status.md), [work/test-report.md](work/test-report.md) and the [tests](tests) folder.

To run the tests yourself:

```
uv run python -m unittest discover -s tests
```

To run the browser checks, you also need Google Chrome:

```
uv run --group browser-tests python tests/browser_check.py
```
