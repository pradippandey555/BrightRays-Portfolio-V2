# Lab 2 Beginner: VNet, subnet, and NSG

Level: Beginner
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cloud

## Overview and why it matters
This lab is part of the Cloud path. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

Learning objectives:
- Create a VNet and subnet
- Create an NSG
- Associate the NSG to the subnet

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
8. Confirm rg-cloud-lab1 exists.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
VNet vnet-lab2 uses 10.10.0.0/16. Subnet snet-web uses 10.10.1.0/24. NSG nsg-web allows SSH only from your current public IP.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Find your public IP: curl -4 ifconfig.me

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Find your public IP: curl -4 ifconfig.me

Expected output: The HTTP response headers or body for this step appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Run: az network vnet create --resource-group rg-cloud-lab1 --name vnet-lab2 --address-prefix 10.10.0.0/16 --subnet-name snet-web --subnet-prefix 10.10.1.0/24

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network vnet create --resource-group rg-cloud-lab1 --name vnet-lab2 --address-prefix 10.10.0.0/16 --subnet-name snet-web --subnet-prefix 10.10.1.0/24

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: az network nsg create --resource-group rg-cloud-lab1 --name nsg-web

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network nsg create --resource-group rg-cloud-lab1 --name nsg-web

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: az network nsg rule create --resource-group rg-cloud-lab1 --nsg-name nsg-web --name allow-ssh --priority 100 --source-address-prefixes YOUR_IP/32 --destination-port-ranges 22 --access Allow --protocol Tcp

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network nsg rule create --resource-group rg-cloud-lab1 --nsg-name nsg-web --name allow-ssh --priority 100 --source-address-prefixes YOUR_IP/32 --destination-port-ranges 22 --access Allow --protocol Tcp

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: az network vnet subnet update --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --network-security-group nsg-web

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network vnet subnet update --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --network-security-group nsg-web

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: az network vnet subnet show --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --query networkSecurityGroup.id

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: az network vnet subnet show --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --query networkSecurityGroup.id

Expected output: Azure CLI prints the requested resource details or a success message.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- The VNet and subnet exist.
- The NSG is associated to snet-web.
- SSH is limited to your IP.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. List NSG rules: az network nsg rule list --resource-group rg-cloud-lab1 --nsg-name nsg-web --output table
2. Repeat the main success test from the procedure and save the output.
3. Confirm every expected result in the previous section is true.
4. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Rule create fails:** Replace YOUR_IP with the address from ifconfig.me.
- **Association missing:** Re-run the subnet update command.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Keep resources for Lab 3 or delete the resource group.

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
SSH is allowed from `0.0.0.0/0`. Restrict the NSG to your public IP, prove SSH from your IP, and prove a wrong source would be denied.

Hint: Read the NSG rule source before you test SSH.

Verification check: The rule source is your IP, and the open-to-world rule is gone.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `nsg-rule.png`
- `ssh-success.png`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
