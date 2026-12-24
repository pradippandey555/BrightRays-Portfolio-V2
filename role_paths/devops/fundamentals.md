# DevOps: Learning Fundamentals for Beginners

Role path: DevOps
Audience: beginners and career switchers
Cost: free tools only
Author: Pradip Pandey

## 1. Why this path matters
This guide is the starting document for the DevOps path. Read it before Lab 1. Every later lab assumes you can install the free tools listed here, keep notes, and verify your own work.

## 2. Learning outcomes
After this guide you should be able to:
- Use Git for version control.
- Build a Docker image.
- Run a GitHub Actions workflow.
- Describe infrastructure as code.

## 3. Core concepts
- **Version control:** Git records every change and supports review.
- **CI:** Automated tests run when code is pushed.
- **Containers:** Docker packages an app with its runtime.
- **IaC:** Terraform or similar tools declare infrastructure in files.
- **DevSecOps:** Security checks belong in the same pipeline as tests.

## 4. Free tools you will use
- Git
- GitHub free account
- Docker
- Python 3
- Terraform CLI

## 5. Safe lab rules
- Practise only on systems you own or on isolated virtual networks.
- Never scan, exploit, or log in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 6. Beginner study plan
1. Create a GitHub repository.
2. Containerise a tiny app.
3. Add a GitHub Actions workflow.
4. Finish with a pipeline and cleanup capstone.

## 7. How to use the labs
1. Open Lab 1 and complete every numbered step.
2. Copy expected outputs into a lab journal.
3. If a verification command fails, use the troubleshooting section before moving on.
4. Finish Lab 5 only after Labs 1-4 verify cleanly.

## 8. First action
Start Lab 1: Git and GitHub repository basics after you install the tools in section 4.

## 9. Evidence to keep
- Screenshots of successful verification commands
- A one-page summary of what you built
- Cleanup confirmation so no paid cloud resources remain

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
