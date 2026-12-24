# Lab 3 Intermediate: Free-tier Linux VM and SSH

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a free-tier Ubuntu VM
- SSH to it
- Confirm the NSG works

## 2. Free tools and prerequisites
- Azure CLI
- Lab 2 network
- SSH client

## 3. Setup
1. Complete Lab 2.
2. Create an SSH key if needed: ssh-keygen -t ed25519

## 4. Scenario and architecture
Deploy Ubuntu VM vm-lab3 into snet-web with a public IP, then SSH using the key.

## 5. Step-by-step procedure
1. Run: az vm create --resource-group rg-cloud-lab1 --name vm-lab3 --image Ubuntu2204 --vnet-name vnet-lab2 --subnet snet-web --admin-username azureuser --generate-ssh-keys --public-ip-sku Standard --size Standard_B1s
2. Record the public IP from the command output.
3. Run: ssh azureuser@PUBLIC_IP
4. On the VM run: hostname && ip addr
5. Run: exit
6. If SSH times out, confirm the NSG source IP still matches your current public IP.

## 6. Expected results
- The VM is running.
- SSH login succeeds.
- hostname returns vm-lab3.

## 7. Verification
1. Run: az vm get-instance-view --resource-group rg-cloud-lab1 --name vm-lab3 --query instanceView.statuses

## 8. Troubleshooting
- **Size not available:** Use another free-tier eligible size in the same region.
- **SSH timeout:** Update the NSG source IP.

## 9. Cleanup
1. Deallocate the VM when not in use: az vm deallocate --resource-group rg-cloud-lab1 --name vm-lab3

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
