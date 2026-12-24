# Lab 4 Intermediate: systemd, logs, and cron

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Inspect a service
- Read logs
- Create a cron job

## 2. Free tools and prerequisites
- Ubuntu VM

## 3. Setup
1. Boot Ubuntu.
2. Confirm Lab 3 SSH is installed.

## 4. Scenario and architecture
You will inspect ssh.service, read journal logs, and schedule a log snapshot.

## 5. Step-by-step procedure
1. Run: systemctl status ssh --no-pager
2. Run: journalctl -u ssh -n 20 --no-pager
3. Run: sudo mkdir -p /var/log/lab-snapshots
4. Run: crontab -e and choose nano if asked.
5. Add: */15 * * * * journalctl -u ssh -n 5 --no-pager > /tmp/ssh-snapshot.txt
6. Save and exit.
7. Run: crontab -l
8. Run: sudo journalctl -n 10 --no-pager
9. Create a manual snapshot: journalctl -u ssh -n 5 --no-pager > ~/labs/ssh-snapshot.txt

## 6. Expected results
- crontab -l shows the new job.
- ssh journal entries are visible.
- The snapshot file exists.

## 7. Verification
1. Run: ls -l ~/labs/ssh-snapshot.txt
2. Run: systemctl is-enabled ssh

## 8. Troubleshooting
- **crontab empty:** Re-run crontab -e and save.
- **No ssh logs:** Generate a local SSH login first.

## 9. Cleanup
1. Keep the cron job or remove it with crontab -e after screenshots.
2. Keep the VM.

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
