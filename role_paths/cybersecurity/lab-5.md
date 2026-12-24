# Lab 5 Advanced Capstone: Mini incident response case

Level: Advanced Capstone
Estimated time: 140 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Detect suspicious activity
- Collect evidence
- Write an incident report

## 2. Free tools and prerequisites
- Lab VMs
- Nmap
- Wireshark
- Wazuh or auth logs

## 3. Setup
1. Start from clean snapshots.
2. Create a timeline document.

## 4. Scenario and architecture
A lab user reports unexpected SSH failures. You will collect scan data, packet evidence, and authentication logs, then write a one-page incident report.

## 5. Step-by-step procedure
1. Record the current time as detection time.
2. From Kali, generate five failed SSH attempts against Ubuntu.
3. On Ubuntu collect: sudo journalctl -u ssh -n 50 --no-pager
4. Capture the traffic in Wireshark during the failed logins.
5. Run a local Nmap scan of the Ubuntu host and save the output.
6. Identify source IP, target account, and timestamps.
7. Write containment: disable the targeted account or block the source on the lab firewall.
8. Write eradication and recovery notes.
9. Write lessons learned and one detection improvement.
10. Save the report as cyber-lab5-incident.md

## 6. Expected results
- Timeline includes detection, evidence, and containment.
- Logs and packets support the findings.
- The report is saved.

## 7. Verification
1. Check the report has evidence references.
2. Confirm containment command output is captured.

## 8. Troubleshooting
- **Missing logs:** Reproduce the failed logins and collect journalctl again.
- **Report too vague:** Add timestamps and command output.

## 9. Cleanup
1. Restore clean snapshots after evidence is saved.
2. Keep the report, not the noisy VM state.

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
