# Lab 1 Beginner: Packet Tracer topology and IP connectivity

Level: Beginner
Estimated time: 60 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Install Packet Tracer
- Place two PCs and one switch
- Assign IPs
- Prove connectivity

## 2. Free tools and prerequisites
- Cisco Packet Tracer
- Windows, macOS, or Linux host

## 3. Setup
1. Go to https://www.netacad.com and create a free Networking Academy account.
2. Download Packet Tracer for your operating system and install it with default options.
3. Launch Packet Tracer and sign in with the NetAcad account.
4. Create a new file named ccna-lab1.pkt.

## 4. Scenario and architecture
Two PCs connect to one 2960 switch. Both PCs sit in 192.168.10.0/24. PC0 is 192.168.10.10 and PC1 is 192.168.10.11. The switch needs no IP for this Layer 2 lab.

## 5. Step-by-step procedure
1. From the device panel, drag two PCs and one 2960 switch onto the workspace.
2. Choose Connections, then Copper Straight-Through. Connect PC0 FastEthernet0 to Switch FastEthernet0/1.
3. Connect PC1 FastEthernet0 to Switch FastEthernet0/2.
4. Click PC0, open Desktop, then IP Configuration. Set IP 192.168.10.10 and mask 255.255.255.0.
5. Click PC1 and set IP 192.168.10.11 and mask 255.255.255.0.
6. On PC0 Desktop, open Command Prompt and run: ping 192.168.10.11
7. On the switch CLI run: enable
8. Then run: show mac address-table
9. Then run: show interfaces status
10. Save the file.

## 6. Expected results
- Ping from PC0 to PC1 shows replies with 0 percent loss.
- show interfaces status shows Fa0/1 and Fa0/2 connected.
- The MAC table lists both PC MAC addresses.

## 7. Verification
1. Confirm both PCs use mask 255.255.255.0.
2. Confirm ping succeeds in both directions.
3. Confirm the .pkt file is saved.

## 8. Troubleshooting
- **Ping fails:** Check cable type, interface lights, and that both PCs share the same subnet.
- **Ports show down:** Use a copper straight-through cable and wait for STP to move the port to forwarding.

## 9. Cleanup
1. Save the topology.
2. Close Packet Tracer. No cloud resources are used.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Open https://www.netacad.com and create a free Networking Academy account.
2. Confirm the account email.
3. Open Resources, then Download Packet Tracer.
4. Install Packet Tracer with the default options for Windows, macOS, or Linux.
5. Launch Packet Tracer and sign in.
6. Create a practice file and confirm you can drag a PC and a 2960 switch onto the workspace.
7. If the installer is blocked, use the NetAcad web download page again and allow the installer through the OS security prompt.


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
