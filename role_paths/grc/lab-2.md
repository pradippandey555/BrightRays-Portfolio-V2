# Lab 2: ISO/IEC 27001:2022 Statement of Applicability and ISMS Gap Assessment

Level: Beginner
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Build an SoA workbook across Annex A themes, score maturity, record inclusion or exclusion reasons, and create a remediation backlog.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-2`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
The fictional ISMS is new. Leadership wants to know which Annex A controls apply.

## Spreadsheet columns or template fields
SoA columns: Control ID, Theme, Control name, Applicable, Justification, Implementation status, Maturity 0-5, Evidence, Gap, Owner, Due date.

## Granular step-by-step procedure
### Step 1
What you are doing: Create soa.csv with the columns listed above.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create soa.csv with the columns listed above.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 2
What you are doing: Add sample controls from each theme: organisational, people, physical, technological. Include at least 12 controls.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add sample controls from each theme: organisational, people, physical, technological. Include at least 12 controls.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 3
What you are doing: Mark each control Applicable Yes or No and write a justification.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Mark each control Applicable Yes or No and write a justification.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 4
What you are doing: Score maturity from 0 to 5 using current fictional evidence.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Score maturity from 0 to 5 using current fictional evidence.

Expected output: The note is saved and contains the points named in this step.

### Step 5
What you are doing: Write the gap for every control scored below 3.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write the gap for every control scored below 3.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 6
What you are doing: Create backlog.csv with Gap, Priority, Owner, Due date.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create backlog.csv with Gap, Priority, Owner, Due date.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 7
What you are doing: Write a one-page ISMS gap summary.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write a one-page ISMS gap summary.

Expected output: The named file, setting, or worksheet row exists and matches this step.

## Expected results
- The SoA includes all four Annex A themes.
- Every row has a justification.
- The backlog lists only controls with a gap.

## Verification and testing
1. Filter Applicable = Yes and confirm justifications exist.
2. Confirm no maturity score is blank.
3. Confirm the summary matches the backlog count.

## Troubleshooting
- If a control is excluded, the justification must say why.
- If maturity is 5 with no evidence, lower the score.
- If the backlog is empty, recheck scores below 3.

## Cleanup and portfolio artefact packaging
1. Save soa.csv, backlog.csv, and the summary.
2. Keep the workbook sanitised.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [CIS Controls](https://www.cisecurity.org/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Three Annex A controls are marked Implemented with no evidence, and one excluded control has no justification. Repair the SoA so every row has inclusion or exclusion reasoning and an evidence pointer or a gap.

Hint: Filter the SoA for blank justification or blank evidence.

Verification check: No Implemented row has blank evidence, and every exclusion has a reason.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `soa-workbook.csv`
- `gap-backlog.csv`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
