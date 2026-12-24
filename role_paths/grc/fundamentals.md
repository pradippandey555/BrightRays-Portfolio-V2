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
