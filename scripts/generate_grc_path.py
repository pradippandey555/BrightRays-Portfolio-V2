#!/usr/bin/env python3
"""Generate the GRC fundamentals playbook and eight beginner GRC labs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "role_paths" / "grc"


def write(name, text):
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / name).write_text(text.strip() + "\n", encoding="utf-8")


FUNDAMENTALS = r'''
# Governance, Risk and Compliance: Fundamentals and Career Playbook

Role path: GRC
Audience: true beginners targeting entry-level GRC analyst roles
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 70 to 90 minutes

## 1. Day in the life of an entry-level GRC analyst
An entry-level GRC analyst in Australia or overseas spends the day collecting evidence, updating a risk register, checking whether a control actually operated, answering a vendor questionnaire, and writing a short note a manager can use. The work is careful, documented, and tied to a framework. It is study and lab work on this path, not a claim of employment.

A typical day can include:
- Opening the risk register and checking overdue treatments.
- Asking IT for a user-access export and checking it against leavers.
- Mapping a finding to ISO 27001, Essential Eight, or NIST CSF 2.0.
- Drafting a policy exception with an expiry date.
- Preparing a one-page status note for a manager.

## 2. Core GRC foundations
### Governance, risk, and compliance
- Governance is how the organisation decides, assigns ownership, and oversees security.
- Risk is the chance and impact of an event that could harm objectives.
- Compliance is meeting laws, contracts, policies, and chosen frameworks.

### Three Lines Model
- First line: operational teams that own and run controls.
- Second line: risk and compliance functions that advise, challenge, and monitor.
- Third line: internal audit that provides independent assurance.

### Policy hierarchy
- Policy: the mandatory intent, approved by leadership.
- Standard: the required configuration or rule that supports a policy.
- Procedure: the step-by-step method.
- Guideline: recommended practice that is not mandatory.

### Risk equations
- Inherent risk: risk before controls.
- Residual risk: risk remaining after controls.
- Risk score: Likelihood x Impact.
- Risk appetite: the amount of risk leadership is willing to accept.
- Risk tolerance: the acceptable variation around appetite.
- Four treatments: mitigate, transfer, avoid, accept.

### Control taxonomy
- By purpose: preventive, detective, corrective.
- By nature: administrative, technical, physical.
- Design effectiveness: is the control designed well enough to meet the objective?
- Operating effectiveness: did the control actually operate as designed during the period?

### SOC 2 and continuity basics
- SOC 2 Type I: design of controls at a point in time.
- SOC 2 Type II: operating effectiveness over a period.
- CUECs: complementary user entity controls the customer must operate.
- BIA: business impact analysis.
- RTO: recovery time objective.
- RPO: recovery point objective.
- MTPD: maximum tolerable period of disruption.
- BCP/DR: business continuity and disaster recovery plans.

## 3. Australian and global frameworks
### ASD Essentials (October 2026)
ASD Essentials evolves from the Essential Eight. It uses principles, actions, and domains, three priority phases, and effectiveness ratings: not assessed, not effective, partially effective, fully effective. Deployment is not effectiveness.

### ACSC Essential Eight
Eight strategies: application control, patch applications, Office macro settings, user application hardening, restrict administrative privileges, patch operating systems, multi-factor authentication, regular backups. Maturity levels ML0 to ML3. PSPF Policy 10 still names Essential Eight Maturity Level Two for non-corporate Commonwealth entities.

### ASD ISM
The Information Security Manual is the Australian government control catalogue. Essential Eight and ASD Essentials draw from it.

### ISO/IEC 27001:2022
Clauses 4 to 10 cover context, leadership, planning, support, operation, performance evaluation, and improvement. Annex A has 93 controls in four themes: organisational, people, physical, and technological. The Statement of Applicability records which controls apply and why.

### NIST CSF 2.0
Functions: Govern, Identify, Protect, Detect, Respond, Recover.

### NIST RMF and SP 800-53
The Risk Management Framework selects, implements, assesses, authorises, and monitors controls from SP 800-53.

### CIS Controls v8.1
A prioritised set of safeguards. Useful as a practical control checklist.

### SOC 2 Trust Services Criteria
Security is required. Availability, processing integrity, confidentiality, and privacy are optional criteria.

### APRA CPS 234
Information security standard for APRA-regulated entities. Covers capability, controls, testing, audit, and notification.

### Privacy Act 1988, APPs, and NDB
The Australian Privacy Principles govern personal information. The Notifiable Data Breaches scheme requires assessment of eligible breaches and notification to the OAIC and affected individuals. Organisations generally have 30 days to complete the assessment after becoming aware of a suspected eligible breach.

### SOCI Act
Security of Critical Infrastructure obligations can include 12-hour and 72-hour cyber incident reporting for relevant entities.

## 4. GRC tooling cheat sheet
These tools appear in job ads. This path uses free substitutes: spreadsheets, documents, and open-source checks.
- ServiceNow GRC, Archer, Vanta, Drata, OneTrust: commercial GRC platforms.
- Jira and Confluence: tickets and policy pages.
- Excel or Google Sheets: registers, SoA, and heatmaps.
- Power BI: risk and audit dashboards.
- Microsoft Purview and Azure Policy: cloud governance.
- AWS Audit Manager: AWS evidence collection.

Free lab tools:
- LibreOffice Calc or Google Sheets
- A text editor
- Ubuntu with Lynis or OpenSCAP if available
- GitHub for portfolio artefacts

## 5. Twelve-week study and portfolio roadmap
1. Week 1: Read this playbook and finish Lab 1 policy suite.
2. Week 2: Build the ISO 27001 SoA in Lab 2.
3. Week 3: Build the risk register and heatmap in Lab 3.
4. Week 4: Complete the Essential Eight and ASD Essentials assessment in Lab 4.
5. Week 5: Review a fictional SaaS vendor in Lab 5.
6. Week 6: Practise audit evidence and findings in Lab 6.
7. Week 7: Complete the privacy and NDB playbook in Lab 7.
8. Week 8: Run the capstone GRC pack in Lab 8.
9. Week 9: Rewrite every artefact in plain executive language.
10. Week 10: Practise the interview questions in this playbook.
11. Week 11: Map each artefact to a job-ad requirement.
12. Week 12: Publish sanitised artefacts and rehearse a 10-minute walkthrough.

Certification pathway to study, not claimed as held: ISC2 CC, Security+, SC-900, ISO 27001 Foundation.

## 6. Glossary
- Asset: something of value, such as data, a system, or a service.
- Control: a measure that reduces risk.
- Evidence: proof that a control is designed or operating.
- Finding: a gap between required and actual practice.
- Gap assessment: comparison of current state to a framework.
- Heatmap: a visual of likelihood versus impact.
- ISMS: information security management system.
- Likelihood: chance of occurrence.
- Impact: consequence if the event occurs.
- Owner: the person accountable for a risk or control.
- Residual risk: risk left after treatment.
- SoA: Statement of Applicability.
- Treatment: the chosen response to a risk.
- Vendor risk: risk introduced by a supplier or SaaS provider.

## 7. Cheat sheet
- Write the requirement first, then the control, then the evidence.
- Score inherent risk before residual risk.
- Never close a risk without an owner and a review date.
- A policy without a standard or procedure is hard to audit.
- Record inclusion and exclusion reasons in the SoA.
- Keep screenshots and exports sanitised.

## 8. Common pitfalls
- Copying a policy without naming the organisation, owner, and review date.
- Scoring residual risk lower without evidence that the control works.
- Treating a tool install as proof of Essential Eight maturity.
- Ignoring CUECs when reading a SOC 2 report.
- Missing the NDB assessment clock.
- Publishing personal data in a portfolio artefact.

## 9. Entry-level GRC interview questions and model answers
1. What is the difference between governance, risk, and compliance? Governance sets direction and oversight. Risk identifies and treats uncertainty. Compliance checks that obligations are met.
2. What is inherent versus residual risk? Inherent risk exists before controls. Residual risk remains after controls.
3. What are the four risk treatments? Mitigate, transfer, avoid, accept.
4. What is a Statement of Applicability? The ISO 27001 record of which Annex A controls apply, why, and how they are implemented.
5. What is the difference between design and operating effectiveness? Design asks whether the control should work. Operating effectiveness asks whether it did work during the period.
6. What is SOC 2 Type I versus Type II? Type I is design at a point in time. Type II is operating effectiveness over a period.
7. What is a CUEC? A control the customer must operate for the vendor control to be effective.
8. What are RTO and RPO? RTO is how quickly a service must return. RPO is how much data loss is tolerable.
9. What is Essential Eight ML2? A maturity level still named in PSPF Policy 10. It is not the same as ASD Essentials effectiveness ratings.
10. What changed with ASD Essentials? It uses priority phases and effectiveness ratings rather than only E8 maturity levels.
11. What is an eligible data breach? Unauthorised access or disclosure of personal information that is likely to result in serious harm.
12. What is the NDB assessment expectation? Assess a suspected eligible breach and notify if required. The assessment is generally completed within 30 days.
13. What would you put in a risk register? ID, asset, threat, vulnerability, likelihood, impact, inherent score, controls, residual score, owner, treatment, review date.
14. How do you review a vendor? Check questionnaire answers, assurance reports, CUECs, MFA, data location, and breach notice terms.
15. How do you write an audit finding? Criteria, condition, cause, effect, recommendation.
16. What evidence would you collect for access control? User listing, leaver check, MFA status, and privileged account review.

## 10. Job-readiness checklist
- I can explain governance, risk, and compliance in plain English.
- I can build a policy hierarchy and a RACI.
- I can complete an SoA with inclusion reasons.
- I can score inherent and residual risk.
- I can assess Essential Eight and ASD Essentials with evidence.
- I can review a vendor pack and write a conditional approval memo.
- I can write an audit finding and a CAPA tracker.
- I can run an NDB eligibility assessment.
- I can assemble a short board pack.

## 11. First action
Open Lab 1 and create the policy suite folder before writing any policy text.
'''


def lab(title, level, minutes, objective, scenario, columns, steps, expected, verify, trouble, cleanup):
    def expected_for(step):
        text = step.lower()
        if "csv" in text or "workbook" in text or "register" in text or "add rows" in text:
            return "The spreadsheet opens and shows the required columns or rows for this step."
        if "write" in text or "memo" in text or "finding" in text or "pack" in text:
            return "The document is saved and contains the sections named in this step."
        if "map" in text or "score" in text or "rate" in text:
            return "Each mapped or scored item has a value and a short reason."
        if "save" in text or "export" in text:
            return "The files are saved in the lab folder and can be reopened."
        return "The artefact named in this step exists and can be checked by another person."

    step_block = "\n\n".join(
        f"### Step {i}\nWhat you are doing: {step}\n\nWhy this step matters: GRC work is only useful if another person can repeat it and check the evidence.\n\nDo this now: {step}\n\nExpected output: {expected_for(step)}"
        for i, step in enumerate(steps, 1)
    )
    return f"""
