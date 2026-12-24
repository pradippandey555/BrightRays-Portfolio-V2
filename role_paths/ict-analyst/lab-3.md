# Lab 3 Intermediate: SQLite ticket analysis

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: ICT Analyst

## Overview and why it matters
This lab is part of the ICT Analyst path. A junior ICT analyst interviews a stakeholder, writes a testable requirement, checks the data, and presents a recommendation with evidence.

Learning objectives:
- Create a tickets table
- Insert sample rows
- Run SQL summaries

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Python 3: Free language for reports. Link: https://www.python.org/downloads/
- SQLite: Free local database. Link: https://www.sqlite.org/download.html
- Power BI Desktop: Free Windows dashboard tool. Link: https://www.microsoft.com/download/details.aspx?id=58494
- LibreOffice: Free spreadsheet alternative. Link: https://www.libreoffice.org/download/download/
- Python 3
- SQLite

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Python 3 from https://www.python.org/downloads/.
2. Open a terminal and run: python3 --version
3. Confirm SQLite with: python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
4. Install a free editor such as VS Code or use a plain text editor.
5. On Windows, download Power BI Desktop from https://www.microsoft.com/download/details.aspx?id=58494 if you want the desktop dashboard.
6. If Power BI is unavailable, run: python3 -m pip install matplotlib
7. Create a folder named ict-labs for briefs, databases, and charts.
8. Confirm python3 and sqlite3 are available.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Analyse a week of fictional helpdesk tickets by category and status.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create tickets.db with sqlite3.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create tickets.db with sqlite3.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create table tickets(id, category, status, opened_at, closed_at).

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create table tickets(id, category, status, opened_at, closed_at).

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Insert at least 12 sample rows covering password, printer, and network.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Insert at least 12 sample rows covering password, printer, and network.

Expected output: The database returns or stores the rows named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: SELECT category, COUNT(*) FROM tickets GROUP BY category;

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: SELECT category, COUNT(*) FROM tickets GROUP BY category;

Expected output: SQLite returns the expected rows or count.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: SELECT status, COUNT(*) FROM tickets GROUP BY status;

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: SELECT status, COUNT(*) FROM tickets GROUP BY status;

Expected output: SQLite returns the expected rows or count.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run a query for open tickets older than two days.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run a query for open tickets older than two days.

Expected output: The database returns or stores the rows named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Export the query results to analysis.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Export the query results to analysis.txt

Expected output: The database returns or stores the rows named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The database exists.
- Category and status counts are produced.
- Open-ticket query returns rows.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: sqlite3 tickets.db '.tables'
2. Confirm analysis.txt is not empty.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **sqlite3 missing:** Install sqlite3 or use Python sqlite3 module.
- **No rows:** Insert the sample data again.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep tickets.db for Lab 4.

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
Use [SQLBolt](https://sqlbolt.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The open-ticket count is inflated by duplicate IDs and a missing status filter. Fix the SQL, show the before and after totals, and export the corrected result.

Hint: Run `SELECT COUNT(*)` and `SELECT id, COUNT(*) ... GROUP BY id HAVING COUNT(*) > 1`.

Verification check: The corrected total matches the unique open tickets.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `tickets.db.sql`
- `before-after-counts.txt`
- `open-tickets.csv`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
