# Lab 3 Intermediate: Roles and least privilege

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Identity and Access Management

## Overview and why it matters
This lab is part of the Identity and Access Management path. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

Learning objectives:
- Create realm roles
- Assign different roles to users
- Document the access matrix

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Keycloak: Free identity server run as a container. Link: https://www.keycloak.org/downloads
- Keycloak realm adelaide-lab

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Ubuntu or enable WSL2.
2. Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io
3. Create a folder named iam-labs for notes and screenshots.
4. Keep Keycloak on localhost only.
5. Open adelaide-lab in the admin console.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create roles soc-analyst and helpdesk. Give pradip.analyst the analyst role and helpdesk.user the helpdesk role.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create realm role soc-analyst.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create realm role soc-analyst.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create realm role helpdesk.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create realm role helpdesk.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Assign soc-analyst to pradip.analyst.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Assign soc-analyst to pradip.analyst.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Assign helpdesk to helpdesk.user.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Assign helpdesk to helpdesk.user.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Open each user Role mapping tab and screenshot it.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Open each user Role mapping tab and screenshot it.

Expected output: The ping output shows replies and 0 percent packet loss, or a clear failure if the lab expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Write an access matrix: analyst can review alerts, helpdesk can open tickets only.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Write an access matrix: analyst can review alerts, helpdesk can open tickets only.

Expected output: The requested window, device, or page is visible on screen.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Each user has only the intended role.
- The access matrix is saved.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm helpdesk.user does not have soc-analyst.
2. Confirm pradip.analyst does not have extra admin roles.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Role missing:** Create the role in the same realm.
- **User has too much access:** Remove extra role mappings.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep roles for Lab 4.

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