# {title}

Level: {level}
Estimated time: {minutes} minutes
Cost: free resources only
Author: Pradip Pandey
Path: Governance, Risk and Compliance

## Overview and why it matters
{objective}

This lab uses a fictional Adelaide organisation called Harbour Lane Services. Do not use real personal data.

## Step 0 - Basic environment and tool setup
1. Create a folder named `grc-labs`.
2. Open LibreOffice Calc from https://www.libreoffice.org/download/download/ or Google Sheets at https://sheets.google.com.
3. Open a text editor for policies and memos.
4. Create a subfolder named `{title.split(':')[0].lower().replace(' ', '-')}`.
5. Confirm you can save a spreadsheet and a document in that folder.
6. Keep a notes file named `lab-journal.md`.

## Lab scenario
{scenario}

## Spreadsheet columns or template fields
{columns}

## Granular step-by-step procedure
{step_block}

## Expected results
{expected and chr(10).join('- ' + item for item in expected)}

## Verification and testing
{chr(10).join(f'{i}. {item}' for i, item in enumerate(verify, 1))}

## Troubleshooting
{chr(10).join('- ' + item for item in trouble)}

## Cleanup and portfolio artefact packaging
{chr(10).join(f'{i}. {item}' for i, item in enumerate(cleanup, 1))}

