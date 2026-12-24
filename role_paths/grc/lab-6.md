# Lab 6: Internal Audit Readiness, PBC Evidence Collection and Control Testing

Level: Advanced
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Build a PBC tracker, collect fictional technical evidence, test design versus operating effectiveness, and write an audit finding with a CAPA tracker.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-6`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
An internal audit of access control and backups is due in 30 days.

## Spreadsheet columns or template fields
PBC columns: Request ID, Control, Evidence requested, Source, Received, Reviewer, Result.
Finding fields: Criteria, Condition, Cause, Effect, Recommendation.
CAPA columns: Finding ID, Action, Owner, Due date, Status.

## Granular step-by-step procedure
### Step 1
What you are doing: Create pbc-tracker.csv with the columns listed above.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create pbc-tracker.csv with the columns listed above.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 2
What you are doing: Add requests for user access review CSV, MFA status, patch status, and backup restore log.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add requests for user access review CSV, MFA status, patch status, and backup restore log.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 3
What you are doing: Create fictional evidence files: access-review.csv, mfa-status.csv, patch-log.csv, backup-restore-log.csv.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create fictional evidence files: access-review.csv, mfa-status.csv, patch-log.csv, backup-restore-log.csv.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 4
What you are doing: Test design effectiveness: is the control designed to meet the objective?

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Test design effectiveness: is the control designed to meet the objective?

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 5
What you are doing: Test operating effectiveness: take a sample of five users or five backup dates.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Test operating effectiveness: take a sample of five users or five backup dates.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 6
What you are doing: Write one finding using Criteria, Condition, Cause, Effect, Recommendation.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write one finding using Criteria, Condition, Cause, Effect, Recommendation.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 7
What you are doing: Create capa-tracker.csv and add the corrective action.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create capa-tracker.csv and add the corrective action.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

## Expected results
- Every PBC request has a status.
- The sample result is recorded.
- The finding uses all five required fields.

## Verification and testing
1. Confirm the sample size is written down.
2. Confirm the finding recommendation is actionable.
3. Confirm CAPA has an owner and due date.

## Troubleshooting
- If evidence is missing, mark the PBC request outstanding.
- If the sample is too small, say so in the limitation.
- If the finding has no criteria, add the policy or framework clause.

## Cleanup and portfolio artefact packaging
1. Save the tracker, evidence, finding, and CAPA.
2. Use fictional user names only.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [CIS Controls](https://www.cisecurity.org/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The PBC tracker marks MFA as operating-effective from a policy screenshot only. Collect or simulate a user listing, MFA status export, and one failed sample, then rewrite the finding as Criteria, Condition, Cause, Effect, Recommendation.

Hint: A policy screenshot is design evidence at best. Operating effectiveness needs a sample.

Verification check: The finding uses all five fields, and the CAPA tracker has owner and due date.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `pbc-tracker.csv`
- `evidence/`
- `audit-finding.md`
- `capa-tracker.csv`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
