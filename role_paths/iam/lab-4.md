# Lab 4 Intermediate: OIDC client and login flow

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Identity and Access Management

## Overview and why it matters
This lab is part of the Identity and Access Management path. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

Learning objectives:
- Create an OIDC client
- Start a tiny local app
- Observe the login redirect

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Keycloak: Free identity server run as a container. Link: https://www.keycloak.org/downloads
- Keycloak
- Python 3

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Ubuntu or enable WSL2.
2. Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io
3. Create a folder named iam-labs for notes and screenshots.
4. Keep Keycloak on localhost only.
5. Install Python 3.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create client soc-portal and use a local redirect URI to understand the login flow. A full app is optional; the required outcome is a working client configuration and a documented authorization request.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create client soc-portal with OpenID Connect.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create client soc-portal with OpenID Connect.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Set valid redirect URI to http://localhost:8000/*

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set valid redirect URI to http://localhost:8000/*

Expected output: The client shows the exact redirect URI from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Save the client.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save the client.

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Copy the realm issuer URL: http://localhost:8080/realms/adelaide-lab

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Copy the realm issuer URL: http://localhost:8080/realms/adelaide-lab

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Open the OpenID configuration: http://localhost:8080/realms/adelaide-lab/.well-known/openid-configuration

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open the OpenID configuration: http://localhost:8080/realms/adelaide-lab/.well-known/openid-configuration

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Record authorization_endpoint and token_endpoint.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record authorization_endpoint and token_endpoint.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Build the authorization URL with client_id=soc-portal and redirect_uri=http://localhost:8000/callback

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Build the authorization URL with client_id=soc-portal and redirect_uri=http://localhost:8000/callback

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Open the URL, log in as pradip.analyst, and observe the redirect.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open the URL, log in as pradip.analyst, and observe the redirect.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- OIDC discovery document loads.
- Login redirects back to the local callback URI.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the client is confidential or public as documented.
2. Save the discovery JSON screenshot.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Invalid redirect:** Match the redirect URI exactly.
- **Discovery 404:** Check the realm name.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the client for the capstone.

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
Use [OAuth 2.0](https://oauth.net/2/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
OIDC login fails because the redirect URI does not match exactly. Fix the client redirect URI, complete one login, and save the discovery document fields.

Hint: Compare the app redirect URI with the client setting character by character.

Verification check: Login succeeds, and the discovery document lists authorization and token endpoints.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `oidc-discovery.json`
- `login-success.png`
- `redirect-uri.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
