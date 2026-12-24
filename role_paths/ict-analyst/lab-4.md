# Lab 4 Intermediate: Python reporting from SQLite

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey
Path: ICT Analyst

## Overview and why it matters
This lab is part of the ICT Analyst path. A junior ICT analyst interviews a stakeholder, writes a testable requirement, checks the data, and presents a recommendation with evidence.

Learning objectives:
- Query SQLite from Python
- Calculate closure rate
- Write a findings note

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Python 3: Free language for reports. Link: https://www.python.org/downloads/
- SQLite: Free local database. Link: https://www.sqlite.org/download.html
- Power BI Desktop: Free Windows dashboard tool. Link: https://www.microsoft.com/download/details.aspx?id=58494
- LibreOffice: Free spreadsheet alternative. Link: https://www.libreoffice.org/download/download/
- Python 3
- tickets.db

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Python 3 from https://www.python.org/downloads/.
2. Open a terminal and run: python3 --version
3. Confirm SQLite with: python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
4. Install a free editor such as VS Code or use a plain text editor.
5. On Windows, download Power BI Desktop from https://www.microsoft.com/download/details.aspx?id=58494 if you want the desktop dashboard.
6. If Power BI is unavailable, run: python3 -m pip install matplotlib
7. Create a folder named ict-labs for briefs, databases, and charts.
8. Have tickets.db from Lab 3.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Write report.py that prints ticket counts and closure rate, then write a short findings note for the clinic manager.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create report.py using sqlite3.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create report.py using sqlite3.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Print total tickets, open tickets, and closed tickets.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Print total tickets, open tickets, and closed tickets.

Expected output: The script prints the expected totals.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Calculate closure rate as closed / total.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Calculate closure rate as closed / total.

Expected output: The script prints the expected totals.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Print the top category.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Print the top category.

Expected output: The script prints the expected totals.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: python3 report.py > report-output.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: python3 report.py > report-output.txt

Expected output: The script prints the expected totals or version.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Write findings.md with three observations and two recommendations.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write findings.md with three observations and two recommendations.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- report-output.txt contains counts and closure rate.
- findings.md has recommendations.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Re-run the script and confirm the numbers match SQL.
2. Check findings use the actual numbers.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Script error:** Print the exception and check column names.
- **Numbers disagree:** Use the same database file in SQL and Python.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the script and findings.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Tie every recommendation to a requirement, process step, or query result.

## Deliberate fault
Use a vague requirement or an unchecked chart total, then correct it with acceptance criteria or a matching SQL count.

## Portfolio deliverable
Brief, evidence, recommendation, risk, and next step.

## Interview questions from this lab
- What makes this requirement testable?
- How did you check the dashboard totals?
- How would Essential Eight and ASD Essentials both appear in a gap note?

## Practice resource
Use [freeCodeCamp Learn](https://www.freecodecamp.org/learn) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The Python report total does not match SQL because it counts closed tickets. Fix the script, rerun it, and save both outputs.

Hint: Print the SQL count and the script count in the same note.

Verification check: Python totals match SQL totals.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `report.py`
- `sql-count.txt`
- `python-count.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
