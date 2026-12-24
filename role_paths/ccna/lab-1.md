# Lab 1 Beginner: Packet Tracer topology and IP connectivity

Level: Beginner
Estimated time: 60 minutes
Cost: free resources only
Author: Pradip Pandey
Path: CCNA Networking

## Overview and why it matters
This lab is part of the CCNA Networking path. A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.

Learning objectives:
- Install Packet Tracer
- Place two PCs and one switch
- Assign IPs
- Prove connectivity

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- Cisco Packet Tracer: Free student simulator for Cisco routers and switches. Link: https://www.netacad.com
- Wireshark: Optional free packet viewer. Link: https://www.wireshark.org/download.html
- Cisco Packet Tracer
- Windows, macOS, or Linux host

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Open a browser and go to https://www.netacad.com.
2. Create a free Networking Academy account and confirm the email.
3. Download Packet Tracer for Windows, macOS, or Linux.
4. Click File, then New, and confirm a blank workspace opens.
5. Create a folder named ccna-labs on your computer for saved .pkt files and screenshots.
6. Create a new file named ccna-lab1.pkt.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Two PCs connect to one 2960 switch. Both PCs sit in 192.168.10.0/24. PC0 is 192.168.10.10 and PC1 is 192.168.10.11. The switch needs no IP for this Layer 2 lab.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: From the device panel, drag two PCs and one 2960 switch onto the workspace.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From the device panel, drag two PCs and one 2960 switch onto the workspace.

Expected output: The two PCs and the switch appear on the Packet Tracer workspace.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: Choose Connections, then Copper Straight-Through. Connect PC0 FastEthernet0 to Switch FastEthernet0/1.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Choose Connections, then Copper Straight-Through. Connect PC0 FastEthernet0 to Switch FastEthernet0/1.

Expected output: The cable link lights appear between the PC and the switch.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Connect PC1 FastEthernet0 to Switch FastEthernet0/2.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Connect PC1 FastEthernet0 to Switch FastEthernet0/2.

Expected output: PC1 is cabled to the switch.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: Click PC0, open Desktop, then IP Configuration. Set IP 192.168.10.10 and mask 255.255.255.0.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Click PC0, open Desktop, then IP Configuration. Set IP 192.168.10.10 and mask 255.255.255.0.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: Click PC1 and set IP 192.168.10.11 and mask 255.255.255.0.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Click PC1 and set IP 192.168.10.11 and mask 255.255.255.0.

Expected output: The requested window, page, or console is visible.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: On PC0 Desktop, open Command Prompt and run: ping 192.168.10.11

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On PC0 Desktop, open Command Prompt and run: ping 192.168.10.11

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: On the switch CLI run: enable

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On the switch CLI run: enable

Expected output: The prompt changes to privileged EXEC mode, ending with #.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Then run: show mac address-table

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Then run: show mac address-table

Expected output: The device prints the requested table, such as interfaces, VLANs, routes, or neighbours.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Then run: show interfaces status

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Then run: show interfaces status

Expected output: The device prints the requested table, such as interfaces, VLANs, routes, or neighbours.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Save the file.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Save the file.

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- Ping from PC0 to PC1 shows replies with 0 percent loss.
- show interfaces status shows Fa0/1 and Fa0/2 connected.
- The MAC table lists both PC MAC addresses.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm both PCs use mask 255.255.255.0.
2. Confirm ping succeeds in both directions.
3. Confirm the .pkt file is saved.
4. Repeat the main success test from the procedure and save the output.
5. Confirm every expected result in the previous section is true.
6. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **Ping fails:** Check cable type, interface lights, and that both PCs share the same subnet.
- **Ports show down:** Use a copper straight-through cable and wait for STP to move the port to forwarding.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Save the topology.
2. Close Packet Tracer. No cloud resources are used.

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
Use [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
PC1 can ping the switch SVI but not PC2. One host has the wrong mask. Diagnose with `ipconfig` or the PC IP settings and ping only. Fix the mask, then prove both local ping and gateway ping.

Hint: If the mask is /25 on one host and /24 on the other, they may not share a subnet.

Verification check: Both PCs ping each other and the gateway with 0 percent loss.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `ccna-lab1.pkt`
- `address-table.csv`
- `ping-success.png`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
