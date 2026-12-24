# Lab 1 Beginner: Isolated cybersecurity lab build

Level: Beginner
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cybersecurity

## Overview and why it matters
This lab is part of the Cybersecurity path. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

Learning objectives:
- Create an isolated host-only network
- Install Ubuntu and Kali
- Prove the VMs can ping each other

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- VirtualBox: Free hypervisor for isolated VMs. Link: https://www.virtualbox.org/wiki/Downloads
- Ubuntu 22.04: Free defender VM. Link: https://ubuntu.com/download/desktop
- Kali Linux: Free lab workstation for authorised tests. Link: https://www.kali.org/get-kali/
- Wireshark: Free packet analyser. Link: https://www.wireshark.org/download.html
- Nmap: Free host and port scanner for lab targets. Link: https://nmap.org/download.html
- VirtualBox
- Ubuntu ISO
- Kali ISO

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.
2. Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.
3. Download Kali Linux from https://www.kali.org/get-kali/.
4. Create two VMs and attach both to LabNet only.
5. Install both operating systems and take a snapshot named clean-start.
6. Create a folder named cyber-labs for notes, scans, and screenshots.
7. Open File > Tools > Network Manager and create a Host-only network named LabNet.
8. Create Ubuntu VM with adapter 1 attached to LabNet.
9. Create Kali VM with adapter 1 attached to LabNet.
10. Install both operating systems.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Kali is the analyst/attacker workstation. Ubuntu is the defender host. Both stay on LabNet with no bridged internet during scanning labs.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: On Ubuntu run: ip addr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Ubuntu run: ip addr

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: On Kali run: ip addr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Kali run: ip addr

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Set Ubuntu to 192.168.56.20/24 if DHCP is unavailable.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set Ubuntu to 192.168.56.20/24 if DHCP is unavailable.

Expected output: The copy exists beside the original file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Set Kali to 192.168.56.10/24 if needed.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set Kali to 192.168.56.10/24 if needed.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: From Kali ping -c 3 192.168.56.20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From Kali ping -c 3 192.168.56.20

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: From Ubuntu ping -c 3 192.168.56.10

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From Ubuntu ping -c 3 192.168.56.10

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Take snapshots named lab1-clean on both VMs.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Take snapshots named lab1-clean on both VMs.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Both VMs have LabNet addresses.
- Ping succeeds in both directions.
- Snapshots exist.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm adapters are Host-only, not Bridged.
2. Record both IP addresses.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **No ping:** Check both adapters use LabNet and firewalls allow ICMP.
- **No IP:** Enable DHCP on LabNet or set static IPs.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the VMs.
2. Do not bridge them to a public network.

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
Use [TryHackMe](https://tryhackme.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The Ubuntu VM can ping the internet because the adapter is bridged. Isolate both VMs on LabNet only, prove they can ping each other, and prove they cannot reach a public IP.

Hint: Check adapter 1 in VirtualBox. Bridged mode is the fault.

Verification check: LabNet ping works. Public ping fails.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `labnet-diagram.png`
- `ip-a-ubuntu.png`
- `isolation-test.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
