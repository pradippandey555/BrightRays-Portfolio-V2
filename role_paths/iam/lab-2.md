# Lab 2 Beginner: Realm, users, and groups

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Identity and Access Management

## Overview and why it matters
This lab is part of the Identity and Access Management path. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

Learning objectives:
- Create a realm
- Create users and a group
- Test a user login

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Keycloak: Free identity server run as a container. Link: https://www.keycloak.org/downloads
- Keycloak from Lab 1

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Ubuntu or enable WSL2.
2. Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io
3. Create a folder named iam-labs for notes and screenshots.
4. Keep Keycloak on localhost only.
5. Open the admin console.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create realm adelaide-lab with users pradip.analyst and helpdesk.user in group soc-team.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create realm adelaide-lab.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create realm adelaide-lab.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create group soc-team.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create group soc-team.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Create user pradip.analyst with a temporary password and turn off the temporary flag after first login if desired.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create user pradip.analyst with a temporary password and turn off the temporary flag after first login if desired.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Create user helpdesk.user.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Create user helpdesk.user.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Add both users to soc-team.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Add both users to soc-team.

Expected output: The screen or command output matches this step, and no error message appears.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Open the account console or a private browser window and log in as pradip.analyst.

Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.

Do this now: Open the account console or a private browser window and log in as pradip.analyst.

Expected output: The requested window, device, or page is visible on screen.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Realm adelaide-lab exists.
- Both users are in soc-team.
- User login works.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Screenshot the group membership.
2. Confirm admin and user logins are separate.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **User cannot log in:** Reset the password and disable required actions if they block login.
- **Wrong realm:** Select adelaide-lab before creating users.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the realm for later labs.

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
