# Lab 4 Intermediate: Terraform local Docker resources

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: DevOps

## Overview and why it matters
This lab is part of the DevOps path. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

Learning objectives:
- Install Terraform
- Write a Docker provider config
- Apply and destroy

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Git: Free version control. Link: https://git-scm.com/downloads
- GitHub: Free repository hosting and Actions. Link: https://github.com
- Docker: Free container engine. Link: https://docs.docker.com/get-docker/
- Terraform: Free infrastructure-as-code CLI. Link: https://developer.hashicorp.com/terraform/install
- Terraform CLI
- Docker

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Install Git from https://git-scm.com/downloads.
2. Install Docker from https://docs.docker.com/get-docker/.
3. Install Python 3 and run: python3 --version
4. Install Terraform from https://developer.hashicorp.com/terraform/install.
5. Create a folder named devops-labs for repositories and notes.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Use the free Terraform Docker provider to run an nginx container locally. No cloud account is required.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Create folder devops-lab4.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create folder devops-lab4.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create main.tf with terraform required_providers docker and a docker_container resource for nginx.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create main.tf with terraform required_providers docker and a docker_container resource for nginx.

Expected output: Terraform prints the init, plan, apply, or destroy result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: terraform init

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: terraform init

Expected output: Terraform prints the init, plan, apply, or destroy result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: terraform plan

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: terraform plan

Expected output: The plan lists the intended resource actions.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: terraform apply -auto-approve

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: terraform apply -auto-approve

Expected output: Apply completes and the resource exists.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: docker ps

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: docker ps

Expected output: docker ps lists the expected container.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Open http://localhost:8080 if you mapped that port.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Open http://localhost:8080 if you mapped that port.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: terraform destroy -auto-approve

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: terraform destroy -auto-approve

Expected output: Terraform prints the init, plan, apply, or destroy result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- terraform apply creates the container.
- terraform destroy removes it.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm docker ps no longer shows the lab container after destroy.
2. Repeat the main success test from the procedure and save the output.
3. Confirm every expected result in the previous section is true.
4. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Provider init fails:** Check internet access and the provider block.
- **Port in use:** Change the external port.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Confirm destroy completed.
2. Delete local terraform.tfstate only after destroy.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Record the pipeline stage that failed or passed and the log line that proves it.

## Deliberate fault
Break a test or Dockerfile path, read the Actions log, then restore the pipeline.

## Portfolio deliverable
Repository link, successful run note, and rollback step. No secrets in the workflow.

## Interview questions from this lab
- What does CI check on every push?
- How do you keep secrets out of Git?
- How would you roll back a bad change?

## Practice resource
Use [Killercoda](https://killercoda.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
`terraform apply` was run with no plan review, and the container name now clashes. Destroy the lab resource, run `plan`, then `apply`, and save both outputs.

Hint: Never apply a surprise plan. Read the plan for replace or destroy actions.

Verification check: `terraform plan` is clean after apply, and the container is running.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `terraform-plan.txt`
- `terraform-apply.txt`
- `docker-ps.txt`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
