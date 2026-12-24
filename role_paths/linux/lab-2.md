# Lab 2 Beginner: Users, groups, sudo, and permissions

Level: Beginner
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Linux

## Overview and why it matters
This lab is part of the Linux path. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

Learning objectives:
- Create a second user
- Use sudo
- Set file permissions

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free Linux distribution. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM from Lab 1

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local user named student.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named linux-labs for notes and screenshots.
7. Boot the Ubuntu VM.
8. Log in as student.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create user analyst, add it to a group, and lock down a reports directory.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo adduser analyst

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo adduser analyst

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Set a local lab password when prompted.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Set a local lab password when prompted.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo groupadd soclab

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo groupadd soclab

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: sudo usermod -aG soclab analyst

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo usermod -aG soclab analyst

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: id analyst

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: id analyst

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: sudo mkdir -p /srv/soclab/reports

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo mkdir -p /srv/soclab/reports

Expected output: The new folder exists. A later ls or file explorer view shows it.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: sudo chown -R analyst:soclab /srv/soclab

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo chown -R analyst:soclab /srv/soclab

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: sudo chmod 750 /srv/soclab/reports

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: sudo chmod 750 /srv/soclab/reports

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: ls -ld /srv/soclab/reports

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: ls -ld /srv/soclab/reports

Expected output: The terminal lists the files or folders in the current directory.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Switch user: su - analyst

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Switch user: su - analyst

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: echo finding > /srv/soclab/reports/lab2.txt

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: echo finding > /srv/soclab/reports/lab2.txt

Expected output: The command returns to the prompt. A later cat of the file shows the written text.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 12
What you are doing: Run: cat /srv/soclab/reports/lab2.txt

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Run: cat /srv/soclab/reports/lab2.txt

Expected output: The terminal prints the file contents.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- id analyst shows group soclab.
- Permissions on reports are drwxr-x---.
- analyst can write the report file.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: getent group soclab
2. Confirm student cannot write the reports directory without sudo.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **adduser fails:** Use sudo.
- **analyst cannot write:** Check owner and group with ls -ld.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the users for later labs.
2. Do not delete the VM.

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
