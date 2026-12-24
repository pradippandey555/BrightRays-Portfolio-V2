# Lab 3 Intermediate: Router-on-a-stick inter-VLAN routing

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Add a router
- Create 802.1Q subinterfaces
- Enable inter-VLAN routing

## 2. Free tools and prerequisites
- Cisco Packet Tracer
- Lab 2 VLAN skills

## 3. Setup
1. Create ccna-lab3.pkt with one 2911 router, one 2960 switch, and two PCs.
2. Connect switch Fa0/24 to router G0/0 with a copper straight-through cable.
3. Connect PC0 to Fa0/1 and PC1 to Fa0/2.

## 4. Scenario and architecture
PC0 is STAFF 192.168.10.10/24 with gateway 192.168.10.1. PC1 is GUEST 192.168.20.10/24 with gateway 192.168.20.1. The router uses subinterfaces on G0/0.

## 5. Step-by-step procedure
1. Configure switch VLAN 10 and VLAN 20 as in Lab 2.
2. Set Fa0/1 to access VLAN 10 and Fa0/2 to access VLAN 20.
3. Run: interface fa0/24
4. Run: switchport mode trunk
5. On the router run: enable
6. Run: configure terminal
7. Run: interface g0/0.10
8. Run: encapsulation dot1Q 10
9. Run: ip address 192.168.10.1 255.255.255.0
10. Run: interface g0/0.20
11. Run: encapsulation dot1Q 20
12. Run: ip address 192.168.20.1 255.255.255.0
13. Run: interface g0/0
14. Run: no shutdown
15. Configure PC0 gateway 192.168.10.1 and PC1 gateway 192.168.20.1.
16. From PC0 ping 192.168.20.10.
17. On the router run: show ip interface brief

## 6. Expected results
- G0/0.10 and G0/0.20 show up/up.
- PC0 can ping PC1 across VLANs.

## 7. Verification
1. Verify both gateways reply to ping.
2. Verify show ip route includes 192.168.10.0 and 192.168.20.0 as connected.

## 8. Troubleshooting
- **Inter-VLAN ping fails:** Confirm trunk mode, matching VLAN IDs, and PC default gateways.
- **Subinterface down:** Bring up the physical G0/0 interface with no shutdown.

## 9. Cleanup
1. Save the topology.
2. No cloud resources to delete.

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
