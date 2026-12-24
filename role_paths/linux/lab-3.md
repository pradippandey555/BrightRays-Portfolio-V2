# Lab 3 Intermediate: Networking tools and SSH

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Inspect addressing
- Install SSH
- Connect locally
- Capture a simple listening port

## 2. Free tools and prerequisites
- Ubuntu VM
- OpenSSH server package

## 3. Setup
1. Boot Ubuntu.
2. Confirm internet access with: ping -c 2 1.1.1.1

## 4. Scenario and architecture
You will inspect IP settings, install OpenSSH, and confirm port 22 is listening on the lab VM only.

## 5. Step-by-step procedure
1. Run: ip addr
2. Run: ip route
3. Run: sudo apt install -y openssh-server
4. Run: sudo systemctl enable --now ssh
5. Run: sudo systemctl status ssh --no-pager
6. Run: ss -tlnp | grep 22
7. Run: ssh student@127.0.0.1
8. Accept the host key, log in, then run: exit
9. Run: sudo ufw allow OpenSSH
10. Run: sudo ufw enable
11. Run: sudo ufw status

## 6. Expected results
- ssh service is active.
- Port 22 is listening.
- Local SSH login succeeds.
- UFW shows OpenSSH allowed.

## 7. Verification
1. Run: systemctl is-active ssh
2. Run: ss -tln | grep ':22'

## 8. Troubleshooting
- **ssh connection refused:** Install and start openssh-server.
- **UFW blocks you later:** Allow OpenSSH before enabling UFW.

## 9. Cleanup
1. Leave SSH running for later labs.
2. Do not expose the VM to the public internet.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install VirtualBox from https://www.virtualbox.org or run wsl --install -d Ubuntu on Windows.
2. Download Ubuntu 22.04 LTS from https://ubuntu.com/download
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user.
5. Run: sudo apt update && sudo apt upgrade -y
6. Confirm the release with: lsb_release -a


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
