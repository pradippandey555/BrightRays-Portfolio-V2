# Lab 3 Intermediate: Local DNS and hosts-file resolution

Level: Intermediate
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Resolve names locally
- Install dnsmasq for a lab zone
- Verify lookups

## 2. Free tools and prerequisites
- Ubuntu VM

## 3. Setup
1. Boot Ubuntu.
2. Have nginx from Lab 2 or install it again.

## 4. Scenario and architecture
Create lab.local records so intranet.lab.local resolves to the local web server.

## 5. Step-by-step procedure
1. Edit hosts: sudo nano /etc/hosts
2. Add: 127.0.0.1 intranet.lab.local
3. Run: getent hosts intranet.lab.local
4. Run: curl -I http://intranet.lab.local
5. Optional: sudo apt install -y dnsmasq
6. If using dnsmasq, add address=/intranet.lab.local/127.0.0.1 to a config snippet and restart dnsmasq.
7. Run: dig intranet.lab.local or getent hosts intranet.lab.local

## 6. Expected results
- The lab name resolves to 127.0.0.1.
- HTTP works by name.

## 7. Verification
1. Run: getent hosts intranet.lab.local
2. Confirm curl by name succeeds.

## 8. Troubleshooting
- **Name does not resolve:** Check /etc/hosts spelling.
- **dnsmasq fails:** Port 53 may already be in use; keep the hosts-file method.

## 9. Cleanup
1. Remove the lab hosts entry if you no longer need it.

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
