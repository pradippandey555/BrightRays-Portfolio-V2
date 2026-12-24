# Lab 8: Capstone Cloud Compliance-as-Code, BIA/BCP and Board-Ready GRC Executive Pack

Level: Capstone
Estimated time: 150 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
Run free posture checks, map findings to ISO 27001, Essential Eight, and NIST CSF 2.0, complete a BIA, and assemble a quarterly GRC pack.

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `lab-8`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
Harbour Lane Services wants a first quarterly GRC pack for a fictional leadership meeting.

## Spreadsheet columns or template fields
Findings columns: Finding ID, Source, Technical detail, ISO 27001, Essential Eight, NIST CSF 2.0, Risk, Owner.
BIA columns: Service, MTPD, RTO, RPO, Dependency, Owner.
Board pack sections: posture, top risks, audit status, privacy, decisions needed.

## Granular step-by-step procedure
### Step 1
What you are doing: Install a free checker if available: Lynis from the Ubuntu repository with `sudo apt install -y lynis`, or document a manual CIS-style checklist if Lynis is unavailable.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Install a free checker if available: Lynis from the Ubuntu repository with `sudo apt install -y lynis`, or document a manual CIS-style checklist if Lynis is unavailable.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 2
What you are doing: Run `sudo lynis audit system` or complete the manual checklist.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Run `sudo lynis audit system` or complete the manual checklist.

Expected output: The artefact named in this step exists and can be checked by another person.

### Step 3
What you are doing: Create findings.csv and map each finding to ISO 27001, Essential Eight, and NIST CSF 2.0.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Create findings.csv and map each finding to ISO 27001, Essential Eight, and NIST CSF 2.0.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 4
What you are doing: Complete bia.csv with at least four services and RTO, RPO, and MTPD.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Complete bia.csv with at least four services and RTO, RPO, and MTPD.

Expected output: The spreadsheet opens and shows the required columns or rows for this step.

### Step 5
What you are doing: Write a short BCP note for the highest-priority service.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Write a short BCP note for the highest-priority service.

Expected output: The named file, setting, or worksheet row exists and matches this step.

### Step 6
What you are doing: Assemble board-pack.md with the five required sections.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Assemble board-pack.md with the five required sections.

Expected output: The action completes, and the lab journal records the actual output and any error.

### Step 7
What you are doing: Add a decisions-needed list for leadership.

Why this step matters: GRC work is only useful if another person can repeat it and check the evidence.

Do this now: Add a decisions-needed list for leadership.

Expected output: The artefact named in this step exists and can be checked by another person.

## Expected results
- Findings are mapped to all three frameworks.
- The BIA includes RTO, RPO, and MTPD.
- The board pack is readable by a non-specialist.

## Verification and testing
1. Confirm every finding has an owner.
2. Confirm RTO is not longer than MTPD without explanation.
3. Confirm the board pack names decisions, not only technical detail.

## Troubleshooting
- If Lynis is unavailable, use the manual checklist and say so.
- If a mapping is uncertain, mark it provisional.
- If the board pack is too technical, add a plain-language summary.

## Cleanup and portfolio artefact packaging
1. Save findings, BIA, BCP note, and board pack.
2. Remove hostnames or usernames that identify a real system.
3. This capstone is a lab artefact, not a claim of production compliance.

Save sanitised copies only. Remove real names, emails, and secrets before publishing.

## Practice resource
Use [NIST CSF 2.0](https://www.nist.gov/cyberframework) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The board pack claims Essential Eight ML2 from a Lynis install, and the BIA has RTO but no RPO or MTPD. Repair the pack so technical findings map to ISO 27001, Essential Eight, and NIST CSF 2.0, and the BIA is complete.

Hint: A tool install is not maturity. RTO without RPO is an incomplete BIA.

Verification check: The pack has mapped findings, RTO, RPO, MTPD, and a decision the board can take.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `posture-findings.csv`
- `bia.md`
- `board-pack.md`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
