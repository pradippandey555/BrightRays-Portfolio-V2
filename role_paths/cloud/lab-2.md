# Lab 2 Beginner: VNet, subnet, and NSG

Level: Beginner
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a VNet and subnet
- Create an NSG
- Associate the NSG to the subnet

## 2. Free tools and prerequisites
- Azure CLI
- rg-cloud-lab1

## 3. Setup
1. Sign in with az login.
2. Confirm rg-cloud-lab1 exists.

## 4. Scenario and architecture
VNet vnet-lab2 uses 10.10.0.0/16. Subnet snet-web uses 10.10.1.0/24. NSG nsg-web allows SSH only from your current public IP.

## 5. Step-by-step procedure
1. Find your public IP: curl -4 ifconfig.me
2. Run: az network vnet create --resource-group rg-cloud-lab1 --name vnet-lab2 --address-prefix 10.10.0.0/16 --subnet-name snet-web --subnet-prefix 10.10.1.0/24
3. Run: az network nsg create --resource-group rg-cloud-lab1 --name nsg-web
4. Run: az network nsg rule create --resource-group rg-cloud-lab1 --nsg-name nsg-web --name allow-ssh --priority 100 --source-address-prefixes YOUR_IP/32 --destination-port-ranges 22 --access Allow --protocol Tcp
5. Run: az network vnet subnet update --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --network-security-group nsg-web
6. Run: az network vnet subnet show --resource-group rg-cloud-lab1 --vnet-name vnet-lab2 --name snet-web --query networkSecurityGroup.id

## 6. Expected results
- The VNet and subnet exist.
- The NSG is associated to snet-web.
- SSH is limited to your IP.

## 7. Verification
1. List NSG rules: az network nsg rule list --resource-group rg-cloud-lab1 --nsg-name nsg-web --output table

## 8. Troubleshooting
- **Rule create fails:** Replace YOUR_IP with the address from ifconfig.me.
- **Association missing:** Re-run the subnet update command.

## 9. Cleanup
1. Keep resources for Lab 3 or delete the resource group.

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
