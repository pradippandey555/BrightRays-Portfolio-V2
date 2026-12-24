# Lab 2 Beginner: Authorised Nmap reconnaissance

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cybersecurity

## Overview and why it matters
This lab is part of the Cybersecurity path. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

Learning objectives:
- Discover the Ubuntu host
- Scan TCP ports
- Record services

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- VirtualBox: Free hypervisor for isolated VMs. Link: https://www.virtualbox.org/wiki/Downloads
- Ubuntu 22.04: Free defender VM. Link: https://ubuntu.com/download/desktop
- Kali Linux: Free lab workstation for authorised tests. Link: https://www.kali.org/get-kali/
- Wireshark: Free packet analyser. Link: https://www.wireshark.org/download.html
- Nmap: Free host and port scanner for lab targets. Link: https://nmap.org/download.html
- Lab 1 VMs
- Nmap on Kali

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.
2. Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.
3. Download Kali Linux from https://www.kali.org/get-kali/.
4. Create two VMs and attach both to LabNet only.
5. Install both operating systems and take a snapshot named clean-start.
6. Create a folder named cyber-labs for notes, scans, and screenshots.
7. Restore lab1-clean snapshots.
8. Boot both VMs on LabNet.
9. On Kali run: sudo apt update && sudo apt install -y nmap

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Scan only 192.168.56.20, the Ubuntu lab host you own.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: On Kali run: nmap -sn 192.168.56.0/24

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Kali run: nmap -sn 192.168.56.0/24

Expected output: Nmap lists the lab host and any open ports found on that host only.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Confirm 192.168.56.20 is up.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Confirm 192.168.56.20 is up.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: nmap -sV -p- 192.168.56.20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: nmap -sV -p- 192.168.56.20

Expected output: Nmap lists the lab host and any open ports found on that host only.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Save output: nmap -sV -p- 192.168.56.20 -oN ~/ubuntu-scan.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save output: nmap -sV -p- 192.168.56.20 -oN ~/ubuntu-scan.txt

Expected output: Nmap lists the lab host and any open ports found on that host only.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: On Ubuntu run: sudo ss -tulpn

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Ubuntu run: sudo ss -tulpn

Expected output: The listening sockets include the expected port.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Compare open ports from ss with the Nmap result.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Compare open ports from ss with the Nmap result.

Expected output: Nmap lists the lab host and any open ports found on that host only.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Write three sentences describing the exposed services.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write three sentences describing the exposed services.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Nmap finds the Ubuntu host.
- Service versions are listed for open ports.
- The notes file exists.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Open ~/ubuntu-scan.txt
2. Confirm no scan was run against any public IP.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Host down:** Ping first and check LabNet.
- **Scan is slow:** Wait for -p- to finish or scan common ports with -F for a first pass.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the scan file in the lab journal.
2. Power off or snapshot the VMs.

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
Use [freeCodeCamp cybersecurity](https://www.freecodecamp.org/news/tag/cybersecurity/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The scan output lists a host outside LabNet because the range was too wide. Repeat an authorised scan of the lab range only, and write the open ports with service names.

Hint: Confirm the target CIDR before you scan. Never scan public ranges.

Verification check: The report lists only lab hosts and their open ports.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `nmap-lab-scan.txt`
- `authorised-scope.md`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
