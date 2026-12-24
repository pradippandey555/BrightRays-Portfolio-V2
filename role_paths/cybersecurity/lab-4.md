# Lab 4 Advanced: Wazuh detection on Ubuntu

Level: Advanced
Estimated time: 130 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Install Wazuh
- Generate authentication events
- Find the events in the dashboard

## 2. Free tools and prerequisites
- Ubuntu VM with 4 GB RAM minimum
- Wazuh all-in-one installer

## 3. Setup
1. Use a dedicated Ubuntu VM with at least 4 GB RAM.
2. Confirm internet access for package download.

## 4. Scenario and architecture
Install the free Wazuh all-in-one stack, create failed SSH logins, and locate the alerts.

## 5. Step-by-step procedure
1. Download the installer: curl -sO https://packages.wazuh.com/4.7/wazuh-install.sh
2. Run: sudo bash wazuh-install.sh -a
3. Record the admin password printed at the end.
4. Open https://localhost or the VM IP in a browser and accept the local certificate warning.
5. Log in with the printed admin credentials.
6. Generate failed logins: ssh baduser@127.0.0.1 and enter a wrong password three times.
7. In Wazuh, open Security events or Threat hunting.
8. Search for ssh or authentication failed.
9. Open one alert and record rule id, timestamp, and username.
10. Export or screenshot the alert.

## 6. Expected results
- Wazuh dashboard loads.
- Failed SSH events appear.
- Alert details include time and user.

## 7. Verification
1. Confirm the Wazuh manager service is active.
2. Confirm the failed username appears in the alert.

## 8. Troubleshooting
- **Installer fails:** Use a clean Ubuntu VM with enough RAM and disk.
- **No alerts:** Generate more failed logins and wait one minute.

## 9. Cleanup
1. Stop the VM when finished.
2. Do not expose the Wazuh dashboard to the internet.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Download VirtualBox from https://www.virtualbox.org and install it.
2. Download Ubuntu 22.04 and Kali Linux ISO files from the official sites.
3. In VirtualBox, create Host-only network LabNet.
4. Create one VM for Ubuntu and one for Kali, each with 2 CPU and 2-4 GB RAM.
5. Attach both VMs to LabNet only.
6. Install Nmap on Kali with: sudo apt update && sudo apt install -y nmap
7. Install Wireshark with: sudo apt install -y wireshark
8. Confirm both VMs boot to a login prompt before starting the lab steps.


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
