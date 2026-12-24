# Lab 1 Beginner: Docker install and Keycloak first start

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Install Docker
- Run Keycloak
- Open the admin console

## 2. Free tools and prerequisites
- Docker
- Ubuntu or WSL2

## 3. Setup
1. Install VirtualBox from https://www.virtualbox.org or enable WSL2 on Windows.
2. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user named student.
5. Open a terminal and run: sudo apt update && sudo apt upgrade -y
6. Confirm the shell with: whoami && lsb_release -a
7. Install Docker using the official Docker convenience instructions for Ubuntu.

## 4. Scenario and architecture
Run Keycloak in development mode on localhost for lab use only.

## 5. Step-by-step procedure
1. Run: sudo apt install -y docker.io
2. Run: sudo systemctl enable --now docker
3. Run: sudo usermod -aG docker $USER
4. Log out and back in.
5. Run: docker run -d --name keycloak -p 8080:8080 -e KEYCLOAK_ADMIN=admin -e KEYCLOAK_ADMIN_PASSWORD=LabAdmin123! quay.io/keycloak/keycloak:24.0 start-dev
6. Run: docker ps
7. Open http://localhost:8080 and sign in as admin.

## 6. Expected results
- The keycloak container is running.
- The admin console loads.

## 7. Verification
1. Run: docker logs keycloak | tail
2. Confirm port 8080 is listening.

## 8. Troubleshooting
- **Port in use:** Stop the other service or map 8081:8080.
- **Permission denied:** Re-login after adding the docker group.

## 9. Cleanup
1. Keep the container for Lab 2.
2. Do not expose Keycloak to the internet.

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
