# Lab 5 Advanced Capstone: Logged cloud workload and cleanup

Level: Advanced Capstone
Estimated time: 130 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Enable activity visibility
- Review VM and NSG configuration
- Delete the entire lab

## 2. Free tools and prerequisites
- Azure CLI
- Previous cloud labs

## 3. Setup
1. Have the Lab 3 VM available or recreate it.
2. Create a notes file named cloud-lab5.md

## 4. Scenario and architecture
Review the deployed VM, NSG, and activity log, write a short security note, then delete the resource group so no charges remain.

## 5. Step-by-step procedure
1. Run: az vm list --resource-group rg-cloud-lab1 --output table
2. Run: az network nsg rule list --resource-group rg-cloud-lab1 --nsg-name nsg-web --output table
3. Run: az monitor activity-log list --resource-group rg-cloud-lab1 --max-events 10 --output table
4. Write findings: public IP exposure, SSH source restriction, and unused resources.
5. Recommend one improvement such as removing the public IP and using Azure Bastion only if it stays in free/student limits, otherwise keep SSH restricted to one IP.
6. Run: az group delete --name rg-cloud-lab1 --yes
7. Run: az group exists --name rg-cloud-lab1
8. Confirm the command returns false.

## 6. Expected results
- Activity log events are visible.
- The security note is written.
- The resource group no longer exists.

## 7. Verification
1. Confirm az group exists returns false.
2. Check the portal for leftover public IPs or disks.

## 8. Troubleshooting
- **Delete is slow:** Wait and re-run az group exists.
- **Leftover disk:** Delete remaining resources in the portal.

## 9. Cleanup
1. Confirm billing alerts show no running lab resources.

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
