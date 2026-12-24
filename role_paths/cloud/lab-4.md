# Lab 4 Intermediate: Storage, RBAC, and least privilege

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cloud

## Overview and why it matters
This lab is part of the Cloud path. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

Learning objectives:
- Create a storage account
- Assign a reader role
- Prove least privilege

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Azure free account: Free or student Azure subscription. Link: https://azure.microsoft.com/free
- Azure CLI: Command-line tool for Azure. Link: https://learn.microsoft.com/cli/azure/install-azure-cli
- AWS Free Tier: Optional alternative cloud account. Link: https://aws.amazon.com/free
- Azure CLI
- rg-cloud-lab1

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open https://azure.microsoft.com/free and create a free or student account.
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from https://learn.microsoft.com/cli/azure/install-azure-cli.
4. Open a terminal and run: az version
5. Run: az login and complete the browser sign-in.
6. Run: az account show and confirm the subscription name.
7. Create a budget alert in the portal before deploying any resource.
8. Have rg-cloud-lab1 available.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create a storage account and assign Storage Blob Data Reader to a test identity only if your subscription allows it. Otherwise document the exact role assignment commands and verify current role assignments.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create a unique name: STG=stlab$RANDOM

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create a unique name: STG=stlab$RANDOM

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: az storage account create --name UNIQUE_NAME --resource-group rg-cloud-lab1 --location australiaeast --sku Standard_LRS

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az storage account create --name UNIQUE_NAME --resource-group rg-cloud-lab1 --location australiaeast --sku Standard_LRS

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: az storage account list --resource-group rg-cloud-lab1 --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az storage account list --resource-group rg-cloud-lab1 --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: az role assignment list --resource-group rg-cloud-lab1 --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az role assignment list --resource-group rg-cloud-lab1 --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: If you have a second user or service principal, assign Reader on the resource group and confirm they cannot create a VM.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: If you have a second user or service principal, assign Reader on the resource group and confirm they cannot create a VM.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Record the difference between Owner, Contributor, and Reader.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record the difference between Owner, Contributor, and Reader.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The storage account exists.
- Role assignments are listed.
- Least-privilege notes are written.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the storage account SKU is Standard_LRS.
2. Confirm no public blob access is required for this lab.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Storage name taken:** Choose another unique lowercase name.
- **Role assignment denied:** Use your student account Owner rights and document the command.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Delete the storage account if you will not continue today.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record which identity performed the change and where the Activity Log, CloudTrail, or NSG evidence lives.

## Deliberate fault
Remove one required rule or role, observe the failure, then restore least privilege and retest.

## Portfolio deliverable
Before-and-after access, allowed test, denied test, and cleanup confirmation.

## Interview questions from this lab
- What is the shared responsibility in this lab?
- How did you prove least privilege?
- How did you avoid leftover billable resources?

## Practice resource
Use [Microsoft Learn](https://learn.microsoft.com/en-us/training/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
A lab user has Contributor on the subscription. Reduce the assignment to the smallest scope that still allows the required storage read, then prove a denied write.

Hint: List role assignments first. Scope is as important as the role name.

Verification check: The allowed read works, the write fails, and the assignment is not subscription-wide Contributor.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `role-assignment.txt`
- `denied-write.png`
- `least-privilege.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
