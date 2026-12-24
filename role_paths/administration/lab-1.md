# Lab 1 Beginner: Local users, groups, and admin checklist

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create users and groups
- Apply sudo carefully
- Write an admin checklist

## 2. Free tools and prerequisites
- Ubuntu VM

## 3. Setup
1. Install VirtualBox from https://www.virtualbox.org or enable WSL2 on Windows.
2. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user named student.
5. Open a terminal and run: sudo apt update && sudo apt upgrade -y
6. Confirm the shell with: whoami && lsb_release -a

## 4. Scenario and architecture
Create helpdesk and sysadmin users for a fictional Adelaide office lab.

## 5. Step-by-step procedure
1. Run: sudo adduser helpdesk
2. Run: sudo adduser sysadmin
3. Run: sudo groupadd itops
4. Run: sudo usermod -aG itops helpdesk sysadmin
5. Run: sudo usermod -aG sudo sysadmin
6. Run: id helpdesk && id sysadmin
7. Create checklist.txt with daily checks: disk, users, updates, backups.

## 6. Expected results
- Both users exist.
- sysadmin can use sudo.
- The checklist file exists.

## 7. Verification
1. Run: getent passwd helpdesk sysadmin
2. Run: getent group itops

## 8. Troubleshooting
- **User exists already:** Use a new username.
- **sudo denied:** Add the user to the sudo group.

## 9. Cleanup
1. Keep the users for later labs.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install VirtualBox or enable WSL2.
2. Install Ubuntu 22.04 and create a local admin user.
3. Run: sudo apt update && sudo apt upgrade -y
4. Confirm systemd with: systemctl --version
5. Optional: download a Windows evaluation ISO only if you want to repeat the same checks in a Windows VM.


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
