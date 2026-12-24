# Lab 3: Enterprise Cyber Risk Register, 5x5 Heatmap and Risk Treatment Plan

Level: Intermediate
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Build a risk register with inherent and residual scores, appetite threshold, exception form, and a one-page executive memo.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-3`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
Harbour Lane Services needs a first cyber risk register before a leadership meeting.

## Spreadsheet columns or template fields
Register columns: Risk ID, Asset, Threat, Vulnerability, Likelihood 1-5, Impact 1-5, Inherent score, Existing controls, Residual likelihood, Residual impact, Residual score, Treatment, Owner, Review date.
Formula: Inherent score = Likelihood x Impact. Residual score = Residual likelihood x Residual impact.

## Granular step-by-step procedure
### Step 1
What you are doing: Create risk-register.csv with the columns listed above.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create risk-register.csv with the columns listed above.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 2
What you are doing: Add at least eight fictional risks, including phishing, lost laptop, vendor outage, and unpatched VPN.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add at least eight fictional risks, including phishing, lost laptop, vendor outage, and unpatched VPN.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 3
What you are doing: Enter the inherent score formula in the spreadsheet.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Enter the inherent score formula in the spreadsheet.

Expected output: The note is saved and contains the points named in this step.

### Step 4
What you are doing: Enter the residual score formula.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Enter the residual score formula.

Expected output: The note is saved and contains the points named in this step.

### Step 5
What you are doing: Set appetite: residual score 10 or higher needs treatment this quarter.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Set appetite: residual score 10 or higher needs treatment this quarter.

Expected output: The note is saved and contains the points named in this step.

### Step 6
What you are doing: Create a 5x5 heatmap using the residual scores.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create a 5x5 heatmap using the residual scores.

Expected output: The named object exists and matches this step.

### Step 7
What you are doing: Write exception-form.md for one accepted risk, with expiry date.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write exception-form.md for one accepted risk, with expiry date.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 8
What you are doing: Write executive-risk-memo.md in one page.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write executive-risk-memo.md in one page.

Expected output: The named file, setting, or worksheet row exists and matches this step.

## Expected results
- Every risk has an owner and review date.
- Inherent and residual scores calculate correctly.
- The memo names the top three residual risks.

## Verification and testing
1. Recalculate two scores by hand.
2. Confirm no residual score is higher than its inherent score without explanation.
3. Confirm the exception has an expiry date.

## Troubleshooting
- If the formula shows text, check the cells are numbers.
- If residual risk rose, record why the control is weak.
- If the memo is longer than one page, cut background detail.

## Cleanup and portfolio artefact packaging
1. Save the register, heatmap screenshot, exception, and memo.
2. Do not include real incident data.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [NIST CSF 2.0](https://www.nist.gov/cyberframework) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Residual scores were lowered with no named control, and one risk above appetite has treatment Accept and no owner. Recalculate inherent and residual scores and write a one-page exception or treatment note.

Hint: Compare residual score with inherent score. If residual is lower, a control must be named.

Verification check: No residual reduction lacks a control, and every above-appetite risk has an owner and treatment.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `risk-register.csv`
- `heatmap.png`
- `executive-risk-memo.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
