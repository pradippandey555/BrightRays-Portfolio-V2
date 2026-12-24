# Lab 3 Intermediate: Wireshark traffic analysis

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey
Path: Cybersecurity

## Overview and why it matters
This lab is part of the Cybersecurity path. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

Learning objectives:
- Capture ICMP and HTTP on LabNet
- Filter packets
- Export a short analysis

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
- VirtualBox: Free hypervisor for isolated VMs. Link: https://www.virtualbox.org/wiki/Downloads
- Ubuntu 22.04: Free defender VM. Link: https://ubuntu.com/download/desktop
- Kali Linux: Free lab workstation for authorised tests. Link: https://www.kali.org/get-kali/
- Wireshark: Free packet analyser. Link: https://www.wireshark.org/download.html
- Nmap: Free host and port scanner for lab targets. Link: https://nmap.org/download.html
- Wireshark
- Lab VMs

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

1. Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.
2. Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.
3. Download Kali Linux from https://www.kali.org/get-kali/.
4. Create two VMs and attach both to LabNet only.
5. Install both operating systems and take a snapshot named clean-start.
6. Create a folder named cyber-labs for notes, scans, and screenshots.
7. Install Wireshark on the host or Kali: sudo apt install -y wireshark
8. Allow non-root capture if prompted.

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
Generate ping and a simple HTTP request between Kali and Ubuntu, then analyse the capture.

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

### Step 1
What you are doing: On Ubuntu run: sudo apt install -y python3

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Ubuntu run: sudo apt install -y python3

Expected output: The package command finishes without an error and returns to the prompt.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 2
What you are doing: On Ubuntu run: python3 -m http.server 8080

Why this step matters: complete this action and check the expected output before the next step.

Do this now: On Ubuntu run: python3 -m http.server 8080

Expected output: The script prints the expected totals or version.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 3
What you are doing: Start Wireshark and capture on the LabNet interface.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Start Wireshark and capture on the LabNet interface.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 4
What you are doing: From Kali run: ping -c 4 192.168.56.20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From Kali run: ping -c 4 192.168.56.20

Expected output: Ping replies appear with 0 percent loss, unless this step expects isolation.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 5
What you are doing: From Kali run: curl http://192.168.56.20:8080

Why this step matters: complete this action and check the expected output before the next step.

Do this now: From Kali run: curl http://192.168.56.20:8080

Expected output: The HTTP response headers or body for this step appear.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 6
What you are doing: Stop the capture.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Stop the capture.

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 7
What you are doing: Apply filter: icmp

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Apply filter: icmp

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 8
What you are doing: Apply filter: http

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Apply filter: http

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 9
What you are doing: Apply filter: ip.addr == 192.168.56.20

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Apply filter: ip.addr == 192.168.56.20

Expected output: The action completes, and the lab journal records the actual output and any error.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 10
What you are doing: Export the capture as cyber-lab3.pcapng

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Export the capture as cyber-lab3.pcapng

Expected output: The file is saved and can be reopened.

Success check: if the expected output is missing, use Troubleshooting before you continue.
### Step 11
What you are doing: Write the source, destination, and protocol for three packets.

Why this step matters: complete this action and check the expected output before the next step.

Do this now: Write the source, destination, and protocol for three packets.

Expected output: The note is saved and contains the points named in this step.

Success check: if the expected output is missing, use Troubleshooting before you continue.

## Expected results
- ICMP echo request and reply are visible.
- HTTP GET to port 8080 is visible.
- The pcap file is saved.

## Verification and testing
Run every check below. Save a screenshot of each successful result.
1. Confirm filters change the packet list.
2. Confirm no capture was taken on a public interface.
3. Repeat the main success test from the procedure and save the output.
4. Confirm every expected result in the previous section is true.
5. Write pass or fail for each check in your lab journal.

## Troubleshooting common beginner mistakes
- **No packets:** Capture on the LabNet adapter.
- **HTTP missing:** Confirm the Python server is still running.
- Wrong folder or device: run pwd or check the selected VM, then repeat the step.
- Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.
- A cloud or container resource is still running: stop or delete it before you finish.

## Cleanup and portfolio tips
1. Stop the Python HTTP server with Ctrl+C.
2. Keep the pcap for the journal.

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
## Employer practice addendum

## Analyst interpretation
Ask what this lab would look like in logs. For authentication work, name 4624 or 4625, the logon type, and one Linux auth.log string. For detection work, write the query and one benign case that must not alert.

## Deliberate fault
Break one setting on purpose, such as the wrong log source or a rule that is too broad. Record the symptom, the check you ran, and the fix.

## Portfolio deliverable
Write the lab as a ticket: scope, evidence, competing explanations, verdict, and next action.

## Interview questions from this lab
- Walk me through a suspicious login.
- Which Event IDs matter for this case?
- How did you test that the detection does not fire on benign activity?

## Practice resource
Use [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
The capture looks noisy. A DNS query to an odd domain is hidden in the traffic. Apply `dns`, follow the stream if needed, and write source, query, and why it is suspicious or benign.

Hint: Start with `dns` and `http.request`, not the full packet list.

Verification check: The note names the DNS query, source host, and verdict.

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
- `pcap-triage.md`
- `dns-filter.png`
- `README.md`
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
