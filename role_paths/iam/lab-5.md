# Lab 5 Advanced Capstone: Access review and break-glass account

Level: Advanced Capstone
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Review all users and roles
- Create a sealed break-glass admin
- Write an IAM review report

## 2. Free tools and prerequisites
- Keycloak adelaide-lab

## 3. Setup
1. Export or screenshot current users, groups, and roles.

## 4. Scenario and architecture
Perform a quarterly-style access review. Disable unused access, document a break-glass admin stored offline, and recommend MFA for admins.

## 5. Step-by-step procedure
1. List every user in adelaide-lab.
2. List every role mapping.
3. Disable a test unused user if one exists, or create temp.user and then disable it.
4. Create user breakglass.admin with a long password stored only in your offline notes.
5. Confirm day-to-day admin work still uses the named admin account.
6. Write findings: who has access, what changed, and residual risk.
7. Recommend MFA for admin accounts as a next control.
8. Save iam-lab5-review.md

## 6. Expected results
- Unused access is disabled.
- Break-glass account exists and is documented.
- The review report is complete.

## 7. Verification
1. Confirm temp or unused user cannot log in.
2. Confirm the report includes before/after access.

## 8. Troubleshooting
- **Cannot disable user:** Use the user Enabled toggle.
- **Lost admin access:** Use the original KEYCLOAK_ADMIN account from Lab 1.

## 9. Cleanup
1. Stop the container with docker stop keycloak when the path is finished.
2. Do not publish admin passwords.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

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
