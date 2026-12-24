# Identity and Access Management: Learning Fundamentals for Beginners

Role path: IAM
Audience: beginners and career switchers
Cost: free tools only
Author: Pradip Pandey

## 1. Why this path matters
This guide is the starting document for the IAM path. Read it before Lab 1. Every later lab assumes you can install the free tools listed here, keep notes, and verify your own work.

## 2. Learning outcomes
After this guide you should be able to:
- Explain authentication versus authorisation.
- Install Keycloak with Docker.
- Create users, groups, and roles.
- Describe least privilege and access reviews.

## 3. Core concepts
- **Identity:** A unique person or workload that can authenticate.
- **Authentication:** Proof of identity, such as a password or MFA.
- **Authorisation:** What the identity is allowed to do.
- **RBAC:** Roles group permissions so access is easier to review.
- **Zero Trust:** Verify explicitly and grant the minimum access required.

## 4. Free tools you will use
- Docker
- Keycloak container image
- A browser
- Optional FreeIPA on a VM

## 5. Safe lab rules
- Practise only on systems you own or on isolated virtual networks.
- Never scan, exploit, or log in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 6. Beginner study plan
1. Install Docker and start Keycloak.
2. Create a realm, users, and roles.
3. Protect a sample app with login.
4. Finish with an access review capstone.

## 7. How to use the labs
1. Open Lab 1 and complete every numbered step.
2. Copy expected outputs into a lab journal.
3. If a verification command fails, use the troubleshooting section before moving on.
4. Finish Lab 5 only after Labs 1-4 verify cleanly.

## 8. First action
Start Lab 1: Docker install and Keycloak first start after you install the tools in section 4.

## 9. Evidence to keep
- Screenshots of successful verification commands
- A one-page summary of what you built
- Cleanup confirmation so no paid cloud resources remain

## Appendix A. Free tool installation
1. Install Ubuntu or use WSL2.
2. Install Docker: sudo apt update && sudo apt install -y docker.io
3. Start Docker: sudo systemctl enable --now docker
4. Add your user to the docker group and sign out and back in.
5. Confirm Docker with: docker run --rm hello-world
6. Pull Keycloak only when Lab 1 asks for it. No paid identity tenant is required.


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
