# Lab 3 Intermediate: Local DNS and hosts-file resolution

Level: Intermediate
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Systems Administration

## Overview and why it matters
This lab is part of the Systems Administration path. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

Learning objectives:
- Resolve names locally
- Install dnsmasq for a lab zone
- Verify lookups

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free server or desktop OS. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu environment on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or enable WSL2 with: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local administrator user.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named admin-labs for notes and backups.
7. Boot Ubuntu.
8. Have nginx from Lab 2 or install it again.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create lab.local records so intranet.lab.local resolves to the local web server.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Edit hosts: sudo nano /etc/hosts

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Edit hosts: sudo nano /etc/hosts

Expected output: The hosts file opens or contains the new lab name entry.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Add: 127.0.0.1 intranet.lab.local

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Add: 127.0.0.1 intranet.lab.local

Expected output: The hosts file contains the intranet.lab.local entry.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: getent hosts intranet.lab.local

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: getent hosts intranet.lab.local

Expected output: The name resolves to the intended address.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: curl -I http://intranet.lab.local

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: curl -I http://intranet.lab.local

Expected output: The HTTP response headers or body for this step appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Optional: sudo apt install -y dnsmasq

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Optional: sudo apt install -y dnsmasq

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: If using dnsmasq, add address=/intranet.lab.local/127.0.0.1 to a config snippet and restart dnsmasq.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: If using dnsmasq, add address=/intranet.lab.local/127.0.0.1 to a config snippet and restart dnsmasq.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: dig intranet.lab.local or getent hosts intranet.lab.local

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: dig intranet.lab.local or getent hosts intranet.lab.local

Expected output: The name resolves to the intended address.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The lab name resolves to 127.0.0.1.
- HTTP works by name.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: getent hosts intranet.lab.local
2. Confirm curl by name succeeds.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Name does not resolve:** Check /etc/hosts spelling.
- **dnsmasq fails:** Port 53 may already be in use; keep the hosts-file method.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Remove the lab hosts entry if you no longer need it.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record the log or command that proved the service, account, or restore worked.

## Deliberate fault
Introduce one fault, such as a stopped service or a missing restore file. Read the status before changing settings.

## Portfolio deliverable
Change note: what changed, verification, and backout step.

## Interview questions from this lab
- How do you check a failed service?
- When did you last test a restore?
- Why read logs before rebooting?

## Practice resource
Use [freeCodeCamp Linux](https://www.freecodecamp.org/news/tag/linux/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
`intranet.lab.local` resolves to the wrong address after a hosts-file edit. Fix the entry, prove `getent hosts`, and write the backout line.

Hint: Check `/etc/hosts` for a duplicate or stale line.

Verification check: The name resolves to the intended address, and the backout is documented.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `hosts-snippet.txt`
- `getent-hosts.txt`
- `change-note.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
