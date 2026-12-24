# Lab 5 Advanced Capstone: Build, test, and scan pipeline

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey
Path: DevOps

## Overview and why it matters
This lab is part of the DevOps path. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

Learning objectives:
- Build the image in CI
- Run tests
- Add a free security check
- Document the pipeline

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Git: Free version control. Link: https://git-scm.com/downloads
- GitHub: Free repository hosting and Actions. Link: https://github.com
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Terraform: Free infrastructure-as-code CLI. Link: https://developer.hashicorp.com/terraform/install
- GitHub Actions
- Docker

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Git from https://git-scm.com/downloads.
2. Install Docker from https://docs.docker.com/get-docker/.
3. Install Python 3 and run: python3 --version
4. Install Terraform from https://developer.hashicorp.com/terraform/install.
5. Create a folder named devops-labs for repositories and notes.
6. Use the Lab 2 app and Lab 3 workflow as the starting point.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Extend CI to install dependencies, run tests, build the Docker image, and run a free check such as pip-audit or a simple Dockerfile lint. Publish the pipeline notes.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Add requirements or keep the standard library app.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Add requirements or keep the standard library app.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Update the workflow to run tests first.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Update the workflow to run tests first.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Add a docker build step.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Add a docker build step.

Expected output: Docker prints the container, image, or hello-world success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Add a free audit step such as python -m pip install pip-audit && pip-audit || true if dependencies exist.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Add a free audit step such as python -m pip install pip-audit && pip-audit || true if dependencies exist.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Push and watch the Actions run.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Push and watch the Actions run.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: If a step fails, fix it and push again.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: If a step fails, fix it and push again.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Write devops-lab5-pipeline.md describing each stage and the rollback plan.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Write devops-lab5-pipeline.md describing each stage and the rollback plan.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- CI runs test and build stages.
- The pipeline note explains each stage.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the latest Actions run includes the new steps.
2. Save the successful run URL.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Docker build fails in CI:** Check Dockerfile paths.
- **Audit tool missing:** Install it in the workflow before running it.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the repo public or private as you prefer.
2. Do not store secrets in the workflow file.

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
