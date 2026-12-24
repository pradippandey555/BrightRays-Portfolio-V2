# Lab 5 Advanced Capstone: Dashboard and recommendation pack

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey
Path: ICT Analyst

## Overview and why it matters
This lab is part of the ICT Analyst path. A junior ICT analyst interviews a stakeholder, writes a testable requirement, checks the data, and presents a recommendation with evidence.

Learning objectives:
- Visualise ticket trends
- Combine requirements, process, and data
- Present a recommendation

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Python 3: Free language for reports. Link: https://www.python.org/downloads/
- SQLite: Free local database. Link: https://www.sqlite.org/download.html
- Power BI Desktop: Free Windows dashboard tool. Link: https://www.microsoft.com/download/details.aspx?id=58494
- LibreOffice: Free spreadsheet alternative. Link: https://www.libreoffice.org/download/download/
- Power BI Desktop free on Windows, or Python matplotlib
- Previous ICT labs

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Python 3 from https://www.python.org/downloads/.
2. Open a terminal and run: python3 --version
3. Confirm SQLite with: python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
4. Install a free editor such as VS Code or use a plain text editor.
5. On Windows, download Power BI Desktop from https://www.microsoft.com/download/details.aspx?id=58494 if you want the desktop dashboard.
6. If Power BI is unavailable, run: python3 -m pip install matplotlib
7. Create a folder named ict-labs for briefs, databases, and charts.
8. Export tickets to CSV: sqlite3 -header -csv tickets.db 'SELECT * FROM tickets;' > tickets.csv

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Build a free dashboard and a two-page recommendation pack for the clinic manager.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: If using Windows, install Power BI Desktop from Microsoft and import tickets.csv.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: If using Windows, install Power BI Desktop from Microsoft and import tickets.csv.

Expected output: The dashboard tool opens and the ticket data loads.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create a bar chart of tickets by category and a card for open tickets.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create a bar chart of tickets by category and a card for open tickets.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: If Power BI is unavailable, create the same charts with Python matplotlib and save PNG files.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: If Power BI is unavailable, create the same charts with Python matplotlib and save PNG files.

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Write recommendation-pack.md with problem, evidence, options, and preferred option.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write recommendation-pack.md with problem, evidence, options, and preferred option.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Include the future-state process and the closure-rate number.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Include the future-state process and the closure-rate number.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Add implementation next steps and a simple risk.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Add implementation next steps and a simple risk.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Save dashboard screenshots with the pack.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save dashboard screenshots with the pack.

Expected output: The screenshot is saved in the lab folder.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- A dashboard or chart image exists.
- The recommendation pack cites the data.
- Next steps are listed.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the chart totals match SQLite counts.
2. Confirm the pack can be read without opening the database.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Power BI unavailable:** Use Python charts; the free requirement is still met.
- **Chart totals wrong:** Refresh the CSV export.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the pack, charts, and CSV.
2. No paid BI licence is required.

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
Use [Microsoft Learn Power BI](https://learn.microsoft.com/en-us/training/powerplatform/power-bi) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The dashboard chart total does not match the SQL total, and the recommendation cites no number. Repair the data source, match the totals, and rewrite the memo with evidence.

Hint: Check filters on the chart and the query. Then cite the matched total in the memo.

Verification check: Chart total equals SQL total, and the memo cites that number.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `dashboard.png`
- `sql-total.txt`
- `recommendation-memo.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
