# Lab 5 Advanced Capstone: Access review and break-glass account

Level: Advanced Capstone
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Identity and Access Management

## Overview and why it matters
This lab is part of the Identity and Access Management path. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

Learning objectives:
- Review all users and roles
- Create a sealed break-glass admin
- Write an IAM review report

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Keycloak: Free identity server run as a container. Link: https://www.keycloak.org/downloads
- Keycloak adelaide-lab

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Ubuntu or enable WSL2.
2. Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io
3. Create a folder named iam-labs for notes and screenshots.
4. Keep Keycloak on localhost only.
5. Export or screenshot current users, groups, and roles.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Perform a quarterly-style access review. Disable unused access, document a break-glass admin stored offline, and recommend MFA for admins.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: List every user in adelaide-lab.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: List every user in adelaide-lab.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: List every role mapping.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: List every role mapping.

Expected output: The ping output shows replies and 0 percent packet loss, or a clear failure if the lab expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Disable a test unused user if one exists, or create temp.user and then disable it.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Disable a test unused user if one exists, or create temp.user and then disable it.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Create user breakglass.admin with a long password stored only in your offline notes.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create user breakglass.admin with a long password stored only in your offline notes.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Confirm day-to-day admin work still uses the named admin account.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Confirm day-to-day admin work still uses the named admin account.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Write findings: who has access, what changed, and residual risk.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Write findings: who has access, what changed, and residual risk.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Recommend MFA for admin accounts as a next control.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Recommend MFA for admin accounts as a next control.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Save iam-lab5-review.md

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Save iam-lab5-review.md

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Unused access is disabled.
- Break-glass account exists and is documented.
- The review report is complete.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm temp or unused user cannot log in.
2. Confirm the report includes before/after access.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Cannot disable user:** Use the user Enabled toggle.
- **Lost admin access:** Use the original KEYCLOAK_ADMIN account from Lab 1.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Stop the container with docker stop keycloak when the path is finished.
2. Do not publish admin passwords.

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
