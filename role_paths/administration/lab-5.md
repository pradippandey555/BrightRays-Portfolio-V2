# Lab 5 Advanced Capstone: Hardened departmental file server

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Systems Administration

## Overview and why it matters
This lab is part of the Systems Administration path. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

Learning objectives:
- Create department folders
- Apply group permissions
- Document backup and access

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free server or desktop OS. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu environment on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM
- Samba or local share folder

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or enable WSL2 with: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local administrator user.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named admin-labs for notes and backups.
7. Boot Ubuntu.
8. Reuse itops users from Lab 1.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Build /srv/files with hr and it folders. HR files are not readable by helpdesk. IT files are writable by sysadmin.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo apt install -y samba

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt install -y samba

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo mkdir -p /srv/files/hr /srv/files/it

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo mkdir -p /srv/files/hr /srv/files/it

Expected output: The new folder exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo groupadd hrteam || true

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo groupadd hrteam || true

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: sudo chown -R sysadmin:itops /srv/files/it

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo chown -R sysadmin:itops /srv/files/it

Expected output: ls -l shows the intended owner and group.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: sudo chmod 770 /srv/files/it

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo chmod 770 /srv/files/it

Expected output: ls -ld shows the intended mode.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: sudo chown -R root:hrteam /srv/files/hr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo chown -R root:hrteam /srv/files/hr

Expected output: ls -l shows the intended owner and group.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: sudo chmod 770 /srv/files/hr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo chmod 770 /srv/files/hr

Expected output: ls -ld shows the intended mode.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Create a Samba share definition for /srv/files/it in /etc/samba/smb.conf if you want SMB access.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create a Samba share definition for /srv/files/it in /etc/samba/smb.conf if you want SMB access.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: sudo testparm

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo testparm

Expected output: testparm reports the Samba config as valid, or prints the exact error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Create a backup of /srv/files with tar.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create a backup of /srv/files with tar.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Write an access matrix showing who can read each folder.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write an access matrix showing who can read each folder.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Folder permissions match the access matrix.
- Backup archive exists.
- testparm reports no fatal errors if Samba is used.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: ls -ld /srv/files/hr /srv/files/it
2. Attempt access as helpdesk and record the result.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Permission denied unexpectedly:** Check group membership with id.
- **Samba fails:** Run testparm and fix the share stanza.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the access matrix and backup.
2. Do not expose Samba to the internet.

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
Use [PowerShell docs](https://learn.microsoft.com/en-us/powershell/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The departmental share is mode 777, a non-member can write, and there is no restore test. Harden to 770, prove the denied write, and restore one file from backup.

Hint: Test as the non-member. Do not test only as the owner.

Verification check: Non-member write fails, member write works, and restore hashes match.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ls-ld-share.txt`
- `denied-write.txt`
- `restore-hash.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
