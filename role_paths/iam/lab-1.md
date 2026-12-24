# Lab 1 Beginner: Docker install and Keycloak first start

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Identity and Access Management

## Overview and why it matters
This lab is part of the Identity and Access Management path. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

Learning objectives:
- Install Docker
- Run Keycloak
- Open the admin console

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Keycloak: Free identity server run as a container. Link: https://www.keycloak.org/downloads
- Docker
- Ubuntu or WSL2

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Ubuntu or enable WSL2.
2. Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io
3. Create a folder named iam-labs for notes and screenshots.
4. Keep Keycloak on localhost only.
5. Install VirtualBox from https://www.virtualbox.org or enable WSL2 on Windows.
6. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
7. Install Ubuntu with a local user named student.
8. Open a terminal and run: sudo apt update && sudo apt upgrade -y
9. Confirm the shell with: whoami && lsb_release -a

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Run Keycloak in development mode on localhost for lab use only.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: sudo apt install -y docker.io

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo apt install -y docker.io

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: sudo systemctl enable --now docker

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo systemctl enable --now docker

Expected output: The service command completes with no error, and a later status check shows the new state.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: sudo usermod -aG docker $USER

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: sudo usermod -aG docker $USER

Expected output: Docker completes the command and prints the container or image result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Log out and back in.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Log out and back in.

Expected output: The login or logout completes and the expected page appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: docker run -d --name keycloak -p 8080:8080 -e KEYCLOAK_ADMIN=admin -e KEYCLOAK_ADMIN_PASSWORD=LabAdmin123! quay.io/keycloak/keycloak:24.0 start-dev

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker run -d --name keycloak -p 8080:8080 -e KEYCLOAK_ADMIN=admin -e KEYCLOAK_ADMIN_PASSWORD=LabAdmin123! quay.io/keycloak/keycloak:24.0 start-dev

Expected output: Docker completes the build or run and prints the container or image result.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: docker ps

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker ps

Expected output: docker ps lists the expected container.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Open http://localhost:8080 and sign in as admin.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open http://localhost:8080 and sign in as admin.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The keycloak container is running.
- The admin console loads.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: docker logs keycloak | tail
2. Confirm port 8080 is listening.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Port in use:** Stop the other service or map 8081:8080.
- **Permission denied:** Re-login after adding the docker group.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the container for Lab 2.
2. Do not expose Keycloak to the internet.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record who received which role and how you proved another user did not receive it.

## Deliberate fault
Assign the wrong role, observe the access review finding, then correct it.

## Portfolio deliverable
Access matrix, review note, and disabled unused account evidence.

## Interview questions from this lab
- What is the difference between authentication and authorisation?
- How do you handle a leaver account?
- Why is least privilege reviewed after a mover change?

## Practice resource
Use [Keycloak guides](https://www.keycloak.org/guides) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Keycloak is published on all interfaces. Bind it to localhost, prove the console still opens locally, and prove the container logs show a clean start.

Hint: Read `docker ps` port mapping. `0.0.0.0:8080` is the fault.

Verification check: The console opens on localhost, and the port is not published to the LAN.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `docker-ps.txt`
- `keycloak-login.png`
- `localhost-only.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
