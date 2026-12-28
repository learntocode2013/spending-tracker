# Spending Tracker

## Project
- Name: Spending Tracker
- What it does: Reads a bank statement file, sorts spending into categories, and warns me about unusual charges.
- Who it is for: Students and young professionals who want to control their monthly budget.
- Sample data: data/sample_statement.csv (fake data: 42 payments, total $1,933.68)

## How to work with me
- I am a beginner. Explain what you do in simple words.
- Work in small steps and tell me what you changed after each step.
- Ask me before installing any new package or tool.
- Ask me before deleting any file.
- Before starting any task, read SPEC.md. Only build features from the Must-have list. If I ask for something from Not in version 1, remind me.

## Agent team
- Follow the contracts, workflow, and rules in TEAM.md. Keep work/status.md up to date.

## Saving work (Git and GitHub)
- After each task passes the Tester, show me the result and wait for my OK. Then mark the task as done and make a commit with a short, clear message that says what changed. Changes to documents only can be committed without the Tester. At the end of each session, ask me before uploading to GitHub. Never commit secrets, passwords, or API keys.

## Safety rules
- Never use real personal data, passwords, or API keys in the code. Use fake sample data.
- Never share or upload anything outside this folder without asking me.

## Tech choices
- Python with Streamlit for the page.
- uv to install packages and run the code.
- Streamlit Community Cloud to put it online for free.
- Only fake sample data. Online, uploaded files go to Streamlit's server, so the page says: "Demo only. Do not upload a real bank statement." Our code does not save uploaded files.
