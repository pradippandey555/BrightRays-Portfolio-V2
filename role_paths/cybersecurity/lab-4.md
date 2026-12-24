# Lab 4 Advanced: Wazuh detection on Ubuntu

Level: Advanced
Estimated time: 130 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cybersecurity

## Overview and why it matters
This lab is part of the Cybersecurity path. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

Learning objectives:
- Install Wazuh
- Generate authentication events
- Find the events in the dashboard

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- VirtualBox: Free hypervisor for isolated VMs. Link: https://www.virtualbox.org/wiki/Downloads
- Ubuntu 22.04: Free defender VM. Link: https://ubuntu.com/download/desktop
- Kali Linux: Free lab workstation for authorised tests. Link: https://www.kali.org/get-kali/
- Wireshark: Free packet analyser. Link: https://www.wireshark.org/download.html
- Nmap: Free host and port scanner for lab targets. Link: https://nmap.org/download.html
- Ubuntu VM with 4 GB RAM minimum
- Wazuh all-in-one installer

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.
2. Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.
3. Download Kali Linux from https://www.kali.org/get-kali/.
4. Create two VMs and attach both to LabNet only.
5. Install both operating systems and take a snapshot named clean-start.
6. Create a folder named cyber-labs for notes, scans, and screenshots.
7. Use a dedicated Ubuntu VM with at least 4 GB RAM.
8. Confirm internet access for package download.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Install the free Wazuh all-in-one stack, create failed SSH logins, and locate the alerts.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Download the installer: curl -sO https://packages.wazuh.com/4.7/wazuh-install.sh

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Download the installer: curl -sO https://packages.wazuh.com/4.7/wazuh-install.sh

Expected output: The HTTP response headers or body for this step appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo bash wazuh-install.sh -a

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo bash wazuh-install.sh -a

Expected output: The installer or container command completes, and the lab journal records the result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Record the admin password printed at the end.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record the admin password printed at the end.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Open https://localhost or the VM IP in a browser and accept the local certificate warning.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open https://localhost or the VM IP in a browser and accept the local certificate warning.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Log in with the printed admin credentials.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Log in with the printed admin credentials.

Expected output: The login or logout completes and the expected page appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Generate failed logins: ssh baduser@127.0.0.1 and enter a wrong password three times.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Generate failed logins: ssh baduser@127.0.0.1 and enter a wrong password three times.

Expected output: The SSH login fails, and the failure is recorded in the lab notes.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: In Wazuh, open Security events or Threat hunting.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: In Wazuh, open Security events or Threat hunting.

Expected output: The search or events view shows the matching lab alerts or an explicit empty result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Search for ssh or authentication failed.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Search for ssh or authentication failed.

Expected output: The search or events view shows the matching lab alerts or an explicit empty result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Open one alert and record rule id, timestamp, and username.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open one alert and record rule id, timestamp, and username.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Export or screenshot the alert.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Export or screenshot the alert.

Expected output: The file or screenshot is saved in the lab folder.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Wazuh dashboard loads.
- Failed SSH events appear.
- Alert details include time and user.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the Wazuh manager service is active.
2. Confirm the failed username appears in the alert.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Installer fails:** Use a clean Ubuntu VM with enough RAM and disk.
- **No alerts:** Generate more failed logins and wait one minute.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Stop the VM when finished.
2. Do not expose the Wazuh dashboard to the internet.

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
Use [LetsDefend](https://letsdefend.io/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The Wazuh rule fires on a planned admin SSH login as well as the attack burst. Tune the rule or add a documented exception, then retest malicious and benign cases.

Hint: A detection is unfinished until the benign look-alike is tested.

Verification check: The malicious case alerts. The benign admin case does not, or the exception is written down.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `wazuh-rule.xml`
- `true-positive.png`
- `benign-test.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
