# Lab 5 Advanced Capstone: Mini incident response case

Level: Advanced Capstone
Estimated time: 140 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cybersecurity

## Overview and why it matters
This lab is part of the Cybersecurity path. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

Learning objectives:
- Detect suspicious activity
- Collect evidence
- Write an incident report

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- VirtualBox: Free hypervisor for isolated VMs. Link: https://www.virtualbox.org/wiki/Downloads
- Ubuntu 22.04: Free defender VM. Link: https://ubuntu.com/download/desktop
- Kali Linux: Free lab workstation for authorised tests. Link: https://www.kali.org/get-kali/
- Wireshark: Free packet analyser. Link: https://www.wireshark.org/download.html
- Nmap: Free host and port scanner for lab targets. Link: https://nmap.org/download.html
- Lab VMs
- Nmap
- Wireshark
- Wazuh or auth logs

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.
2. Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.
3. Download Kali Linux from https://www.kali.org/get-kali/.
4. Create two VMs and attach both to LabNet only.
5. Install both operating systems and take a snapshot named clean-start.
6. Create a folder named cyber-labs for notes, scans, and screenshots.
7. Start from clean snapshots.
8. Create a timeline document.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
A lab user reports unexpected SSH failures. You will collect scan data, packet evidence, and authentication logs, then write a one-page incident report.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Record the current time as detection time.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record the current time as detection time.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: From Kali, generate five failed SSH attempts against Ubuntu.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From Kali, generate five failed SSH attempts against Ubuntu.

Expected output: The failed login attempts complete, and the later log search can find them.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: On Ubuntu collect: sudo journalctl -u ssh -n 50 --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Ubuntu collect: sudo journalctl -u ssh -n 50 --no-pager

Expected output: Recent journal lines appear, including the service named in the command.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Capture the traffic in Wireshark during the failed logins.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Capture the traffic in Wireshark during the failed logins.

Expected output: The failed login attempts complete, and the later log search can find them.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run a local Nmap scan of the Ubuntu host and save the output.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run a local Nmap scan of the Ubuntu host and save the output.

Expected output: Nmap lists the lab host and any open ports found on that host only.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Identify source IP, target account, and timestamps.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Identify source IP, target account, and timestamps.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Write containment: disable the targeted account or block the source on the lab firewall.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write containment: disable the targeted account or block the source on the lab firewall.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Write eradication and recovery notes.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write eradication and recovery notes.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Write lessons learned and one detection improvement.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write lessons learned and one detection improvement.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Save the report as cyber-lab5-incident.md

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save the report as cyber-lab5-incident.md

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Timeline includes detection, evidence, and containment.
- Logs and packets support the findings.
- The report is saved.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Check the report has evidence references.
2. Confirm containment command output is captured.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Missing logs:** Reproduce the failed logins and collect journalctl again.
- **Report too vague:** Add timestamps and command output.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Restore clean snapshots after evidence is saved.
2. Keep the report, not the noisy VM state.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Ask what this lab would look like in logs. For authentication work, name 4624 or 4625, the logon type, and one Linux auth.log string. For detection work, write the query and one benign case that must not alert.

## Deliberate fault
Break one setting on purpose, such as the wrong log source or a rule that is too broad. Record the symptom, the check you ran, and the fix.

## Portfolio deliverable
Write the lab as a ticket: scope, evidence, competing explanations, verdict, and next action.

## Interview questions from this lab
- Walk me through a suspicious login.
- Which Event IDs matter for this case?
- How did you test that the detection does not fire on benign activity?

## Practice resource
Use [Blue Team Labs Online](https://blueteamlabs.online/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The incident note says 'possible brute force' with no Event ID, logon type, or timeline. Rebuild the case with evidence, competing explanations, and a Tier 2 handover.

Hint: Use the handover template: alert ID, time, user, host, IP, evidence, verdict, next action.

Verification check: A reviewer can accept or reject the verdict from the handover alone.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `timeline.csv`
- `evidence/`
- `handover.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
