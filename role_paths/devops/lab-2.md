# Lab 2 Beginner: Dockerise a tiny Python app

Level: Beginner
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey
Path: DevOps

## Overview and why it matters
This lab is part of the DevOps path. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

Learning objectives:
- Write a tiny app
- Create a Dockerfile
- Run the container

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Git: Free version control. Link: https://git-scm.com/downloads
- GitHub: Free repository hosting and Actions. Link: https://github.com
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Terraform: Free infrastructure-as-code CLI. Link: https://developer.hashicorp.com/terraform/install
- Docker
- Python 3

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Git from https://git-scm.com/downloads.
2. Install Docker from https://docs.docker.com/get-docker/.
3. Install Python 3 and run: python3 --version
4. Install Terraform from https://developer.hashicorp.com/terraform/install.
5. Create a folder named devops-labs for repositories and notes.
6. Create folder devops-lab2.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Serve a one-line Python HTTP app from a container on port 8000.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create app.py that prints hello from devops lab 2 using http.server or Flask if already installed.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create app.py that prints hello from devops lab 2 using http.server or Flask if already installed.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create Dockerfile with FROM python:3.11-slim, COPY, and CMD.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create Dockerfile with FROM python:3.11-slim, COPY, and CMD.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: docker build -t devops-lab2 .

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker build -t devops-lab2 .

Expected output: Docker completes the build or run and prints the container or image result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: docker run --rm -p 8000:8000 devops-lab2

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker run --rm -p 8000:8000 devops-lab2

Expected output: Docker completes the build or run and prints the container or image result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Open http://localhost:8000 or curl it.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open http://localhost:8000 or curl it.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: docker images

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker images

Expected output: Docker completes the command and prints the container or image result.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The image builds.
- The container responds on port 8000.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: docker ps while the container is running.
2. Confirm curl returns the lab message.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Port conflict:** Map 8001:8000.
- **Build fails:** Check Dockerfile filenames and context.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Stop the container.
2. Keep the image for Lab 3 if useful.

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
Use [Play with Docker](https://labs.play-with-docker.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The container exits immediately. `docker logs` shows the app bound to localhost inside the container. Fix the bind address or port publish, rebuild, and prove the page loads.

Hint: Read `docker logs` and `docker ps -a` before rewriting the app.

Verification check: The container stays up and the published port returns the app text.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `Dockerfile`
- `docker-logs.txt`
- `curl-success.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
