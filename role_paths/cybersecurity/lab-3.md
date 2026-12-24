# Lab 3 Intermediate: Wireshark traffic analysis

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Capture ICMP and HTTP on LabNet
- Filter packets
- Export a short analysis

## 2. Free tools and prerequisites
- Wireshark
- Lab VMs

## 3. Setup
1. Install Wireshark on the host or Kali: sudo apt install -y wireshark
2. Allow non-root capture if prompted.

## 4. Scenario and architecture
Generate ping and a simple HTTP request between Kali and Ubuntu, then analyse the capture.

## 5. Step-by-step procedure
1. On Ubuntu run: sudo apt install -y python3
2. On Ubuntu run: python3 -m http.server 8080
3. Start Wireshark and capture on the LabNet interface.
4. From Kali run: ping -c 4 192.168.56.20
5. From Kali run: curl http://192.168.56.20:8080
6. Stop the capture.
7. Apply filter: icmp
8. Apply filter: http
9. Apply filter: ip.addr == 192.168.56.20
10. Export the capture as cyber-lab3.pcapng
11. Write the source, destination, and protocol for three packets.

## 6. Expected results
- ICMP echo request and reply are visible.
- HTTP GET to port 8080 is visible.
- The pcap file is saved.

## 7. Verification
1. Confirm filters change the packet list.
2. Confirm no capture was taken on a public interface.

## 8. Troubleshooting
- **No packets:** Capture on the LabNet adapter.
- **HTTP missing:** Confirm the Python server is still running.

## 9. Cleanup
1. Stop the Python HTTP server with Ctrl+C.
2. Keep the pcap for the journal.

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
