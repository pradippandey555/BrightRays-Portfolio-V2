# Lab 4 Advanced: Single-area OSPF and extended ACLs

Level: Advanced
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Connect two routers with OSPF
- Advertise LAN networks
- Block guest HTTP to a staff server

## 2. Free tools and prerequisites
- Cisco Packet Tracer

## 3. Setup
1. Create ccna-lab4.pkt with two 2911 routers, two 2960 switches, two PCs, and one server.
2. Cable R1 G0/0 to R2 G0/0 using a crossover cable or the automatic Packet Tracer serial/copper option that comes up.
3. Place STAFF PC and Server on R1 LAN 192.168.10.0/24. Place GUEST PC on R2 LAN 192.168.20.0/24.

## 4. Scenario and architecture
R1-R2 link is 10.0.0.0/30. OSPF process 1 area 0 advertises all connected networks. An extended ACL on R2 blocks guest TCP/80 to the staff server while still allowing ping for testing.

## 5. Step-by-step procedure
1. Address R1 G0/0 as 10.0.0.1/30 and R2 G0/0 as 10.0.0.2/30. Bring both interfaces up.
2. Address R1 LAN gateway 192.168.10.1 and R2 LAN gateway 192.168.20.1.
3. On R1 run: router ospf 1
4. Run: network 10.0.0.0 0.0.0.3 area 0
5. Run: network 192.168.10.0 0.0.0.255 area 0
6. On R2 run: router ospf 1
7. Run: network 10.0.0.0 0.0.0.3 area 0
8. Run: network 192.168.20.0 0.0.0.255 area 0
9. Verify with: show ip ospf neighbor
10. Configure the staff server as 192.168.10.20 with HTTP enabled.
11. On R2 create ACL: ip access-list extended GUEST-FILTER
12. Run: deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.20 eq 80
13. Run: permit ip any any
14. Apply inbound on the guest LAN interface: ip access-group GUEST-FILTER in
15. From the guest PC, open the browser to http://192.168.10.20 and confirm it fails.
16. From the guest PC ping 192.168.10.20 and confirm it still succeeds.

## 6. Expected results
- OSPF neighbour state is FULL.
- Guest HTTP to the staff server is denied.
- Guest ICMP to the staff server still works.

## 7. Verification
1. Run show ip route ospf on both routers.
2. Run show access-lists and confirm hit counts increase after the HTTP test.

## 8. Troubleshooting
- **No OSPF neighbour:** Check the /30 addresses, no shutdown, and matching area 0 statements.
- **HTTP still works:** Confirm the ACL is applied inbound on the guest LAN interface.

## 9. Cleanup
1. Save the file.
2. No cloud resources are used.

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
