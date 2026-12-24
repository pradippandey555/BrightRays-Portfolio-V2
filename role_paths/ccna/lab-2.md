# Lab 2 Beginner: VLANs and access ports

Level: Beginner
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey
Path: CCNA Networking

## Overview and why it matters
This lab is part of the CCNA Networking path. A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.

Learning objectives:
- Create VLAN 10 and VLAN 20
- Assign access ports
- Prove same-VLAN ping works and cross-VLAN ping fails

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Cisco Packet Tracer: Free student simulator for Cisco routers and switches. Link: https://www.netacad.com
- Wireshark: Optional free packet viewer. Link: https://www.wireshark.org/download.html
- Cisco Packet Tracer
- ccna-lab1 skills

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open a browser and go to https://www.netacad.com.
2. Create a free Networking Academy account and confirm the email.
3. Download Packet Tracer for Windows, macOS, or Linux.
4. Click File, then New, and confirm a blank workspace opens.
5. Create a folder named ccna-labs on your computer for saved .pkt files and screenshots.
6. Place one 2960 switch and four PCs.
7. Cable PC0 and PC1 to Fa0/1 and Fa0/2. Cable PC2 and PC3 to Fa0/3 and Fa0/4.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
VLAN 10 is STAFF: PC0 192.168.10.10 and PC1 192.168.10.11. VLAN 20 is GUEST: PC2 192.168.20.10 and PC3 192.168.20.11. No router is present, so VLANs must stay isolated.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: Configure PC IPs as listed in the scenario.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Configure PC IPs as listed in the scenario.

Expected output: The named object or setting exists and matches this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: On the switch run: enable

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On the switch run: enable

Expected output: The prompt changes to privileged EXEC mode, ending with #.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Run: configure terminal

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: configure terminal

Expected output: The prompt changes to global configuration mode.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Run: vlan 10

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: vlan 10

Expected output: VLAN 10 is created or selected.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Run: name STAFF

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: name STAFF

Expected output: VLAN 10 is named STAFF.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Run: vlan 20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: vlan 20

Expected output: VLAN 20 is created or selected.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Run: name GUEST

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: name GUEST

Expected output: VLAN 20 is named GUEST.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Run: interface range fa0/1-2

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface range fa0/1-2

Expected output: The interface range is selected for configuration.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Run: switchport mode access

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: switchport mode access

Expected output: The interface is set as an access port.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Run: switchport access vlan 10

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: switchport access vlan 10

Expected output: VLAN 10 is created or selected.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Run: interface range fa0/3-4

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: interface range fa0/3-4

Expected output: The interface range is selected for configuration.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 12
What you are doing: Run: switchport mode access

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: switchport mode access

Expected output: The interface is set as an access port.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 13
What you are doing: Run: switchport access vlan 20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: switchport access vlan 20

Expected output: VLAN 20 is created or selected.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 14
What you are doing: Run: end

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: end

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 15
What you are doing: Run: show vlan brief

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Run: show vlan brief

Expected output: The device prints the requested table, such as interfaces, VLANs, routes, or neighbours.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 16
What you are doing: From PC0 ping 192.168.10.11. This should succeed.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From PC0 ping 192.168.10.11. This should succeed.

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 17
What you are doing: From PC0 ping 192.168.20.10. This should fail.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From PC0 ping 192.168.20.10. This should fail.

Expected output: The ping fails, which is the expected result for this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- show vlan brief lists Fa0/1 and Fa0/2 in VLAN 10 and Fa0/3 and Fa0/4 in VLAN 20.
- Same-VLAN ping succeeds. Cross-VLAN ping fails.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Run show vlan brief and screenshot the port assignments.
2. Record both ping results in the lab journal.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Cross-VLAN ping succeeds:** A port is still in VLAN 1 or a PC has the wrong IP.
- **Same-VLAN ping fails:** Check access VLAN, cable, and PC mask.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Save ccna-lab2.pkt.
2. No cloud cleanup is required.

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
Use [Jeremy's IT Lab](https://www.youtube.com/@JeremysITLab) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
VLAN 20 hosts cannot talk to each other. One access port is still in VLAN 1, and the other is in VLAN 20. Use `show vlan brief` only, then fix the port.

Hint: Do not start with the router. Read the VLAN table first.

Verification check: `show vlan brief` shows both ports in VLAN 20, and the hosts ping.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ccna-lab2.pkt`
- `show-vlan-brief.png`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
