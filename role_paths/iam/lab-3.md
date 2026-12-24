# Lab 3 Intermediate: Roles and least privilege

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create realm roles
- Assign different roles to users
- Document the access matrix

## 2. Free tools and prerequisites
- Keycloak realm adelaide-lab

## 3. Setup
1. Open adelaide-lab in the admin console.

## 4. Scenario and architecture
Create roles soc-analyst and helpdesk. Give pradip.analyst the analyst role and helpdesk.user the helpdesk role.

## 5. Step-by-step procedure
1. Create realm role soc-analyst.
2. Create realm role helpdesk.
3. Assign soc-analyst to pradip.analyst.
4. Assign helpdesk to helpdesk.user.
5. Open each user Role mapping tab and screenshot it.
6. Write an access matrix: analyst can review alerts, helpdesk can open tickets only.

## 6. Expected results
- Each user has only the intended role.
- The access matrix is saved.

## 7. Verification
1. Confirm helpdesk.user does not have soc-analyst.
2. Confirm pradip.analyst does not have extra admin roles.

## 8. Troubleshooting
- **Role missing:** Create the role in the same realm.
- **User has too much access:** Remove extra role mappings.

## 9. Cleanup
1. Keep roles for Lab 4.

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
