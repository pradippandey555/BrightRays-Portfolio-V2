# Lab 4 Intermediate: Patching and file backups

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Systems Administration

## Overview and why it matters
This lab is part of the Systems Administration path. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

Learning objectives:
- Apply updates
- Create a backup archive
- Restore a test file

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free server or desktop OS. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu environment on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- Ubuntu VM
- tar

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or enable WSL2 with: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local administrator user.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named admin-labs for notes and backups.
7. Boot Ubuntu.
8. Create ~/ops-data with two text files.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Patch the VM, back up ~/ops-data, delete a file, and restore it.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: mkdir -p ~/ops-data && echo alpha > ~/ops-data/a.txt && echo beta > ~/ops-data/b.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: mkdir -p ~/ops-data && echo alpha > ~/ops-data/a.txt && echo beta > ~/ops-data/b.txt

Expected output: The command returns to the prompt. A later cat of the file shows the written text.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo apt update && sudo apt upgrade -y

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt update && sudo apt upgrade -y

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: tar -czvf ~/ops-data-backup.tgz -C ~ ops-data

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: tar -czvf ~/ops-data-backup.tgz -C ~ ops-data

Expected output: The archive is created or listed without error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: rm ~/ops-data/a.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: rm ~/ops-data/a.txt

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: tar -xzvf ~/ops-data-backup.tgz -C ~

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: tar -xzvf ~/ops-data-backup.tgz -C ~

Expected output: The archive is created or listed without error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: cat ~/ops-data/a.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: cat ~/ops-data/a.txt

Expected output: The terminal prints the file contents.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Record the backup filename and restore result.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record the backup filename and restore result.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Updates complete.
- The archive exists.
- a.txt is restored with alpha.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: tar -tzvf ~/ops-data-backup.tgz
2. Confirm a.txt exists after restore.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **tar fails:** Check the source path.
- **Restore missing file:** Extract to the correct parent directory.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep one backup archive in the journal folder.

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
The backup archive exists, but restore fails because the archive was created from the wrong folder. Recreate the backup, restore to a second path, and compare hashes.

Hint: List the archive with `tar -tzf` before you trust it.

Verification check: Restored file hashes match the originals.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `backup.tgz.listing.txt`
- `sha256-compare.txt`
- `restore-note.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
