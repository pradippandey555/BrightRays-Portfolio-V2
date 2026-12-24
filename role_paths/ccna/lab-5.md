# Lab 5 Advanced Capstone: Segmented campus with DHCP, NAT, and ACLs

Level: Advanced Capstone
Estimated time: 140 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Build a three-VLAN campus
- Provide DHCP
- Translate inside users to a simulated ISP
- Apply a least-privilege ACL

## 2. Free tools and prerequisites
- Cisco Packet Tracer

## 3. Setup
1. Create ccna-lab5-capstone.pkt.
2. Place one 2911 router, one 2960 switch, three PCs, one server, and one cloud/ISP router.
3. Create VLANs 10 STAFF, 20 GUEST, and 30 SERVERS.

## 4. Scenario and architecture
The campus router performs router-on-a-stick, DHCP for STAFF and GUEST, NAT overload toward a simulated ISP address 203.0.113.2, and an ACL that lets STAFF reach the server while GUEST can only use DNS and HTTP.

## 5. Step-by-step procedure
1. Configure trunking and subinterfaces for VLANs 10, 20, and 30 using the Lab 3 method.
2. Create DHCP pools for STAFF and GUEST with default-router set to each VLAN gateway.
3. Set PCs to DHCP and confirm they receive addresses.
4. Place the server in VLAN 30 with static IP 192.168.30.20.
5. Configure the ISP-facing interface and a default route toward the ISP router.
6. Configure NAT overload with an access list that permits inside LANs.
7. Create an ACL that permits STAFF to the server and permits GUEST only to UDP/53 and TCP/80.
8. Apply the ACL on the guest subinterface inbound.
9. Test STAFF DHCP, STAFF-to-server ping, GUEST HTTP, and GUEST blocked admin ports.
10. Document the IP plan, VLAN table, and test results.

## 6. Expected results
- PCs receive DHCP addresses and gateways.
- STAFF can reach the server.
- GUEST HTTP works and unauthorised ports fail.
- NAT translations appear when inside hosts reach the ISP side.

## 7. Verification
1. show ip dhcp binding
2. show ip nat translations
3. show access-lists
4. Record pass/fail for each test case.

## 8. Troubleshooting
- **PCs get 169.254 addresses:** DHCP pool, helper, or VLAN assignment is wrong.
- **NAT is empty:** Generate traffic and confirm ip nat inside/outside roles.

## 9. Cleanup
1. Save the capstone file and screenshots.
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
