# Lab 4 Intermediate: systemd, logs, and cron

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Linux

## Overview and why it matters
This lab is part of the Linux path. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

Learning objectives:
- Inspect a service
- Read logs
- Create a cron job

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free Linux distribution. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local user named student.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named linux-labs for notes and screenshots.
7. Boot Ubuntu.
8. Confirm Lab 3 SSH is installed.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
You will inspect ssh.service, read journal logs, and schedule a log snapshot.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: systemctl status ssh --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: systemctl status ssh --no-pager

Expected output: systemctl prints the service state, including active or the failure reason.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: journalctl -u ssh -n 20 --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: journalctl -u ssh -n 20 --no-pager

Expected output: Recent journal lines appear, including the service named in the command.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo mkdir -p /var/log/lab-snapshots

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo mkdir -p /var/log/lab-snapshots

Expected output: The new folder exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: crontab -e and choose nano if asked.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: crontab -e and choose nano if asked.

Expected output: The scheduled job is listed.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Add: */15 * * * * journalctl -u ssh -n 5 --no-pager > /tmp/ssh-snapshot.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Add: */15 * * * * journalctl -u ssh -n 5 --no-pager > /tmp/ssh-snapshot.txt

Expected output: The snapshot file is created and contains the requested SSH log lines.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Save and exit.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save and exit.

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: crontab -l

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: crontab -l

Expected output: The scheduled job is listed.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: sudo journalctl -n 10 --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo journalctl -n 10 --no-pager

Expected output: Recent service log lines appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Create a manual snapshot: journalctl -u ssh -n 5 --no-pager > ~/labs/ssh-snapshot.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create a manual snapshot: journalctl -u ssh -n 5 --no-pager > ~/labs/ssh-snapshot.txt

Expected output: The snapshot file is created and contains the requested SSH log lines.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- crontab -l shows the new job.
- ssh journal entries are visible.
- The snapshot file exists.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: ls -l ~/labs/ssh-snapshot.txt
2. Run: systemctl is-enabled ssh
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **crontab empty:** Re-run crontab -e and save.
- **No ssh logs:** Generate a local SSH login first.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the cron job or remove it with crontab -e after screenshots.
2. Keep the VM.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record the log or command that proves the change. For auth work, check `auth.log` or `journalctl -u ssh`.

## Deliberate fault
Stop a service or use the wrong permission, then diagnose with `systemctl status` or `ls -l` before changing anything else.

## Portfolio deliverable
Commands, expected output, verification, and cleanup note.

## Interview questions from this lab
- How do you investigate a service that will not start?
- Why is `chmod -R 777` a red flag?
- How do you confirm SSH hardening did not lock you out?

## Practice resource
Use [SadServers](https://sadservers.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The cron job never writes the snapshot because the script path is wrong, and ssh.service was stopped during testing. Repair the cron line, start ssh, and prove `crontab -l` plus the snapshot file.

Hint: Use absolute paths in cron. Then check `systemctl status ssh`.

Verification check: The snapshot file updates, and ssh is active.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `crontab-l.txt`
- `ssh-snapshot.txt`
- `systemctl-ssh.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
