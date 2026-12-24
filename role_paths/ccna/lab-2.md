# Lab 2 Beginner: VLANs and access ports

Level: Beginner
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create VLAN 10 and VLAN 20
- Assign access ports
- Prove same-VLAN ping works and cross-VLAN ping fails

## 2. Free tools and prerequisites
- Cisco Packet Tracer
- ccna-lab1 skills

## 3. Setup
1. Open Packet Tracer and create ccna-lab2.pkt.
2. Place one 2960 switch and four PCs.
3. Cable PC0 and PC1 to Fa0/1 and Fa0/2. Cable PC2 and PC3 to Fa0/3 and Fa0/4.

## 4. Scenario and architecture
VLAN 10 is STAFF: PC0 192.168.10.10 and PC1 192.168.10.11. VLAN 20 is GUEST: PC2 192.168.20.10 and PC3 192.168.20.11. No router is present, so VLANs must stay isolated.

## 5. Step-by-step procedure
1. Configure PC IPs as listed in the scenario.
2. On the switch run: enable
3. Run: configure terminal
4. Run: vlan 10
5. Run: name STAFF
6. Run: vlan 20
7. Run: name GUEST
8. Run: interface range fa0/1-2
9. Run: switchport mode access
10. Run: switchport access vlan 10
11. Run: interface range fa0/3-4
12. Run: switchport mode access
13. Run: switchport access vlan 20
14. Run: end
15. Run: show vlan brief
16. From PC0 ping 192.168.10.11. This should succeed.
17. From PC0 ping 192.168.20.10. This should fail.

## 6. Expected results
- show vlan brief lists Fa0/1 and Fa0/2 in VLAN 10 and Fa0/3 and Fa0/4 in VLAN 20.
- Same-VLAN ping succeeds. Cross-VLAN ping fails.

## 7. Verification
1. Run show vlan brief and screenshot the port assignments.
2. Record both ping results in the lab journal.

## 8. Troubleshooting
- **Cross-VLAN ping succeeds:** A port is still in VLAN 1 or a PC has the wrong IP.
- **Same-VLAN ping fails:** Check access VLAN, cable, and PC mask.

## 9. Cleanup
1. Save ccna-lab2.pkt.
2. No cloud cleanup is required.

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
