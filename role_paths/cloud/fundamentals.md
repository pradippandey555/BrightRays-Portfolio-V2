# Cloud: Learning Fundamentals for Beginners

Role path: Cloud
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
Cloud work is practical. A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
A cloud account is a rented workshop. You can build quickly, but every machine you leave running can create cost or exposure.

Read this guide once before Lab 1. Then keep it open while you work. If a lab step uses a word you do not know, come back to the glossary.

## 3. Learning outcomes
After this guide you should be able to:
- Explain the role in two or three plain sentences.
- Install or open the free tools listed below.
- Use the starter commands or clicks without guessing.
- Avoid the common beginner mistakes.
- Answer the entry-level interview questions.
- Follow the six-week roadmap and tick the readiness checklist.

## 4. Core concepts from scratch
A cloud account is a rented workshop. You can build quickly, but every machine you leave running can create cost or exposure.

Work through these ideas slowly:
- Subscription: The billing and access boundary for Azure resources.
- Resource group: A folder that holds related Azure resources.
- Region: The Azure location where a resource is created.
- VNet: An Azure virtual network.
- Subnet: A smaller address range inside a VNet.
- NSG: A network security group that filters traffic.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **Subscription:** The billing and access boundary for Azure resources.
- **Resource group:** A folder that holds related Azure resources.
- **Region:** The Azure location where a resource is created.
- **VNet:** An Azure virtual network.
- **Subnet:** A smaller address range inside a VNet.
- **NSG:** A network security group that filters traffic.
- **RBAC:** Role-based access control.
- **Least privilege:** The smallest set of permissions needed.
- **Public IP:** An address reachable from the internet.
- **Activity log:** A record of Azure control-plane actions.
- **Free tier:** A limited set of services that can be used at no cost if cleaned up.
- **CLI:** A command-line interface.

## 6. Essential tools and free download links
- **Azure free account:** Free or student Azure subscription. Download or sign up at https://azure.microsoft.com/free
- **Azure CLI:** Command-line tool for Azure. Download or sign up at https://learn.microsoft.com/cli/azure/install-azure-cli
- **AWS Free Tier:** Optional alternative cloud account. Download or sign up at https://aws.amazon.com/free

Create one notes folder before Lab 1. Save screenshots with names such as `cloud-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `az login` — Sign in to Azure from the terminal.
- `az account show` — Show the active subscription.
- `az group list --output table` — List resource groups.
- `az group delete --name rg-cloud-lab1 --yes` — Delete a lab resource group.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Creating resources and forgetting to delete the resource group.
- Opening SSH to 0.0.0.0/0 instead of one public IP.
- Using a paid VM size when a free-tier size is required.
- Storing keys or passwords in a public GitHub repo.
- Assuming a free account can never create charges.

## 9. Entry-level interview questions and model answers
**Q: What is a resource group?**

A: A container for related Azure resources that can be managed or deleted together.

**Q: What does an NSG do?**

A: It allows or denies inbound and outbound traffic using rules.

**Q: Why restrict SSH to one IP?**

A: It reduces who can even attempt to log in to the VM.

**Q: What is least privilege?**

A: Give a user or service only the permissions required.

**Q: How do you avoid surprise charges?**

A: Use free-tier sizes, set a budget alert, and delete the resource group after the lab.

**Q: What is the shared responsibility model?**

A: The provider secures the cloud platform. You secure identities, data, and configuration.

## 10. Six-week free-resource study roadmap
1. Week 1: Create the free account, install Azure CLI, and finish Lab 1.
2. Week 2: Build the VNet, subnet, and NSG in Lab 2.
3. Week 3: Deploy a free-tier VM and SSH to it in Lab 3.
4. Week 4: Practise storage and role review in Lab 4.
5. Week 5: Review logs and delete the lab in Lab 5.
6. Week 6: Repeat the full path and write a cleanup checklist.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can sign in with Azure CLI.
- I can create and delete a resource group.
- I can explain VNet, subnet, and NSG.
- I can restrict SSH to my current IP.
- I can prove the lab resources are gone.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
## Employer knowledge: cloud and cloud security
Know the shared responsibility model, IaaS/PaaS/SaaS, and Zero Trust: verify explicitly, least privilege, assume breach.

### Azure focus
- Entra ID users, groups, roles
- RBAC roles and scopes
- VNets, subnets, NSGs, route tables
- Azure Monitor, Activity Log, Log Analytics
- Microsoft Sentinel and Defender for Cloud
- Key Vault and managed identities
- Storage public access disabled

### AWS equivalents
IAM, VPC, security groups, CloudTrail, GuardDuty, Security Hub, AWS Config, KMS, S3 Block Public Access.

### Certification alignment
Study path often listed in ads: AZ-900, then AZ-104, then AZ-500 or SC-200. This path does not claim those certifications.

### Portfolio evidence
Least-privilege assessment: excessive policy, restricted policy, allowed test, denied test, audit log.
