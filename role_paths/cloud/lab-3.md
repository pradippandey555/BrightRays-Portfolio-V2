# Lab 3 Intermediate: Free-tier Linux VM and SSH

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cloud

## Overview and why it matters
This lab is part of the Cloud path. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

Learning objectives:
- Create a free-tier Ubuntu VM
- SSH to it
- Confirm the NSG works

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Azure free account: Free or student Azure subscription. Link: https://azure.microsoft.com/free
- Azure CLI: Command-line tool for Azure. Link: https://learn.microsoft.com/cli/azure/install-azure-cli
- AWS Free Tier: Optional alternative cloud account. Link: https://aws.amazon.com/free
- Azure CLI
- Lab 2 network
- SSH client

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open https://azure.microsoft.com/free and create a free or student account.
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from https://learn.microsoft.com/cli/azure/install-azure-cli.
4. Open a terminal and run: az version
5. Run: az login and complete the browser sign-in.
6. Run: az account show and confirm the subscription name.
7. Create a budget alert in the portal before deploying any resource.
8. Complete Lab 2.
9. Create an SSH key if needed: ssh-keygen -t ed25519

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Deploy Ubuntu VM vm-lab3 into snet-web with a public IP, then SSH using the key.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Run: az vm create --resource-group rg-cloud-lab1 --name vm-lab3 --image Ubuntu2204 --vnet-name vnet-lab2 --subnet snet-web --admin-username azureuser --generate-ssh-keys --public-ip-sku Standard --size Standard_B1s

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az vm create --resource-group rg-cloud-lab1 --name vm-lab3 --image Ubuntu2204 --vnet-name vnet-lab2 --subnet snet-web --admin-username azureuser --generate-ssh-keys --public-ip-sku Standard --size Standard_B1s

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Record the public IP from the command output.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Record the public IP from the command output.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: ssh azureuser@PUBLIC_IP

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ssh azureuser@PUBLIC_IP

Expected output: The SSH client connects, or the lab records the exact error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: On the VM run: hostname && ip addr

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On the VM run: hostname && ip addr

Expected output: The VM hostname and IP addresses print.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: exit

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: exit

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: If SSH times out, confirm the NSG source IP still matches your current public IP.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: If SSH times out, confirm the NSG source IP still matches your current public IP.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The VM is running.
- SSH login succeeds.
- hostname returns vm-lab3.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run: az vm get-instance-view --resource-group rg-cloud-lab1 --name vm-lab3 --query instanceView.statuses
2. Repeat the main success test from the procedure and save the output.
3. Confirm every expected result in the previous section is true.
4. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Size not available:** Use another free-tier eligible size in the same region.
- **SSH timeout:** Update the NSG source IP.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Deallocate the VM when not in use: az vm deallocate --resource-group rg-cloud-lab1 --name vm-lab3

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
Use [AWS Skill Builder](https://skillbuilder.aws/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The VM is running but SSH times out. The NSG or public IP association is wrong. Diagnose with Azure CLI or portal, fix one setting, and stop the VM after the test.

Hint: Check public IP, NSG, and `az vm get-instance-view` before rebuilding the VM.

Verification check: SSH works, then the VM is stopped or deleted.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `vm-diagnose.txt`
- `ssh-session.png`
- `cleanup.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
