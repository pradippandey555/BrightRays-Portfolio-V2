# Lab 1 Beginner: Free-tier account, CLI, and resource group

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Sign in
- Install Azure CLI
- Create and list a resource group

## 2. Free tools and prerequisites
- Azure free or student account
- Azure CLI

## 3. Setup
1. Create an Azure free or student account at https://azure.microsoft.com/free
2. Install Azure CLI from Microsoft docs for your OS.
3. Run: az login
4. Complete the browser sign-in.

## 4. Scenario and architecture
Create resource group rg-cloud-lab1 in australiaeast or the nearest free-tier region.

## 5. Step-by-step procedure
1. Run: az account show
2. Run: az group create --name rg-cloud-lab1 --location australiaeast
3. Run: az group list --output table
4. Run: az group show --name rg-cloud-lab1
5. Optional AWS path: aws configure, then aws sts get-caller-identity

## 6. Expected results
- az account show returns your subscription.
- rg-cloud-lab1 appears in the group list.

## 7. Verification
1. Confirm the resource group location.
2. Screenshot az group list.

## 8. Troubleshooting
- **az login fails:** Use the same account that owns the free subscription.
- **Location denied:** Choose another region allowed by the free offer.

## 9. Cleanup
1. Keep the resource group for Lab 2 or delete it with: az group delete --name rg-cloud-lab1 --yes

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Create an Azure free or Azure for Students account at https://azure.microsoft.com/free
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from the Microsoft documentation for your operating system.
4. Run: az version
5. Run: az login
6. Optional AWS path: create an AWS Free Tier account and install AWS CLI v2.
7. Create a budget alert in the cloud portal before deploying any resource.


## Appendix B. Expected output checkpoints
1. After tool installation, the required program launches or the version command prints a version string.
2. After addressing or account setup, the verification command returns the planned names, IPs, users, or resources.
3. After the main configuration, the success test in the Verification section passes.
4. After a deliberate negative test, the blocked action fails in the way the lab describes.
5. After cleanup, leftover lab resources, containers, or temporary accounts are removed or clearly documented.

Sample journal format:
- Command or click:
- Expected result:
- Actual result:
- Pass or fail:
- Screenshot filename:


## Appendix C. Extra troubleshooting
- If a command is not found, install the missing free package and reopen the terminal.
- If a permission error appears, confirm you are using the lab admin account and sudo where the step requires it.
- If a web console does not load, confirm the service is running and the URL uses the correct localhost port.
- If a cloud command fails, run the matching login command again and confirm the free subscription is selected.
- If a verification step fails, do not continue to the next lab. Recheck the previous milestone first.
- If you are unsure whether a resource is billable, delete the lab resource group, container, or VM and recreate it later.
