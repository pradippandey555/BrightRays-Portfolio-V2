# Lab 5: Third-Party Vendor Risk Management and SaaS Security Review

Level: Advanced
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Review a fictional SaaS vendor using a CAIQ-Lite style questionnaire, a simulated SOC 2 Type II and CUEC review, and a conditional approval memo.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-5`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
Harbour Lane Services wants to buy a fictional helpdesk SaaS called TicketNest.

## Spreadsheet columns or template fields
Review columns: Question ID, Domain, Vendor answer, Evidence, Red flag, Follow-up.
Red-flag checks: MFA, Australian data location, breach notice SLA, encryption, subprocessors.

## Granular step-by-step procedure
### Step 1
What you are doing: Create vendor-review.csv with the columns listed above.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create vendor-review.csv with the columns listed above.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 2
What you are doing: Add at least 12 CAIQ-Lite style questions.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add at least 12 CAIQ-Lite style questions.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 3
What you are doing: Record fictional vendor answers and evidence.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Record fictional vendor answers and evidence.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 4
What you are doing: Review a simulated SOC 2 Type II summary and list CUECs the customer must operate.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Review a simulated SOC 2 Type II summary and list CUECs the customer must operate.

Expected output: The action completes, and the lab journal records the actual output and any error.

### Step 5
What you are doing: Flag missing MFA, unclear data location, or a weak breach SLA.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Flag missing MFA, unclear data location, or a weak breach SLA.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 6
What you are doing: Write conditional-approval-memo.md with approve, conditional approve, or reject.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write conditional-approval-memo.md with approve, conditional approve, or reject.

Expected output: The named file, setting, or worksheet row exists and matches this step.

## Expected results
- The questionnaire has evidence or a follow-up for every high-risk answer.
- CUECs are listed separately from vendor controls.
- The memo states the decision and conditions.

## Verification and testing
1. Confirm MFA, data location, and breach SLA were checked.
2. Confirm the memo matches the red flags.
3. Confirm no real vendor confidential report is used.

## Troubleshooting
- If the vendor says yes with no evidence, mark follow-up required.
- If data location is blank, treat it as a red flag.
- If CUECs are ignored, the review is incomplete.

## Cleanup and portfolio artefact packaging
1. Save the questionnaire and memo.
2. Do not upload real SOC 2 reports.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [Cloud Security Alliance](https://cloudsecurityalliance.org/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The vendor pack contains a SOC 2 Type I report, no CUEC list, MFA optional, and a 10-day breach notice. Write a conditional approval or reject memo that a procurement manager can use.

Hint: Type I is design at a point in time. Missing CUECs means the customer does not know what it must operate.

Verification check: The memo names report type, CUECs, MFA, data location, breach SLA, and the decision.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `vendor-review.md`
- `caiq-notes.csv`
- `decision-memo.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
