# Lab 3 Intermediate: GitHub Actions CI

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: DevOps

## Overview and why it matters
This lab is part of the DevOps path. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

Learning objectives:
- Add a workflow
- Run tests on push
- Read the Actions log

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Git: Free version control. Link: https://git-scm.com/downloads
- GitHub: Free repository hosting and Actions. Link: https://github.com
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Terraform: Free infrastructure-as-code CLI. Link: https://developer.hashicorp.com/terraform/install
- GitHub repo
- GitHub Actions

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Git from https://git-scm.com/downloads.
2. Install Docker from https://docs.docker.com/get-docker/.
3. Install Python 3 and run: python3 --version
4. Install Terraform from https://developer.hashicorp.com/terraform/install.
5. Create a folder named devops-labs for repositories and notes.
6. Use the devops-lab1 or a new repo.
7. Add a tiny Python test file.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create .github/workflows/ci.yml that checks out the repo, sets up Python, and runs pytest or python -m unittest.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create tests/test_sample.py with a simple assertion.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create tests/test_sample.py with a simple assertion.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create the workflow file with on: push and a ubuntu-latest job.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create the workflow file with on: push and a ubuntu-latest job.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Commit and push.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Commit and push.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Open the Actions tab.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Open the Actions tab.

Expected output: The requested window, device, or page is visible on screen.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Wait for the workflow to finish.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Wait for the workflow to finish.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Open the job log and confirm the test ran.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Open the job log and confirm the test ran.

Expected output: The requested window, device, or page is visible on screen.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The workflow appears in Actions.
- The job succeeds.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the latest run is green.
2. Screenshot the log line that ran the test.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Workflow missing:** Confirm the file path is .github/workflows/ci.yml.
- **Test fails:** Fix the assertion and push again.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the workflow enabled.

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
