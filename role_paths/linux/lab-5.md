# Lab 5 Advanced Capstone: Ubuntu hardening baseline

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Linux

## Overview and why it matters
This lab is part of the Linux path. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

Learning objectives:
- Apply a baseline hardening checklist
- Disable password SSH if keys work
- Verify listening services

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free Linux distribution. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM
- UFW
- OpenSSH

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local user named student.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named linux-labs for notes and screenshots.
7. Boot Ubuntu.
8. Create an SSH key with: ssh-keygen -t ed25519
9. Copy it with: ssh-copy-id student@127.0.0.1

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Harden the lab VM: updates, unattended upgrades, UFW default deny, SSH key login, and a listening-service review.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo apt update && sudo apt upgrade -y

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt update && sudo apt upgrade -y

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo apt install -y unattended-upgrades ufw

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt install -y unattended-upgrades ufw

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Confirm key login works: ssh -o PasswordAuthentication=no student@127.0.0.1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Confirm key login works: ssh -o PasswordAuthentication=no student@127.0.0.1

Expected output: The SSH client connects, or the lab records the exact error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Edit SSH config: sudo nano /etc/ssh/sshd_config

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Edit SSH config: sudo nano /etc/ssh/sshd_config

Expected output: The SSH config file opens in the editor.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Set: PasswordAuthentication no

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set: PasswordAuthentication no

Expected output: The SSH setting is saved in the config file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Set: PermitRootLogin no

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set: PermitRootLogin no

Expected output: The SSH setting is saved in the config file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: sudo sshd -t

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo sshd -t

Expected output: sshd -t returns no output, which means the config syntax is valid.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: sudo systemctl reload ssh

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo systemctl reload ssh

Expected output: The service command completes with no error, and a later status check shows the new state.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: sudo ufw default deny incoming

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw default deny incoming

Expected output: The firewall status shows the intended rules.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Run: sudo ufw default allow outgoing

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw default allow outgoing

Expected output: The firewall status shows the intended rules.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: sudo ufw allow OpenSSH

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw allow OpenSSH

Expected output: UFW reports that the OpenSSH or named rule was added.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 12
What you are doing: Run: sudo ufw enable

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw enable

Expected output: The firewall status shows the intended rules.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 13
What you are doing: Run: sudo ss -tulpn

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ss -tulpn

Expected output: The listening sockets include the expected port.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 14
What you are doing: Write a one-page hardening note listing each control and the verification command.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write a one-page hardening note listing each control and the verification command.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- SSH key login works.
- Password SSH is disabled.
- UFW is active.
- Only expected ports are listening.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: sudo ufw status verbose
2. Run: sudo sshd -T | grep -E 'passwordauthentication|permitrootlogin'
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Locked out of SSH:** Use the VM console and restore PasswordAuthentication yes until keys work.
- **sshd -t fails:** Fix the config syntax before reload.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the VM snapshot named linux-lab5-hardened.
2. Do not publish the VM to the internet.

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
Use [freeCodeCamp Linux](https://www.freecodecamp.org/news/tag/linux/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Password authentication was disabled before key login was proven, and UFW was enabled before OpenSSH was allowed. Recover access from the console, restore a safe order, and prove key login plus UFW status.

Hint: Use the VM console if SSH is locked out. Allow OpenSSH before enabling UFW.

Verification check: Key login works, password login fails, and `ufw status` shows OpenSSH allowed.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `sshd-config-snippet.txt`
- `ufw-status.txt`
- `key-login-proof.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
