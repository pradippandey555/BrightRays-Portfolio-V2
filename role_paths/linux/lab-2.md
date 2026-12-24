# Lab 2 Beginner: Users, groups, sudo, and permissions

Level: Beginner
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a second user
- Use sudo
- Set file permissions

## 2. Free tools and prerequisites
- Ubuntu VM from Lab 1

## 3. Setup
1. Boot the Ubuntu VM.
2. Log in as student.
3. Open a terminal.

## 4. Scenario and architecture
Create user analyst, add it to a group, and lock down a reports directory.

## 5. Step-by-step procedure
1. Run: sudo adduser analyst
2. Set a local lab password when prompted.
3. Run: sudo groupadd soclab
4. Run: sudo usermod -aG soclab analyst
5. Run: id analyst
6. Run: sudo mkdir -p /srv/soclab/reports
7. Run: sudo chown -R analyst:soclab /srv/soclab
8. Run: sudo chmod 750 /srv/soclab/reports
9. Run: ls -ld /srv/soclab/reports
10. Switch user: su - analyst
11. Run: echo finding > /srv/soclab/reports/lab2.txt
12. Run: cat /srv/soclab/reports/lab2.txt

## 6. Expected results
- id analyst shows group soclab.
- Permissions on reports are drwxr-x---.
- analyst can write the report file.

## 7. Verification
1. Run: getent group soclab
2. Confirm student cannot write the reports directory without sudo.

## 8. Troubleshooting
- **adduser fails:** Use sudo.
- **analyst cannot write:** Check owner and group with ls -ld.

## 9. Cleanup
1. Keep the users for later labs.
2. Do not delete the VM.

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
