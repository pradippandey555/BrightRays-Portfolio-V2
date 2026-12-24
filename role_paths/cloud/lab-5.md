# Lab 5 Advanced Capstone: Logged cloud workload and cleanup

Level: Advanced Capstone
Estimated time: 130 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cloud

## Overview and why it matters
This lab is part of the Cloud path. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

Learning objectives:
- Enable activity visibility
- Review VM and NSG configuration
- Delete the entire lab

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Azure free account: Free or student Azure subscription. Link: https://azure.microsoft.com/free
- Azure CLI: Command-line tool for Azure. Link: https://learn.microsoft.com/cli/azure/install-azure-cli
- AWS Free Tier: Optional alternative cloud account. Link: https://aws.amazon.com/free
- Azure CLI
- Previous cloud labs

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open https://azure.microsoft.com/free and create a free or student account.
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from https://learn.microsoft.com/cli/azure/install-azure-cli.
4. Open a terminal and run: az version
5. Run: az login and complete the browser sign-in.
6. Run: az account show and confirm the subscription name.
7. Create a budget alert in the portal before deploying any resource.
8. Have the Lab 3 VM available or recreate it.
9. Create a notes file named cloud-lab5.md

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Review the deployed VM, NSG, and activity log, write a short security note, then delete the resource group so no charges remain.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: az vm list --resource-group rg-cloud-lab1 --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az vm list --resource-group rg-cloud-lab1 --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: az network nsg rule list --resource-group rg-cloud-lab1 --nsg-name nsg-web --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network nsg rule list --resource-group rg-cloud-lab1 --nsg-name nsg-web --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: az monitor activity-log list --resource-group rg-cloud-lab1 --max-events 10 --output table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az monitor activity-log list --resource-group rg-cloud-lab1 --max-events 10 --output table

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Write findings: public IP exposure, SSH source restriction, and unused resources.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write findings: public IP exposure, SSH source restriction, and unused resources.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Recommend one improvement such as removing the public IP and using Azure Bastion only if it stays in free/student limits, otherwise keep SSH restricted to one IP.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Recommend one improvement such as removing the public IP and using Azure Bastion only if it stays in free/student limits, otherwise keep SSH restricted to one IP.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: az group delete --name rg-cloud-lab1 --yes

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az group delete --name rg-cloud-lab1 --yes

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: az group exists --name rg-cloud-lab1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az group exists --name rg-cloud-lab1

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Confirm the command returns false.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Confirm the command returns false.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Activity log events are visible.
- The security note is written.
- The resource group no longer exists.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm az group exists returns false.
2. Check the portal for leftover public IPs or disks.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Delete is slow:** Wait and re-run az group exists.
- **Leftover disk:** Delete remaining resources in the portal.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Confirm billing alerts show no running lab resources.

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
Use [Prowler docs](https://docs.prowler.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Activity Log shows a public storage change, and a leftover disk still exists after the VM delete. Close the finding, delete leftovers, and write the cost and exposure note.

Hint: List disks, public IPs, and storage accounts after the VM is gone.

Verification check: No lab resource remains, and the note cites the Activity Log entry.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `activity-log.txt`
- `leftover-check.txt`
- `cleanup-proof.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
