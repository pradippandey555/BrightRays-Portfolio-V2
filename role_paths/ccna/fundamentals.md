# CCNA Networking: Learning Fundamentals for Beginners

Role path: CCNA Networking
Audience: beginners and career switchers
Cost: free tools only
Author: Pradip Pandey

## 1. Why this path matters
This guide is the starting document for the CCNA Networking path. Read it before Lab 1. Every later lab assumes you can install the free tools listed here, keep notes, and verify your own work.

## 2. Learning outcomes
After this guide you should be able to:
- Explain OSI and TCP/IP layers with a real packet example.
- Subnet a /24 network and assign host addresses.
- Install Cisco Packet Tracer and build a two-PC topology.
- Verify connectivity with ping and show commands.

## 3. Core concepts
- **OSI model:** Seven layers from physical cabling to application protocols such as HTTP and DNS.
- **IPv4 addressing:** A host needs an IP address, subnet mask, and usually a default gateway.
- **Switching:** Switches forward frames using MAC addresses and can separate traffic with VLANs.
- **Routing:** Routers forward packets between networks using a routing table.
- **Verification:** Use ping, traceroute, show ip interface brief, and show vlan brief.

## 4. Free tools you will use
- Cisco Packet Tracer from Cisco Networking Academy (free student account).
- A notes file for IP plans and command output.
- Optional: Wireshark on the host PC for later packet captures.

## 5. Safe lab rules
- Practise only on systems you own or on isolated virtual networks.
- Never scan, exploit, or log in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 6. Beginner study plan
1. Create a Packet Tracer account and install Packet Tracer.
2. Complete Lab 1 and record every ping result.
3. Complete VLAN and inter-VLAN labs before touching OSPF.
4. Finish the campus capstone and export the .pkt file plus screenshots.

## 7. How to use the labs
1. Open Lab 1 and complete every numbered step.
2. Copy expected outputs into a lab journal.
3. If a verification command fails, use the troubleshooting section before moving on.
4. Finish Lab 5 only after Labs 1-4 verify cleanly.

## 8. First action
Start Lab 1: Packet Tracer topology and IP connectivity after you install the tools in section 4.

## 9. Evidence to keep
- Screenshots of successful verification commands
- A one-page summary of what you built
- Cleanup confirmation so no paid cloud resources remain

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
