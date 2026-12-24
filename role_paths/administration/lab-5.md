# Lab 5 Advanced Capstone: Hardened departmental file server

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create department folders
- Apply group permissions
- Document backup and access

## 2. Free tools and prerequisites
- Ubuntu VM
- Samba or local share folder

## 3. Setup
1. Boot Ubuntu.
2. Reuse itops users from Lab 1.

## 4. Scenario and architecture
Build /srv/files with hr and it folders. HR files are not readable by helpdesk. IT files are writable by sysadmin.

## 5. Step-by-step procedure
1. Run: sudo apt install -y samba
2. Run: sudo mkdir -p /srv/files/hr /srv/files/it
3. Run: sudo groupadd hrteam || true
4. Run: sudo chown -R sysadmin:itops /srv/files/it
5. Run: sudo chmod 770 /srv/files/it
6. Run: sudo chown -R root:hrteam /srv/files/hr
7. Run: sudo chmod 770 /srv/files/hr
8. Create a Samba share definition for /srv/files/it in /etc/samba/smb.conf if you want SMB access.
9. Run: sudo testparm
10. Create a backup of /srv/files with tar.
11. Write an access matrix showing who can read each folder.

## 6. Expected results
- Folder permissions match the access matrix.
- Backup archive exists.
- testparm reports no fatal errors if Samba is used.

## 7. Verification
1. Run: ls -ld /srv/files/hr /srv/files/it
2. Attempt access as helpdesk and record the result.

## 8. Troubleshooting
- **Permission denied unexpectedly:** Check group membership with id.
- **Samba fails:** Run testparm and fix the share stanza.

## 9. Cleanup
1. Keep the access matrix and backup.
2. Do not expose Samba to the internet.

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
