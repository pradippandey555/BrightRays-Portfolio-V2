# Lab 1 Beginner: Free-tier account, CLI, and resource group

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cloud

## Overview and why it matters
This lab is part of the Cloud path. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

Learning objectives:
- Sign in
- Install Azure CLI
- Create and list a resource group

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Azure free account: Free or student Azure subscription. Link: https://azure.microsoft.com/free
- Azure CLI: Command-line tool for Azure. Link: https://learn.microsoft.com/cli/azure/install-azure-cli
- AWS Free Tier: Optional alternative cloud account. Link: https://aws.amazon.com/free
- Azure free or student account
- Azure CLI

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open https://azure.microsoft.com/free and create a free or student account.
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from https://learn.microsoft.com/cli/azure/install-azure-cli.
4. Open a terminal and run: az version
5. Run: az login and complete the browser sign-in.
6. Run: az account show and confirm the subscription name.
7. Create a budget alert in the portal before deploying any resource.
8. Create an Azure free or student account at https://azure.microsoft.com/free
9. Complete the browser sign-in.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Create resource group rg-cloud-lab1 in australiaeast or the nearest free-tier region.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: az account show

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az account show

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: az group create --name rg-cloud-lab1 --location australiaeast

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az group create --name rg-cloud-lab1 --location australiaeast

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: az group list --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az group list --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: az group show --name rg-cloud-lab1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az group show --name rg-cloud-lab1

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Optional AWS path: aws configure, then aws sts get-caller-identity

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Optional AWS path: aws configure, then aws sts get-caller-identity

Expected output: The AWS account and caller identity print, with no secret shown.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- az account show returns your subscription.
- rg-cloud-lab1 appears in the group list.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm the resource group location.
2. Screenshot az group list.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **az login fails:** Use the same account that owns the free subscription.
- **Location denied:** Choose another region allowed by the free offer.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep the resource group for Lab 2 or delete it with: az group delete --name rg-cloud-lab1 --yes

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
Use [Microsoft Learn Azure](https://learn.microsoft.com/en-us/training/azure/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The resource group was created in the wrong region and has no owner tag. Move or recreate it in `australiaeast`, add the tag, then delete it and prove cleanup.

Hint: Azure resource groups cannot change region in place. Recreate, then delete.

Verification check: `az group exists` is false after cleanup, and the screenshot shows the tag before delete.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `az-group-create.txt`
- `cleanup-proof.txt`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
