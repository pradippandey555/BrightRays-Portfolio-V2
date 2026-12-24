# Lab 4 Intermediate: Terraform local Docker resources

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Install Terraform
- Write a Docker provider config
- Apply and destroy

## 2. Free tools and prerequisites
- Terraform CLI
- Docker

## 3. Setup
1. Install Terraform from HashiCorp releases.
2. Confirm docker works.

## 4. Scenario and architecture
Use the free Terraform Docker provider to run an nginx container locally. No cloud account is required.

## 5. Step-by-step procedure
1. Create folder devops-lab4.
2. Create main.tf with terraform required_providers docker and a docker_container resource for nginx.
3. Run: terraform init
4. Run: terraform plan
5. Run: terraform apply -auto-approve
6. Run: docker ps
7. Open http://localhost:8080 if you mapped that port.
8. Run: terraform destroy -auto-approve

## 6. Expected results
- terraform apply creates the container.
- terraform destroy removes it.

## 7. Verification
1. Confirm docker ps no longer shows the lab container after destroy.

## 8. Troubleshooting
- **Provider init fails:** Check internet access and the provider block.
- **Port in use:** Change the external port.

## 9. Cleanup
1. Confirm destroy completed.
2. Delete local terraform.tfstate only after destroy.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install Git from https://git-scm.com
2. Create a free GitHub account.
3. Install Docker and confirm with: docker run --rm hello-world
4. Install Python 3 and confirm with: python3 --version
5. Download the free Terraform CLI from HashiCorp and confirm with: terraform version
6. Create a GitHub personal access token or SSH key for pushes.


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
