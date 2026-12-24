# Lab 2 Beginner: Realm, users, and groups

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a realm
- Create users and a group
- Test a user login

## 2. Free tools and prerequisites
- Keycloak from Lab 1

## 3. Setup
1. Start the keycloak container.
2. Open the admin console.

## 4. Scenario and architecture
Create realm adelaide-lab with users pradip.analyst and helpdesk.user in group soc-team.

## 5. Step-by-step procedure
1. Create realm adelaide-lab.
2. Create group soc-team.
3. Create user pradip.analyst with a temporary password and turn off the temporary flag after first login if desired.
4. Create user helpdesk.user.
5. Add both users to soc-team.
6. Open the account console or a private browser window and log in as pradip.analyst.

## 6. Expected results
- Realm adelaide-lab exists.
- Both users are in soc-team.
- User login works.

## 7. Verification
1. Screenshot the group membership.
2. Confirm admin and user logins are separate.

## 8. Troubleshooting
- **User cannot log in:** Reset the password and disable required actions if they block login.
- **Wrong realm:** Select adelaide-lab before creating users.

## 9. Cleanup
1. Keep the realm for later labs.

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
