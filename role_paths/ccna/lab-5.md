# Lab 5 Advanced Capstone: Segmented campus with DHCP, NAT, and ACLs

Level: Advanced Capstone
Estimated time: 140 minutes
Cost: free resources only
Author: Pradip Pandey
Path: CCNA Networking

## Overview and why it matters
This lab is part of the CCNA Networking path. A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.

Learning objectives:
- Build a three-VLAN campus
- Provide DHCP
- Translate inside users to a simulated ISP
- Apply a least-privilege ACL

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Cisco Packet Tracer: Free student simulator for Cisco routers and switches. Link: https://www.netacad.com
- Wireshark: Optional free packet viewer. Link: https://www.wireshark.org/download.html
- Cisco Packet Tracer

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open a browser and go to https://www.netacad.com.
2. Create a free Networking Academy account and confirm the email.
3. Download Packet Tracer for Windows, macOS, or Linux.
4. Click File, then New, and confirm a blank workspace opens.
5. Create a folder named ccna-labs on your computer for saved .pkt files and screenshots.
6. Create ccna-lab5-capstone.pkt.
7. Place one 2911 router, one 2960 switch, three PCs, one server, and one cloud/ISP router.
8. Create VLANs 10 STAFF, 20 GUEST, and 30 SERVERS.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
The campus router performs router-on-a-stick, DHCP for STAFF and GUEST, NAT overload toward a simulated ISP address 203.0.113.2, and an ACL that lets STAFF reach the server while GUEST can only use DNS and HTTP.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Configure trunking and subinterfaces for VLANs 10, 20, and 30 using the Lab 3 method.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure trunking and subinterfaces for VLANs 10, 20, and 30 using the Lab 3 method.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Create DHCP pools for STAFF and GUEST with default-router set to each VLAN gateway.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create DHCP pools for STAFF and GUEST with default-router set to each VLAN gateway.

Expected output: The copy exists beside the original file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Set PCs to DHCP and confirm they receive addresses.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set PCs to DHCP and confirm they receive addresses.

Expected output: The copy exists beside the original file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Place the server in VLAN 30 with static IP 192.168.30.20.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Place the server in VLAN 30 with static IP 192.168.30.20.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Configure the ISP-facing interface and a default route toward the ISP router.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure the ISP-facing interface and a default route toward the ISP router.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Configure NAT overload with an access list that permits inside LANs.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure NAT overload with an access list that permits inside LANs.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Create an ACL that permits STAFF to the server and permits GUEST only to UDP/53 and TCP/80.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Create an ACL that permits STAFF to the server and permits GUEST only to UDP/53 and TCP/80.

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Apply the ACL on the guest subinterface inbound.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Apply the ACL on the guest subinterface inbound.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Test STAFF DHCP, STAFF-to-server ping, GUEST HTTP, and GUEST blocked admin ports.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Test STAFF DHCP, STAFF-to-server ping, GUEST HTTP, and GUEST blocked admin ports.

Expected output: The ping fails, which is the expected result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Document the IP plan, VLAN table, and test results.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Document the IP plan, VLAN table, and test results.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- PCs receive DHCP addresses and gateways.
- STAFF can reach the server.
- GUEST HTTP works and unauthorised ports fail.
- NAT translations appear when inside hosts reach the ISP side.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. show ip dhcp binding
2. show ip nat translations
3. show access-lists
4. Record pass/fail for each test case.
5. Repeat the main success test from the procedure and save the output.
6. Confirm every expected result in the previous section is true.
7. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **PCs get 169.254 addresses:** DHCP pool, helper, or VLAN assignment is wrong.
- **NAT is empty:** Generate traffic and confirm ip nat inside/outside roles.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Save the capstone file and screenshots.
2. No cloud resources are used.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Output-reading check
Paste or screenshot the relevant `show` command. Explain each important line in plain English.

## Deliberate fault
Break one item, such as a VLAN assignment, gateway, or OSPF network statement. Use the layered troubleshooting method and record before-and-after output.

## v2.0 note
Practise reading output, not only typing commands. CCNA v2.0 adds more troubleshooting and a 10% AI, Network Operations and Management domain.

## Interview questions from this lab
- How do you verify this VLAN or route?
- What would `show ip interface brief` show if the interface were down?
- Where would you place the ACL and why?

## Practice resource
Use [freeCodeCamp networking](https://www.freecodecamp.org/news/tag/networking/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
GUEST can reach the server SSH port, STAFF cannot browse, and NAT translations are empty. Find the ACL, DHCP, or NAT inside/outside fault with show commands, then restore least privilege.

Hint: Check `show ip nat translations`, `show access-lists`, and the GUEST ACL order.

Verification check: STAFF reaches the server, GUEST is limited to DNS and HTTP, and NAT translations appear.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ccna-lab5-capstone.pkt`
- `nat-translations.png`
- `acl-test-results.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
