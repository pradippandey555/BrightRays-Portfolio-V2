# Lab 1 Beginner: Git and GitHub repository basics

Level: Beginner
Estimated time: 60 minutes
Cost: free resources only
Author: Pradip Pandey
Path: DevOps

## Overview and why it matters
This lab is part of the DevOps path. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

Learning objectives:
- Create a repo
- Commit files
- Push to GitHub

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Git: Free version control. Link: https://git-scm.com/downloads
- GitHub: Free repository hosting and Actions. Link: https://github.com
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Terraform: Free infrastructure-as-code CLI. Link: https://developer.hashicorp.com/terraform/install
- Git
- GitHub free account

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Git from https://git-scm.com/downloads.
2. Install Docker from https://docs.docker.com/get-docker/.
3. Install Python 3 and run: python3 --version
4. Install Terraform from https://developer.hashicorp.com/terraform/install.
5. Create a folder named devops-labs for repositories and notes.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create a local repo devops-lab1 with a README and push it to GitHub.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: mkdir devops-lab1 && cd devops-lab1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: mkdir devops-lab1 && cd devops-lab1

Expected output: The new folder exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: git init

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: git init

Expected output: Git reports the status, commit, or push result with no error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Create README.md with a project title.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create README.md with a project title.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: git add README.md

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: git add README.md

Expected output: Git reports the status, commit, or push result with no error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: git commit -m "Initial lab commit"

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: git commit -m "Initial lab commit"

Expected output: Git reports the status, commit, or push result with no error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Create an empty GitHub repository named devops-lab1.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create an empty GitHub repository named devops-lab1.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Add the remote and run: git push -u origin main

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Add the remote and run: git push -u origin main

Expected output: Git reports the status, commit, or push result with no error.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The GitHub repo shows the README.
- git log shows the commit.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Open the repo in the browser.
2. Run: git status
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Push rejected:** Pull first or confirm the remote URL.
- **Auth failed:** Use a GitHub personal access token or SSH key.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the repo for later labs.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record the pipeline stage that failed or passed and the log line that proves it.

## Deliberate fault
Break a test or Dockerfile path, read the Actions log, then restore the pipeline.

## Portfolio deliverable
Repository link, successful run note, and rollback step. No secrets in the workflow.

## Interview questions from this lab
- What does CI check on every push?
- How do you keep secrets out of Git?
- How would you roll back a bad change?

## Practice resource
Use [GitHub Skills](https://skills.github.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
A `.env` file with a fake token was committed. Remove it from the latest tree, add `.gitignore`, rotate the fake token, and prove `git log` no longer needs the secret to build.

Hint: Deleting the file now does not remove it from history. For this lab, remove it from the tree and document that a real incident would need history rewrite and rotation.

Verification check: `.env` is ignored, the fake token is rotated in the note, and the repo builds.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `gitignore.png`
- `git-log.txt`
- `secret-incident-note.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
