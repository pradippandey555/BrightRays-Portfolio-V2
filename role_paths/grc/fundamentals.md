# Governance, Risk and Compliance: Learning by Doing

Role path: Governance, Risk and Compliance
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A GRC analyst is paid to turn evidence into a decision a manager can defend. On a real ticket you collect the artefact, score the risk, name the owner, and write the treatment. Practise the worksheet until another person can repeat your work.

## Setup before Tier 1
1. Create folder `grc-labs` and file `lab-journal.md`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Create workbook `grc-fundamentals.xlsx` with sheets `Risk`, `Evidence`, and `Findings`.
4. Confirm you can save a CSV export. Expected output: the CSV opens and shows the header row.

## Tier 1: Beginner (Do It First)
Do these exercises before Lab 1. Stop only when the expected output appears.

### Exercise 1: Policy header a manager can audit
Why it matters: a policy with no owner or review date cannot be audited.
Do this: create `policy-header.md` with Document ID `POL-IS-001`, Owner, Version `0.1`, Review date, and Classification.
Expected output: all five fields are filled. The owner is a role, not a blank.

### Exercise 2: Score inherent risk
Why it matters: inherent risk is the score before controls. Residual risk comes later.
Do this: on sheet `Risk`, enter Likelihood `4`, Impact `3`, formula `=B2*C2`.
Expected output: the score cell shows `12`.

### Exercise 3: Label one control two ways
Why it matters: auditors ask both purpose and nature.
Do this: label MFA as preventive and technical. Label a quarterly access review as detective and administrative.
Expected output: each control has both labels.

### Exercise 4: Separate the three lines
Why it matters: the person who runs a control should not be the only person who assures it.
Do this: write three rows: IT operations owns MFA, GRC monitors MFA evidence, internal audit samples MFA logs.
Expected output: each row names a different line.

## Tier 2: Intermediate (Job-Ready Workflows)
These drills look like real tickets. Record the worksheet, the evidence, and the decision.

### Exercise 1: Mini risk register
Why it matters: a risk with no owner or review date is not managed.
Do this: add five fictional Harbour Lane risks. Columns: ID, Asset, Threat, Vulnerability, Likelihood, Impact, Inherent score, Existing controls, Residual likelihood, Residual impact, Residual score, Treatment, Owner, Review date.
Expected output: no blank owner. Residual score is less than or equal to inherent score only when a control is named.

### Exercise 2: Map one finding to two frameworks
Why it matters: Australian employers still ask for Essential Eight and also for ASD Essentials and ISO 27001.
Do this: take finding `F-01 MFA missing for remote admin`. Map it to Essential Eight MFA, ASD Essentials effectiveness, and ISO 27001 Annex A access control.
Expected output: the mapping note names all three sources and does not treat a tool install as proof.

### Exercise 3: Write an audit finding
Why it matters: a finding without criteria is only an opinion.
Do this: write Criteria, Condition, Cause, Effect, Recommendation for missing leaver disablement.
Expected output: all five fields are present. The recommendation names an owner and a due date.

### Exercise 4: Vendor red-flag pass
Why it matters: a SOC 2 Type I report does not prove the control operated all year.
Do this: review a fictional SaaS pack. Record report type, period, CUECs, MFA, Australian data location, and breach notice SLA.
Expected output: the memo says conditional approval or reject, with reasons.

## Tier 3: Advanced (Senior and Production-Grade Skills)
These drills add evidence, clocks, and a board-ready artefact.

### Exercise 1: ASD Essentials effectiveness rating
Why it matters: deployment is not effectiveness. ASD Essentials uses not assessed, not effective, partially effective, and fully effective.
Do this: rate one action using a fictional evidence pack. Cite the artefact, not the product name.
Expected output: the rating uses one of the four allowed values and quotes the evidence.

### Exercise 2: NDB 30-day clock
Why it matters: a suspected eligible breach starts an assessment clock. Serious harm is the test.
Do this: assess a fictional lost unencrypted laptop with payroll data. Record awareness date, data types, harm factors, and eligible or not eligible.
Expected output: the assessment states eligible or not eligible with reasons and a notification decision.

### Exercise 3: SOCI and CPS 234 clocks
Why it matters: some entities have 12-hour and 72-hour cyber incident duties, and APRA-regulated entities have CPS 234 notice duties.
Do this: write a notification matrix with columns Trigger, Clock, Recipient, Owner, Evidence.
Expected output: OAIC, ASD/SOCI, and APRA rows exist. Non-applicable rows say why.

### Exercise 4: Board note
Why it matters: a board pack that needs a specialist to decode it will be ignored.
Do this: write five bullets: top risk, control gap, evidence, decision needed, owner.
Expected output: a non-specialist can read it in 30 seconds.

### Exercise 5: Compliance-as-code evidence
Why it matters: a screenshot of an installed tool is not operating effectiveness.
Do this: on Ubuntu run `sudo apt install -y lynis` then `sudo lynis audit system --quick`. Export the warning lines into sheet `Evidence`.
Expected output: each warning has a framework mapping and an owner. If Lynis is unavailable, record the exact install error and use a manual CIS-style checklist instead.

## Job tables you use while doing the work

### Risk and control
| Term | Do this with it |
|---|---|
| Inherent risk | Score before controls |
| Residual risk | Score after named, evidenced controls |
| Appetite | Compare residual score with the leadership threshold |
| Treatments | Mitigate, transfer, avoid, accept |
| Design effectiveness | Ask whether the control should work |
| Operating effectiveness | Sample whether it did work in the period |

### Frameworks to open while you work
| Framework | Hands-on use |
|---|---|
| ASD Essentials (Oct 2026) | Rate actions with the four effectiveness values |
| ACSC Essential Eight | Score ML0 to ML3 with evidence. PSPF Policy 10 still names ML2 for many Commonwealth entities |
| ISO/IEC 27001:2022 | Build an SoA across Annex A themes and record inclusion reasons |
| NIST CSF 2.0 | Tag work as Govern, Identify, Protect, Detect, Respond, or Recover |
| Privacy Act / APPs / NDB | Map personal information flows and run the eligibility test |
| SOCI Act | Record 12-hour and 72-hour clocks where the entity is in scope |
| APRA CPS 234 | Record capability, testing, and notification duties |
| SOC 2 | Separate Type I design from Type II operating effectiveness and list CUECs |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [ASD / ACSC Essential Eight and ASD Essentials](https://www.cyber.gov.au/): official Australian source material. Open the Essential Eight and ASD Essentials pages and copy the control names into your worksheet.
- [NIST CSF 2.0 Reference Tool](https://www.nist.gov/cyberframework): map one finding to Govern through Recover.
- [CIS Controls and Benchmarks](https://www.cisecurity.org/): use as a practical safeguard checklist.
- [Cloud Security Alliance CAIQ](https://cloudsecurityalliance.org/): vendor questionnaire context for Lab 5.
- [OAIC Privacy and NDB guides](https://www.oaic.gov.au/): Privacy Act, APPs, and NDB assessment language.
- [freeCodeCamp cybersecurity](https://www.freecodecamp.org/news/tag/cybersecurity/): free security reading and labs.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Complete Labs 1-8 in order. Labs 1-2 Beginner, Labs 3-4 Intermediate, Labs 5-8 Advanced.

## Portfolio rule
Publish the worksheet, the evidence export, and one sentence on what the result proves. Do not publish secrets, real personal data, street addresses, or student IDs.
