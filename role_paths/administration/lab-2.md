# Lab 2 Beginner: Service install and health checks

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Systems Administration

## Overview and why it matters
This lab is part of the Systems Administration path. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

Learning objectives:
- Install nginx
- Start and enable the service
- Check logs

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
8. Update packages.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Install the free nginx web server and prove it is healthy.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo apt install -y nginx

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt install -y nginx

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo systemctl enable --now nginx

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo systemctl enable --now nginx

Expected output: The service status shows active, enabled, or the exact state required by the lab.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: systemctl status nginx --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: systemctl status nginx --no-pager

Expected output: The service status shows active, enabled, or the exact state required by the lab.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: curl -I http://127.0.0.1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: curl -I http://127.0.0.1

Expected output: The HTTP response headers or body for this step appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: sudo journalctl -u nginx -n 20 --no-pager

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo journalctl -u nginx -n 20 --no-pager

Expected output: Recent service log lines appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Open http://127.0.0.1 in a browser if the VM has a desktop.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open http://127.0.0.1 in a browser if the VM has a desktop.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- nginx is active.
- curl returns HTTP 200.
- The default page is served.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: systemctl is-enabled nginx
2. Run: ss -tln | grep ':80'
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Port 80 busy:** Stop the conflicting service or use another port.
- **curl fails:** Check systemctl status nginx.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Leave nginx installed or remove it with sudo apt remove nginx.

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
Use [SadServers](https://sadservers.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
nginx is installed but the health check fails. The service is stopped or the port is wrong. Read `systemctl status` and `journalctl` before restarting, then restore the service.

Hint: Do not reinstall first. Read status and the last 20 log lines.

Verification check: Status is active and the local HTTP check succeeds.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `systemctl-status.txt`
- `journalctl-nginx.txt`
- `health-check.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
