# Lab 1 Beginner: Local users, groups, and admin checklist

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Systems Administration

## Overview and why it matters
This lab is part of the Systems Administration path. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

Learning objectives:
- Create users and groups
- Apply sudo carefully
- Write an admin checklist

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
7. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
8. Install Ubuntu with a local user named student.
9. Confirm the shell with: whoami && lsb_release -a

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create helpdesk and sysadmin users for a fictional Adelaide office lab.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo adduser helpdesk

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo adduser helpdesk

Expected output: The new user exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo adduser sysadmin

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo adduser sysadmin

Expected output: The new user exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo groupadd itops

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo groupadd itops

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: sudo usermod -aG itops helpdesk sysadmin

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo usermod -aG itops helpdesk sysadmin

Expected output: The command completes, and a later id check shows the new group membership.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: sudo usermod -aG sudo sysadmin

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo usermod -aG sudo sysadmin

Expected output: The command completes, and a later id check shows the new group membership.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: id helpdesk && id sysadmin

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: id helpdesk && id sysadmin

Expected output: The user and group IDs print for the named account.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Create checklist.txt with daily checks: disk, users, updates, backups.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create checklist.txt with daily checks: disk, users, updates, backups.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Both users exist.
- sysadmin can use sudo.
- The checklist file exists.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: getent passwd helpdesk sysadmin
2. Run: getent group itops
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **User exists already:** Use a new username.
- **sudo denied:** Add the user to the sudo group.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the users for later labs.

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
Use [Microsoft Learn](https://learn.microsoft.com/en-us/training/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The helpdesk user can run every sudo command. Remove full sudo, keep only the intended rights, and prove `id` and `sudo -l` match the checklist.

Hint: Read `sudo -l` as the helpdesk user, not as root.

Verification check: The user exists, group membership is correct, and sudo is least privilege.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `id-helpdesk.txt`
- `sudo-l.txt`
- `admin-checklist.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
