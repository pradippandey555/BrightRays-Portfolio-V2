# Lab 1 Beginner: Ubuntu install and command-line navigation

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Linux

## Overview and why it matters
This lab is part of the Linux path. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

Learning objectives:
- Install Ubuntu
- Navigate directories
- Create a lab folder
- Read a man page

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Ubuntu 22.04: Free Linux distribution. Link: https://ubuntu.com/download/desktop
- VirtualBox: Free VM platform. Link: https://www.virtualbox.org/wiki/Downloads
- WSL2: Free Ubuntu on Windows. Link: https://learn.microsoft.com/windows/wsl/install
- VirtualBox or WSL2
- Ubuntu 22.04

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu
2. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.
3. Install Ubuntu with a local user named student.
4. Open a terminal.
5. Run: sudo apt update && sudo apt upgrade -y
6. Create a folder named linux-labs for notes and screenshots.
7. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
8. Confirm the shell with: whoami && lsb_release -a

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
You will create ~/labs/linux-lab1 and practise pwd, ls, cd, mkdir, cp, mv, and man.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Open a terminal.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open a terminal.

Expected output: A terminal window opens and shows a command prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: pwd

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: pwd

Expected output: The terminal prints the current directory path, usually the home folder.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: ls -la

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ls -la

Expected output: The terminal lists the files or folders in the current directory.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: mkdir -p ~/labs/linux-lab1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: mkdir -p ~/labs/linux-lab1

Expected output: The new folder exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: cd ~/labs/linux-lab1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: cd ~/labs/linux-lab1

Expected output: The prompt changes to the new directory. pwd confirms the new path.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: echo 'linux lab 1' > notes.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: echo 'linux lab 1' > notes.txt

Expected output: The command returns to the prompt. A later cat of the file shows the written text.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: cat notes.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: cat notes.txt

Expected output: The terminal prints the file contents.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: cp notes.txt notes-copy.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: cp notes.txt notes-copy.txt

Expected output: The copy exists beside the original file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: mv notes-copy.txt archive.txt

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: mv notes-copy.txt archive.txt

Expected output: The file appears under the new name and the old name is gone.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Run: man ls and quit with q.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: man ls and quit with q.

Expected output: The manual page opens. Press q to return to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: history | tail

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: history | tail

Expected output: The terminal prints the most recent commands, including the lab commands just used.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The lab directory exists.
- notes.txt and archive.txt both contain text.
- man ls opens the manual.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: ls -l ~/labs/linux-lab1
2. Confirm two files are present.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Permission denied:** Stay inside your home directory.
- **Command not found:** Check spelling and PATH.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the VM for later labs.
2. Do not delete Ubuntu yet.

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
Use [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
You are in the wrong directory and the lab folder was created under `/tmp`. Move or recreate `~/labs/linux-lab1`, prove `pwd` and `ls -la`, and write the path in the journal.

Hint: Run `pwd` before `mkdir`. Relative paths follow the current directory.

Verification check: `ls -ld ~/labs/linux-lab1` shows the folder in the home tree.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `pwd-ls.txt`
- `lab-folder.png`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
