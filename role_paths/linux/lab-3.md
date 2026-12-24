# Lab 3 Intermediate: Networking tools and SSH

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Linux

## Overview and why it matters
This lab is part of the Linux path. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

Learning objectives:
- Inspect addressing
- Install SSH
- Connect locally
- Capture a simple listening port

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free Linux distribution. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM
- OpenSSH server package

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local user named student.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named linux-labs for notes and screenshots.
7. Boot Ubuntu.
8. Confirm internet access with: ping -c 2 1.1.1.1

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
You will inspect IP settings, install OpenSSH, and confirm port 22 is listening on the lab VM only.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: ip addr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ip addr

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: ip route

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ip route

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo apt install -y openssh-server

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt install -y openssh-server

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: sudo systemctl enable --now ssh

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo systemctl enable --now ssh

Expected output: The service command completes with no error, and a later status check shows the new state.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: sudo systemctl status ssh --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo systemctl status ssh --no-pager

Expected output: systemctl prints the service state, including active or the failure reason.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: ss -tlnp | grep 22

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ss -tlnp | grep 22

Expected output: The listening sockets include the expected port.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: ssh student@127.0.0.1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ssh student@127.0.0.1

Expected output: The SSH client connects, or the lab records the exact error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Accept the host key, log in, then run: exit

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Accept the host key, log in, then run: exit

Expected output: The login or logout completes and the expected page appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: sudo ufw allow OpenSSH

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw allow OpenSSH

Expected output: UFW reports that the OpenSSH or named rule was added.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Run: sudo ufw enable

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw enable

Expected output: The firewall status shows the intended rules.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: sudo ufw status

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo ufw status

Expected output: The firewall status shows the intended rules.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- ssh service is active.
- Port 22 is listening.
- Local SSH login succeeds.
- UFW shows OpenSSH allowed.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: systemctl is-active ssh
2. Run: ss -tln | grep ':22'
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **ssh connection refused:** Install and start openssh-server.
- **UFW blocks you later:** Allow OpenSSH before enabling UFW.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Leave SSH running for later labs.
2. Do not expose the VM to the public internet.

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
Use [Killercoda](https://killercoda.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
SSH is installed but key login fails and password login still works. Fix permissions on `~/.ssh` and `authorized_keys`, then prove key login.

Hint: OpenSSH ignores keys if the home or `.ssh` directory is group-writable.

Verification check: Key login works. Record `ss -tln | grep 22` as well.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ssh-key-login.txt`
- `ssh-dir-perms.txt`
- `ss-listen.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
