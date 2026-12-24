# Lab 2 Beginner: Authorised Nmap reconnaissance

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Discover the Ubuntu host
- Scan TCP ports
- Record services

## 2. Free tools and prerequisites
- Lab 1 VMs
- Nmap on Kali

## 3. Setup
1. Restore lab1-clean snapshots.
2. Boot both VMs on LabNet.
3. On Kali run: sudo apt update && sudo apt install -y nmap

## 4. Scenario and architecture
Scan only 192.168.56.20, the Ubuntu lab host you own.

## 5. Step-by-step procedure
1. On Kali run: nmap -sn 192.168.56.0/24
2. Confirm 192.168.56.20 is up.
3. Run: nmap -sV -p- 192.168.56.20
4. Save output: nmap -sV -p- 192.168.56.20 -oN ~/ubuntu-scan.txt
5. On Ubuntu run: sudo ss -tulpn
6. Compare open ports from ss with the Nmap result.
7. Write three sentences describing the exposed services.

## 6. Expected results
- Nmap finds the Ubuntu host.
- Service versions are listed for open ports.
- The notes file exists.

## 7. Verification
1. Open ~/ubuntu-scan.txt
2. Confirm no scan was run against any public IP.

## 8. Troubleshooting
- **Host down:** Ping first and check LabNet.
- **Scan is slow:** Wait for -p- to finish or scan common ports with -F for a first pass.

## 9. Cleanup
1. Keep the scan file in the lab journal.
2. Power off or snapshot the VMs.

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
