# Lab 1: Information Security Policy Suite and Governance Hierarchy

Level: Beginner
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Create a starter policy suite: information security policy, acceptable use policy, access control policy, MFA standard, RACI matrix, and document control table aligned to NIST CSF 2.0 Govern and ISO 27001 Clause 5.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-1`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
Harbour Lane Services has no written security policies. Leadership wants a first governance pack.

## Spreadsheet columns or template fields
Document control columns: Document ID, Title, Owner, Version, Status, Review date, Classification.
RACI columns: Activity, Responsible, Accountable, Consulted, Informed.

## Granular step-by-step procedure
### Step 1
What you are doing: Create document-control.csv with the columns listed above.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create document-control.csv with the columns listed above.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 2
What you are doing: Add rows for ISP-001 Information Security Policy, AUP-001 Acceptable Use Policy, ACP-001 Access Control Policy, and MFA-001 MFA Standard.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add rows for ISP-001 Information Security Policy, AUP-001 Acceptable Use Policy, ACP-001 Access Control Policy, and MFA-001 MFA Standard.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 3
What you are doing: Write ISP-001 with purpose, scope, roles, and review cycle.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write ISP-001 with purpose, scope, roles, and review cycle.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 4
What you are doing: Write AUP-001 covering acceptable use, prohibited use, and monitoring notice.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write AUP-001 covering acceptable use, prohibited use, and monitoring notice.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 5
What you are doing: Write ACP-001 covering unique IDs, least privilege, and leavers.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write ACP-001 covering unique IDs, least privilege, and leavers.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 6
What you are doing: Write MFA-001 requiring MFA for email, VPN, and admin access.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write MFA-001 requiring MFA for email, VPN, and admin access.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 7
What you are doing: Create raci.csv and assign Responsible, Accountable, Consulted, and Informed for policy approval, access review, and incident notice.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create raci.csv and assign Responsible, Accountable, Consulted, and Informed for policy approval, access review, and incident notice.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 8
What you are doing: Map each document to NIST CSF 2.0 GV and ISO 27001 Clause 5 leadership.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Map each document to NIST CSF 2.0 GV and ISO 27001 Clause 5 leadership.

Expected output: The note is saved and contains the points named in this step.

### Step 9
What you are doing: Save all files in the lab folder and record the filenames in the journal.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Save all files in the lab folder and record the filenames in the journal.

Expected output: The files are saved in the lab folder and can be reopened.

## Expected results
- The document control table lists four controlled documents.
- Each policy has an owner and review date.
- The RACI names one Accountable person for each activity.
- The mapping note cites GV and Clause 5.

## Verification and testing
1. Open document-control.csv and confirm four rows.
2. Confirm every policy file opens and names an owner.
3. Confirm the RACI has no blank Accountable cell.

## Troubleshooting
- If a policy has no owner, add one before review.
- If the RACI has two Accountable people, choose one.
- If the review date is missing, set a date 12 months ahead.

## Cleanup and portfolio artefact packaging
1. Keep the policy suite in the lab folder.
2. Export PDF copies for the portfolio.
3. Do not publish real employee names.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [ASD / ACSC](https://www.cyber.gov.au/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
A reviewer finds the Acceptable Use Policy has no owner and the MFA standard is labelled as a guideline. Restore the policy hierarchy so policy, standard, procedure, and guideline are distinct, and every document has ID, owner, version, and review date.

Hint: Start with the document control table. A guideline cannot carry a mandatory MFA rule.

Verification check: Every document has the four control fields, and MFA is a standard under the access control policy.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `policy-suite/`
- `document-control.csv`
- `raci.csv`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
