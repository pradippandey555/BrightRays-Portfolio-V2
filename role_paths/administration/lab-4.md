# Lab 4 Intermediate: Patching and file backups

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Apply updates
- Create a backup archive
- Restore a test file

## 2. Free tools and prerequisites
- Ubuntu VM
- tar

## 3. Setup
1. Boot Ubuntu.
2. Create ~/ops-data with two text files.

## 4. Scenario and architecture
Patch the VM, back up ~/ops-data, delete a file, and restore it.

## 5. Step-by-step procedure
1. Run: mkdir -p ~/ops-data && echo alpha > ~/ops-data/a.txt && echo beta > ~/ops-data/b.txt
2. Run: sudo apt update && sudo apt upgrade -y
3. Run: tar -czvf ~/ops-data-backup.tgz -C ~ ops-data
4. Run: rm ~/ops-data/a.txt
5. Run: tar -xzvf ~/ops-data-backup.tgz -C ~
6. Run: cat ~/ops-data/a.txt
7. Record the backup filename and restore result.

## 6. Expected results
- Updates complete.
- The archive exists.
- a.txt is restored with alpha.

## 7. Verification
1. Run: tar -tzvf ~/ops-data-backup.tgz
2. Confirm a.txt exists after restore.

## 8. Troubleshooting
- **tar fails:** Check the source path.
- **Restore missing file:** Extract to the correct parent directory.

## 9. Cleanup
1. Keep one backup archive in the journal folder.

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
