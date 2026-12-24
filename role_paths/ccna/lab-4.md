# Lab 4 Advanced: Single-area OSPF and extended ACLs

Level: Advanced
Estimated time: 110 minutes
Cost: free resources only
Author: Pradip Pandey
Path: CCNA Networking

## Overview and why it matters
This lab is part of the CCNA Networking path. A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.

Learning objectives:
- Connect two routers with OSPF
- Advertise LAN networks
- Block guest HTTP to a staff server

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
6. Create ccna-lab4.pkt with two 2911 routers, two 2960 switches, two PCs, and one server.
7. Place STAFF PC and Server on R1 LAN 192.168.10.0/24. Place GUEST PC on R2 LAN 192.168.20.0/24.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
R1-R2 link is 10.0.0.0/30. OSPF process 1 area 0 advertises all connected networks. An extended ACL on R2 blocks guest TCP/80 to the staff server while still allowing ping for testing.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Address R1 G0/0 as 10.0.0.1/30 and R2 G0/0 as 10.0.0.2/30. Bring both interfaces up.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Address R1 G0/0 as 10.0.0.1/30 and R2 G0/0 as 10.0.0.2/30. Bring both interfaces up.

Expected output: The interface or host shows the address from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Address R1 LAN gateway 192.168.10.1 and R2 LAN gateway 192.168.20.1.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Address R1 LAN gateway 192.168.10.1 and R2 LAN gateway 192.168.20.1.

Expected output: The interface or host shows the address from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: On R1 run: router ospf 1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On R1 run: router ospf 1

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: network 10.0.0.0 0.0.0.3 area 0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: network 10.0.0.0 0.0.0.3 area 0

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: network 192.168.10.0 0.0.0.255 area 0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: network 192.168.10.0 0.0.0.255 area 0

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: On R2 run: router ospf 1

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On R2 run: router ospf 1

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: network 10.0.0.0 0.0.0.3 area 0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: network 10.0.0.0 0.0.0.3 area 0

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: network 192.168.20.0 0.0.0.255 area 0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: network 192.168.20.0 0.0.0.255 area 0

Expected output: The router accepts the OSPF command and returns to the config prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Verify with: show ip ospf neighbor

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Verify with: show ip ospf neighbor

Expected output: The device prints the requested table, such as interfaces, VLANs, routes, or neighbours.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Configure the staff server as 192.168.10.20 with HTTP enabled.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure the staff server as 192.168.10.20 with HTTP enabled.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: On R2 create ACL: ip access-list extended GUEST-FILTER

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On R2 create ACL: ip access-list extended GUEST-FILTER

Expected output: The named object exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 12
What you are doing: Run: deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.20 eq 80

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.20 eq 80

Expected output: The copy exists beside the original file.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 13
What you are doing: Run: permit ip any any

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: permit ip any any

Expected output: The ACL command is accepted, and a later show access-lists includes it.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 14
What you are doing: Apply inbound on the guest LAN interface: ip access-group GUEST-FILTER in

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Apply inbound on the guest LAN interface: ip access-group GUEST-FILTER in

Expected output: The ACL command is accepted, and a later show access-lists includes it.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 15
What you are doing: From the guest PC, open the browser to http://192.168.10.20 and confirm it fails.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From the guest PC, open the browser to http://192.168.10.20 and confirm it fails.

Expected output: The test fails, which is the expected result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 16
What you are doing: From the guest PC ping 192.168.10.20 and confirm it still succeeds.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From the guest PC ping 192.168.10.20 and confirm it still succeeds.

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- OSPF neighbour state is FULL.
- Guest HTTP to the staff server is denied.
- Guest ICMP to the staff server still works.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run show ip route ospf on both routers.
2. Run show access-lists and confirm hit counts increase after the HTTP test.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **No OSPF neighbour:** Check the /30 addresses, no shutdown, and matching area 0 statements.
- **HTTP still works:** Confirm the ACL is applied inbound on the guest LAN interface.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Save the file.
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
Use [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
OSPF neighbours stay in ExStart, and later an extended ACL blocks legitimate DNS. Fix MTU or hello mismatch first, then repair ACL order so DNS works and the denied test still fails.

Hint: ExStart often means MTU mismatch. An ACL with deny before permit can black-hole allowed traffic.

Verification check: `show ip ospf neighbor` shows FULL, DNS succeeds, and the denied flow still fails.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ccna-lab4.pkt`
- `ospf-neighbor.png`
- `show-access-lists.png`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
