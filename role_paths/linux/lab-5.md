# Lab 5 Advanced Capstone: Ubuntu hardening baseline

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Apply a baseline hardening checklist
- Disable password SSH if keys work
- Verify listening services

## 2. Free tools and prerequisites
- Ubuntu VM
- UFW
- OpenSSH

## 3. Setup
1. Boot Ubuntu.
2. Create an SSH key with: ssh-keygen -t ed25519
3. Copy it with: ssh-copy-id student@127.0.0.1

## 4. Scenario and architecture
Harden the lab VM: updates, unattended upgrades, UFW default deny, SSH key login, and a listening-service review.

## 5. Step-by-step procedure
1. Run: sudo apt update && sudo apt upgrade -y
2. Run: sudo apt install -y unattended-upgrades ufw
3. Confirm key login works: ssh -o PasswordAuthentication=no student@127.0.0.1
4. Edit SSH config: sudo nano /etc/ssh/sshd_config
5. Set: PasswordAuthentication no
6. Set: PermitRootLogin no
7. Run: sudo sshd -t
8. Run: sudo systemctl reload ssh
9. Run: sudo ufw default deny incoming
10. Run: sudo ufw default allow outgoing
11. Run: sudo ufw allow OpenSSH
12. Run: sudo ufw enable
13. Run: sudo ss -tulpn
14. Write a one-page hardening note listing each control and the verification command.

## 6. Expected results
- SSH key login works.
- Password SSH is disabled.
- UFW is active.
- Only expected ports are listening.

## 7. Verification
1. Run: sudo ufw status verbose
2. Run: sudo sshd -T | grep -E 'passwordauthentication|permitrootlogin'

## 8. Troubleshooting
- **Locked out of SSH:** Use the VM console and restore PasswordAuthentication yes until keys work.
- **sshd -t fails:** Fix the config syntax before reload.

## 9. Cleanup
1. Keep the VM snapshot named linux-lab5-hardened.
2. Do not publish the VM to the internet.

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
