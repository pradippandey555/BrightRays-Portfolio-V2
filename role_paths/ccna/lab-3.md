# Lab 3 Intermediate: Router-on-a-stick inter-VLAN routing

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey
Path: CCNA Networking

## Overview and why it matters
This lab is part of the CCNA Networking path. A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.

Learning objectives:
- Add a router
- Create 802.1Q subinterfaces
- Enable inter-VLAN routing

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Cisco Packet Tracer: Free student simulator for Cisco routers and switches. Link: https://www.netacad.com
- Wireshark: Optional free packet viewer. Link: https://www.wireshark.org/download.html
- Cisco Packet Tracer
- Lab 2 VLAN skills

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open a browser and go to https://www.netacad.com.
2. Create a free Networking Academy account and confirm the email.
3. Download Packet Tracer for Windows, macOS, or Linux.
4. Click File, then New, and confirm a blank workspace opens.
5. Create a folder named ccna-labs on your computer for saved .pkt files and screenshots.
6. Create ccna-lab3.pkt with one 2911 router, one 2960 switch, and two PCs.
7. Connect switch Fa0/24 to router G0/0 with a copper straight-through cable.
8. Connect PC0 to Fa0/1 and PC1 to Fa0/2.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
PC0 is STAFF 192.168.10.10/24 with gateway 192.168.10.1. PC1 is GUEST 192.168.20.10/24 with gateway 192.168.20.1. The router uses subinterfaces on G0/0.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Configure switch VLAN 10 and VLAN 20 as in Lab 2.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure switch VLAN 10 and VLAN 20 as in Lab 2.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Set Fa0/1 to access VLAN 10 and Fa0/2 to access VLAN 20.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Set Fa0/1 to access VLAN 10 and Fa0/2 to access VLAN 20.

Expected output: VLAN 10 is created or selected.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: interface fa0/24

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface fa0/24

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: switchport mode trunk

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: switchport mode trunk

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: On the router run: enable

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On the router run: enable

Expected output: The prompt changes to privileged EXEC mode, ending with #.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: configure terminal

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: configure terminal

Expected output: The prompt changes to global configuration mode.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: interface g0/0.10

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface g0/0.10

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: encapsulation dot1Q 10

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: encapsulation dot1Q 10

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: ip address 192.168.10.1 255.255.255.0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ip address 192.168.10.1 255.255.255.0

Expected output: The interface or host shows the address from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Run: interface g0/0.20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface g0/0.20

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: encapsulation dot1Q 20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: encapsulation dot1Q 20

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 12
What you are doing: Run: ip address 192.168.20.1 255.255.255.0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: ip address 192.168.20.1 255.255.255.0

Expected output: The interface or host shows the address from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 13
What you are doing: Run: interface g0/0

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface g0/0

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 14
What you are doing: Run: no shutdown

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: no shutdown

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 15
What you are doing: Configure PC0 gateway 192.168.10.1 and PC1 gateway 192.168.20.1.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure PC0 gateway 192.168.10.1 and PC1 gateway 192.168.20.1.

Expected output: The interface or host shows the address from this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 16
What you are doing: From PC0 ping 192.168.20.10.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From PC0 ping 192.168.20.10.

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 17
What you are doing: On the router run: show ip interface brief

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On the router run: show ip interface brief

Expected output: The device prints the requested table, such as interfaces, VLANs, routes, or neighbours.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- G0/0.10 and G0/0.20 show up/up.
- PC0 can ping PC1 across VLANs.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Verify both gateways reply to ping.
2. Verify show ip route includes 192.168.10.0 and 192.168.20.0 as connected.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Inter-VLAN ping fails:** Confirm trunk mode, matching VLAN IDs, and PC default gateways.
- **Subinterface down:** Bring up the physical G0/0 interface with no shutdown.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Save the topology.
2. No cloud resources to delete.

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
Use [SubnettingPractice](https://subnettingpractice.com/) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
Inter-VLAN ping fails. The subinterface is up, but the PC gateway points at the physical router IP instead of the VLAN gateway. Diagnose with `show ip interface brief` and the PC gateway setting.

Hint: The PC must use the subinterface IP for its own VLAN.

Verification check: Cross-VLAN ping succeeds after the gateway is corrected.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ccna-lab3.pkt`
- `show-ip-int-brief.png`
- `gateway-fix.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
