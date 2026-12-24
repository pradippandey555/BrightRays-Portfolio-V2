# Lab 1 Beginner: Isolated cybersecurity lab build

Level: Beginner
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create an isolated host-only network
- Install Ubuntu and Kali
- Prove the VMs can ping each other

## 2. Free tools and prerequisites
- VirtualBox
- Ubuntu ISO
- Kali ISO

## 3. Setup
1. Install VirtualBox.
2. Open File > Tools > Network Manager and create a Host-only network named LabNet.
3. Create Ubuntu VM with adapter 1 attached to LabNet.
4. Create Kali VM with adapter 1 attached to LabNet.
5. Install both operating systems.

## 4. Scenario and architecture
Kali is the analyst/attacker workstation. Ubuntu is the defender host. Both stay on LabNet with no bridged internet during scanning labs.

## 5. Step-by-step procedure
1. On Ubuntu run: ip addr
2. On Kali run: ip addr
3. Set Ubuntu to 192.168.56.20/24 if DHCP is unavailable.
4. Set Kali to 192.168.56.10/24 if needed.
5. From Kali ping -c 3 192.168.56.20
6. From Ubuntu ping -c 3 192.168.56.10
7. Take snapshots named lab1-clean on both VMs.

## 6. Expected results
- Both VMs have LabNet addresses.
- Ping succeeds in both directions.
- Snapshots exist.

## 7. Verification
1. Confirm adapters are Host-only, not Bridged.
2. Record both IP addresses.

## 8. Troubleshooting
- **No ping:** Check both adapters use LabNet and firewalls allow ICMP.
- **No IP:** Enable DHCP on LabNet or set static IPs.

## 9. Cleanup
1. Keep the VMs.
2. Do not bridge them to a public network.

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
