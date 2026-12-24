# Cloud: Learning by Doing

Role path: Cloud
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A junior cloud engineer creates the smallest resource, proves access, reads the log, then deletes the resource. Every lab ends with a cleanup check so the bill stays at zero. Study alignment often listed in ads is AZ-900, AZ-104, AZ-500, or SC-200. This path does not claim those certifications.

## Setup before Tier 1
1. Create an Azure free or student account, or an AWS Free Tier account.
2. Install Azure CLI and run `az login` then `az account show`.
3. Optional AWS CLI: `aws sts get-caller-identity`.
Expected output: the account or subscription ID appears. No secret is pasted into notes.

## Tier 1: Beginner (Do It First)

### Exercise 1: Create a resource group
Why it matters: every Azure lab needs a boundary you can delete.
Do this: `az group create --name rg-practice --location australiaeast`
Expected output: `az group exists --name rg-practice` returns `true`.

### Exercise 2: List and tag
Why it matters: untagged lab resources become mystery spend.
Do this: `az group list --output table` and add tag `owner=lab`.
Expected output: `rg-practice` appears with the tag.

### Exercise 3: Delete the group
Why it matters: cleanup is part of the job.
Do this: `az group delete --name rg-practice --yes`
Expected output: `az group exists --name rg-practice` returns `false`.

### Exercise 4: Shared responsibility note
Why it matters: the provider secures the cloud. You secure identities, data, and config.
Do this: write three rows for IaaS, PaaS, and SaaS naming what you still own.
Expected output: identity and data appear on every row.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Restrict SSH
Why it matters: `0.0.0.0/0` on port 22 is a finding, not a lab shortcut.
Do this: create an NSG rule that allows TCP 22 only from your public IP.
Expected output: the rule source is your IP, not `0.0.0.0/0`.

### Exercise 2: Read the activity log
Why it matters: cloud tickets start with who changed what.
Do this: `az monitor activity-log list --max-events 5 --output table`
Expected output: recent operations are listed.

### Exercise 3: Least privilege check
Why it matters: Reader cannot change resources. Contributor can.
Do this: list role assignments with `az role assignment list --output table`. Write what Reader cannot do.
Expected output: the note states the denied action.

### Exercise 4: Storage public access
Why it matters: public blobs are a common cloud finding.
Do this: create a storage account with public access disabled, then confirm the setting.
Expected output: public access is disabled. Delete the account after the screenshot.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Break and fix SSH
Why it matters: NSG mistakes look like "the VM is down".
Do this: change the NSG source to a wrong IP, observe the timeout, restore the correct IP.
Expected output: SSH fails, then succeeds.

### Exercise 2: Rebuild from CLI notes
Why it matters: if another person cannot rebuild it, the change is not documented.
Do this: write the CLI commands that recreate the VNet, subnet, and NSG.
Expected output: another person can rebuild the lab from the note.

### Exercise 3: AWS equivalent pass
Why it matters: many ads list both Azure and AWS names.
Do this: map VNet to VPC, NSG to security group, Activity Log to CloudTrail, Defender to GuardDuty, and storage public access to S3 Block Public Access.
Expected output: the mapping table is complete.

### Exercise 4: Posture check
Why it matters: Prowler and similar tools produce findings you must triage, not paste blindly.
Do this: read https://docs.prowler.com/ and, if you can run it safely in your own account, execute one check. Otherwise write the command you would run and the finding fields you would record.
Expected output: a finding note has ID, resource, severity, and owner. Clean up any lab resources.

### Exercise 5: Cost and leftover check
Why it matters: leftover public IPs and disks create spend and exposure.
Do this: list resource groups and confirm no lab group remains.
Expected output: the subscription has no leftover lab group.

## Job tables you use while doing the work
| Azure | AWS equivalent | Check |
|---|---|---|
| Entra ID / RBAC | IAM | Who can change the resource |
| VNet / subnet / NSG | VPC / subnet / security group | Source is not the whole internet |
| Activity Log | CloudTrail | The change is attributable |
| Key Vault | KMS / Secrets Manager | Secrets are not in code |
| Storage public access off | S3 Block Public Access | Anonymous read fails |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [Microsoft Learn Azure sandboxes](https://learn.microsoft.com/en-us/training/azure/): free Azure modules and sandboxes where offered.
- [AWS Skill Builder Free Tier](https://skillbuilder.aws/): free AWS training tier.
- [freeCodeCamp cloud](https://www.freecodecamp.org/news/tag/cloud-computing/): free cloud lessons.
- [HashiCorp Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials): free IaC tutorials.
- [Prowler docs](https://docs.prowler.com/): open-source cloud security checks.
- [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat): intentionally vulnerable AWS labs for your own account only.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish the CLI output, the allowed and denied test, and the cleanup proof. Delete lab resources. Do not publish subscription secrets or real keys.