Save sanitised copies only. Remove real names, emails, and secrets before publishing.
"""


LABS = [
    lab(
        "Lab 1: Information Security Policy Suite and Governance Hierarchy",
        "Beginner", 90,
        "Create a starter policy suite: information security policy, acceptable use policy, access control policy, MFA standard, RACI matrix, and document control table aligned to NIST CSF 2.0 Govern and ISO 27001 Clause 5.",
        "Harbour Lane Services has no written security policies. Leadership wants a first governance pack.",
        "Document control columns: Document ID, Title, Owner, Version, Status, Review date, Classification.\nRACI columns: Activity, Responsible, Accountable, Consulted, Informed.",
        [
            "Create document-control.csv with the columns listed above.",
            "Add rows for ISP-001 Information Security Policy, AUP-001 Acceptable Use Policy, ACP-001 Access Control Policy, and MFA-001 MFA Standard.",
            "Write ISP-001 with purpose, scope, roles, and review cycle.",
            "Write AUP-001 covering acceptable use, prohibited use, and monitoring notice.",
            "Write ACP-001 covering unique IDs, least privilege, and leavers.",
            "Write MFA-001 requiring MFA for email, VPN, and admin access.",
            "Create raci.csv and assign Responsible, Accountable, Consulted, and Informed for policy approval, access review, and incident notice.",
            "Map each document to NIST CSF 2.0 GV and ISO 27001 Clause 5 leadership.",
            "Save all files in the lab folder and record the filenames in the journal.",
        ],
        [
            "The document control table lists four controlled documents.",
            "Each policy has an owner and review date.",
            "The RACI names one Accountable person for each activity.",
            "The mapping note cites GV and Clause 5.",
        ],
        [
            "Open document-control.csv and confirm four rows.",
            "Confirm every policy file opens and names an owner.",
            "Confirm the RACI has no blank Accountable cell.",
        ],
        [
            "If a policy has no owner, add one before review.",
            "If the RACI has two Accountable people, choose one.",
            "If the review date is missing, set a date 12 months ahead.",
        ],
        [
            "Keep the policy suite in the lab folder.",
            "Export PDF copies for the portfolio.",
            "Do not publish real employee names.",
        ],
    ),
    lab(
        "Lab 2: ISO/IEC 27001:2022 Statement of Applicability and ISMS Gap Assessment",
        "Beginner", 110,
        "Build an SoA workbook across Annex A themes, score maturity, record inclusion or exclusion reasons, and create a remediation backlog.",
        "The fictional ISMS is new. Leadership wants to know which Annex A controls apply.",
        "SoA columns: Control ID, Theme, Control name, Applicable, Justification, Implementation status, Maturity 0-5, Evidence, Gap, Owner, Due date.",
        [
            "Create soa.csv with the columns listed above.",
            "Add sample controls from each theme: organisational, people, physical, technological. Include at least 12 controls.",
            "Mark each control Applicable Yes or No and write a justification.",
            "Score maturity from 0 to 5 using current fictional evidence.",
            "Write the gap for every control scored below 3.",
            "Create backlog.csv with Gap, Priority, Owner, Due date.",
            "Write a one-page ISMS gap summary.",
        ],
        [
            "The SoA includes all four Annex A themes.",
            "Every row has a justification.",
            "The backlog lists only controls with a gap.",
        ],
        [
            "Filter Applicable = Yes and confirm justifications exist.",
            "Confirm no maturity score is blank.",
            "Confirm the summary matches the backlog count.",
        ],
        [
            "If a control is excluded, the justification must say why.",
            "If maturity is 5 with no evidence, lower the score.",
            "If the backlog is empty, recheck scores below 3.",
        ],
        [
            "Save soa.csv, backlog.csv, and the summary.",
            "Keep the workbook sanitised.",
        ],
    ),
    lab(
        "Lab 3: Enterprise Cyber Risk Register, 5x5 Heatmap and Risk Treatment Plan",
        "Intermediate", 110,
        "Build a risk register with inherent and residual scores, appetite threshold, exception form, and a one-page executive memo.",
        "Harbour Lane Services needs a first cyber risk register before a leadership meeting.",
        "Register columns: Risk ID, Asset, Threat, Vulnerability, Likelihood 1-5, Impact 1-5, Inherent score, Existing controls, Residual likelihood, Residual impact, Residual score, Treatment, Owner, Review date.\nFormula: Inherent score = Likelihood x Impact. Residual score = Residual likelihood x Residual impact.",
        [
            "Create risk-register.csv with the columns listed above.",
            "Add at least eight fictional risks, including phishing, lost laptop, vendor outage, and unpatched VPN.",
            "Enter the inherent score formula in the spreadsheet.",
            "Enter the residual score formula.",
            "Set appetite: residual score 10 or higher needs treatment this quarter.",
            "Create a 5x5 heatmap using the residual scores.",
            "Write exception-form.md for one accepted risk, with expiry date.",
            "Write executive-risk-memo.md in one page.",
        ],
        [
            "Every risk has an owner and review date.",
            "Inherent and residual scores calculate correctly.",
            "The memo names the top three residual risks.",
        ],
        [
            "Recalculate two scores by hand.",
            "Confirm no residual score is higher than its inherent score without explanation.",
            "Confirm the exception has an expiry date.",
        ],
        [
            "If the formula shows text, check the cells are numbers.",
            "If residual risk rose, record why the control is weak.",
            "If the memo is longer than one page, cut background detail.",
        ],
        [
            "Save the register, heatmap screenshot, exception, and memo.",
            "Do not include real incident data.",
        ],
    ),
    lab(
        "Lab 4: ACSC Essential Eight and ASD Essentials Maturity Assessment",
        "Intermediate", 120,
        "Assess all eight Essential Eight strategies, map them to ASD Essentials, include PSPF Policy 10 context, and write a 90-day roadmap.",
        "A fictional SME reports ML1. Leadership wants an evidence-based assessment and a 90-day plan.",
        "Workbook columns: Strategy, Current ML, Target ML, Evidence, Gap, ASD Essentials phase, Effectiveness rating, Action, Owner, Due date.",
        [
            "Create e8-assessment.csv with the columns listed above.",
            "Add one row for each Essential Eight strategy.",
            "Score current maturity ML0 to ML3 using fictional evidence.",
            "Rate ASD Essentials effectiveness as not assessed, not effective, partially effective, or fully effective.",
            "Note that PSPF Policy 10 still names Essential Eight ML2 for non-corporate Commonwealth entities.",
            "Write a 90-day roadmap with three phases.",
            "Write a short executive note that E8 maturity does not automatically convert to ASD Essentials ratings.",
        ],
        [
            "All eight strategies are scored.",
            "Each row has evidence or a stated evidence gap.",
            "The roadmap has owners and dates.",
        ],
        [
            "Confirm eight strategy rows.",
            "Confirm every effectiveness rating uses the four allowed values.",
            "Confirm the executive note mentions both frameworks.",
        ],
        [
            "If a strategy is marked ML2 with no evidence, lower the score.",
            "If ASD Essentials is marked fully effective from a tool install alone, change it to partially effective.",
            "If the roadmap has no owner, assign one.",
        ],
        [
            "Save the workbook and 90-day roadmap.",
            "Keep the assessment fictional and sanitised.",
        ],
    ),
    lab(
        "Lab 5: Third-Party Vendor Risk Management and SaaS Security Review",
        "Advanced", 110,
        "Review a fictional SaaS vendor using a CAIQ-Lite style questionnaire, a simulated SOC 2 Type II and CUEC review, and a conditional approval memo.",
        "Harbour Lane Services wants to buy a fictional helpdesk SaaS called TicketNest.",
        "Review columns: Question ID, Domain, Vendor answer, Evidence, Red flag, Follow-up.\nRed-flag checks: MFA, Australian data location, breach notice SLA, encryption, subprocessors.",
        [
            "Create vendor-review.csv with the columns listed above.",
            "Add at least 12 CAIQ-Lite style questions.",
            "Record fictional vendor answers and evidence.",
            "Review a simulated SOC 2 Type II summary and list CUECs the customer must operate.",
            "Flag missing MFA, unclear data location, or a weak breach SLA.",
            "Write conditional-approval-memo.md with approve, conditional approve, or reject.",
        ],
        [
            "The questionnaire has evidence or a follow-up for every high-risk answer.",
            "CUECs are listed separately from vendor controls.",
            "The memo states the decision and conditions.",
        ],
        [
            "Confirm MFA, data location, and breach SLA were checked.",
            "Confirm the memo matches the red flags.",
            "Confirm no real vendor confidential report is used.",
        ],
        [
            "If the vendor says yes with no evidence, mark follow-up required.",
            "If data location is blank, treat it as a red flag.",
            "If CUECs are ignored, the review is incomplete.",
        ],
        [
            "Save the questionnaire and memo.",
            "Do not upload real SOC 2 reports.",
        ],
    ),
    lab(
        "Lab 6: Internal Audit Readiness, PBC Evidence Collection and Control Testing",
        "Advanced", 120,
        "Build a PBC tracker, collect fictional technical evidence, test design versus operating effectiveness, and write an audit finding with a CAPA tracker.",
        "An internal audit of access control and backups is due in 30 days.",
        "PBC columns: Request ID, Control, Evidence requested, Source, Received, Reviewer, Result.\nFinding fields: Criteria, Condition, Cause, Effect, Recommendation.\nCAPA columns: Finding ID, Action, Owner, Due date, Status.",
        [
            "Create pbc-tracker.csv with the columns listed above.",
            "Add requests for user access review CSV, MFA status, patch status, and backup restore log.",
            "Create fictional evidence files: access-review.csv, mfa-status.csv, patch-log.csv, backup-restore-log.csv.",
            "Test design effectiveness: is the control designed to meet the objective?",
            "Test operating effectiveness: take a sample of five users or five backup dates.",
            "Write one finding using Criteria, Condition, Cause, Effect, Recommendation.",
            "Create capa-tracker.csv and add the corrective action.",
        ],
        [
            "Every PBC request has a status.",
            "The sample result is recorded.",
            "The finding uses all five required fields.",
        ],
        [
            "Confirm the sample size is written down.",
            "Confirm the finding recommendation is actionable.",
            "Confirm CAPA has an owner and due date.",
        ],
        [
            "If evidence is missing, mark the PBC request outstanding.",
            "If the sample is too small, say so in the limitation.",
            "If the finding has no criteria, add the policy or framework clause.",
        ],
        [
            "Save the tracker, evidence, finding, and CAPA.",
            "Use fictional user names only.",
        ],
    ),
    lab(
        "Lab 7: Australian Privacy Act, Notifiable Data Breaches and Regulatory Notification Playbook",
        "Advanced", 120,
        "Complete a privacy impact assessment, APP data-flow map, NDB eligibility assessment, and a notification matrix for OAIC, SOCI, and APRA CPS 234.",
        "A fictional laptop with customer contact details was lost. Leadership needs a privacy playbook.",
        "PIA fields: Project, Personal information, Purpose, APP risks, Mitigations, Residual privacy risk.\nNDB fields: Unauthorised access or disclosure, Likely serious harm, Remediation, Eligible breach, Notify OAIC, Notify individuals.\nNotification matrix columns: Regime, Trigger, Timeframe, Recipient, Owner.",
        [
            "Write pia.md using the PIA fields.",
            "Draw or list the data flow: collection, storage, use, disclosure, retention.",
            "Complete ndb-assessment.md for the lost laptop scenario.",
            "Decide whether the breach is eligible and record the reasoning.",
            "Create notification-matrix.csv with OAIC NDB, SOCI 12-hour and 72-hour awareness, and APRA CPS 234 notification awareness.",
            "Write a short customer notice draft with no real personal data.",
        ],
        [
            "The PIA names the personal information and residual risk.",
            "The NDB assessment answers eligibility with reasons.",
            "The matrix lists trigger, timeframe, and owner.",
        ],
        [
            "Confirm the assessment records the 30-day NDB assessment expectation.",
            "Confirm SOCI and APRA rows are marked as awareness items unless the fictional entity is in scope.",
            "Confirm the notice draft contains no real customer data.",
        ],
        [
            "If serious harm is unclear, record the missing facts.",
            "If the entity is not critical infrastructure, do not claim a SOCI report is required.",
            "If the entity is not APRA-regulated, mark CPS 234 as not applicable.",
        ],
        [
            "Save the PIA, assessment, matrix, and notice draft.",
            "Keep all personal information fictional.",
        ],
    ),
    lab(
        "Lab 8: Capstone Cloud Compliance-as-Code, BIA/BCP and Board-Ready GRC Executive Pack",
        "Capstone", 150,
        "Run free posture checks, map findings to ISO 27001, Essential Eight, and NIST CSF 2.0, complete a BIA, and assemble a quarterly GRC pack.",
        "Harbour Lane Services wants a first quarterly GRC pack for a fictional leadership meeting.",
        "Findings columns: Finding ID, Source, Technical detail, ISO 27001, Essential Eight, NIST CSF 2.0, Risk, Owner.\nBIA columns: Service, MTPD, RTO, RPO, Dependency, Owner.\nBoard pack sections: posture, top risks, audit status, privacy, decisions needed.",
        [
            "Install a free checker if available: Lynis from the Ubuntu repository with `sudo apt install -y lynis`, or document a manual CIS-style checklist if Lynis is unavailable.",
            "Run `sudo lynis audit system` or complete the manual checklist.",
            "Create findings.csv and map each finding to ISO 27001, Essential Eight, and NIST CSF 2.0.",
            "Complete bia.csv with at least four services and RTO, RPO, and MTPD.",
            "Write a short BCP note for the highest-priority service.",
            "Assemble board-pack.md with the five required sections.",
            "Add a decisions-needed list for leadership.",
        ],
        [
            "Findings are mapped to all three frameworks.",
            "The BIA includes RTO, RPO, and MTPD.",
            "The board pack is readable by a non-specialist.",
        ],
        [
            "Confirm every finding has an owner.",
            "Confirm RTO is not longer than MTPD without explanation.",
            "Confirm the board pack names decisions, not only technical detail.",
        ],
        [
            "If Lynis is unavailable, use the manual checklist and say so.",
            "If a mapping is uncertain, mark it provisional.",
            "If the board pack is too technical, add a plain-language summary.",
        ],
        [
            "Save findings, BIA, BCP note, and board pack.",
            "Remove hostnames or usernames that identify a real system.",
            "This capstone is a lab artefact, not a claim of production compliance.",
        ],
    ),
]


def main():
    write("fundamentals.md", FUNDAMENTALS)
    for index, content in enumerate(LABS, 1):
        write(f"lab-{index}.md", content)
    print("Wrote GRC fundamentals and 8 labs")


if __name__ == "__main__":
    main()
