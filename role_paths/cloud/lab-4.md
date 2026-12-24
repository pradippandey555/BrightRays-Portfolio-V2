# Lab 4 Intermediate: Storage, RBAC, and least privilege

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a storage account
- Assign a reader role
- Prove least privilege

## 2. Free tools and prerequisites
- Azure CLI
- rg-cloud-lab1

## 3. Setup
1. Sign in with az login.
2. Have rg-cloud-lab1 available.

## 4. Scenario and architecture
Create a storage account and assign Storage Blob Data Reader to a test identity only if your subscription allows it. Otherwise document the exact role assignment commands and verify current role assignments.

## 5. Step-by-step procedure
1. Create a unique name: STG=stlab$RANDOM
2. Run: az storage account create --name UNIQUE_NAME --resource-group rg-cloud-lab1 --location australiaeast --sku Standard_LRS
3. Run: az storage account list --resource-group rg-cloud-lab1 --output table
4. Run: az role assignment list --resource-group rg-cloud-lab1 --output table
5. If you have a second user or service principal, assign Reader on the resource group and confirm they cannot create a VM.
6. Record the difference between Owner, Contributor, and Reader.

## 6. Expected results
- The storage account exists.
- Role assignments are listed.
- Least-privilege notes are written.

## 7. Verification
1. Confirm the storage account SKU is Standard_LRS.
2. Confirm no public blob access is required for this lab.

## 8. Troubleshooting
- **Storage name taken:** Choose another unique lowercase name.
- **Role assignment denied:** Use your student account Owner rights and document the command.

## 9. Cleanup
1. Delete the storage account if you will not continue today.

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
