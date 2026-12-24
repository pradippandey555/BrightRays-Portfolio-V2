# Cybersecurity: Learning Fundamentals for Beginners

Role path: Cybersecurity
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
Cybersecurity work is practical. A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
Treat a lab like a locked workshop. You may test the machines inside the workshop. You may not walk into a neighbour's house and try the locks.

Read this guide once before Lab 1. Then keep it open while you work. If a lab step uses a word you do not know, come back to the glossary.

## 3. Learning outcomes
After this guide you should be able to:
- Explain the role in two or three plain sentences.
- Install or open the free tools listed below.
- Use the starter commands or clicks without guessing.
- Avoid the common beginner mistakes.
- Answer the entry-level interview questions.
- Follow the six-week roadmap and tick the readiness checklist.

## 4. Core concepts from scratch
Treat a lab like a locked workshop. You may test the machines inside the workshop. You may not walk into a neighbour's house and try the locks.

Work through these ideas slowly:
- CIA triad: Confidentiality, integrity, and availability.
- Threat: Something that can cause harm, such as a stolen password.
- Vulnerability: A weakness that a threat can use.
- Risk: The chance and impact of a harmful event.
- Attack surface: Every exposed service or account that could be targeted.
- Log: A time-stamped record of activity.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **CIA triad:** Confidentiality, integrity, and availability.
- **Threat:** Something that can cause harm, such as a stolen password.
- **Vulnerability:** A weakness that a threat can use.
- **Risk:** The chance and impact of a harmful event.
- **Attack surface:** Every exposed service or account that could be targeted.
- **Log:** A time-stamped record of activity.
- **Alert:** A notice that something may need investigation.
- **IOC:** An indicator of compromise, such as a suspicious IP or hash.
- **SIEM:** A system that collects and searches security logs.
- **Authorisation:** Written permission to test a system.
- **Containment:** Actions that stop an incident from spreading.
- **LabNet:** The isolated host-only network used in these labs.

## 6. Essential tools and free download links
- **VirtualBox:** Free hypervisor for isolated VMs. Download or sign up at https://www.virtualbox.org/wiki/Downloads
- **Ubuntu 22.04:** Free defender VM. Download or sign up at https://ubuntu.com/download/desktop
- **Kali Linux:** Free lab workstation for authorised tests. Download or sign up at https://www.kali.org/get-kali/
- **Wireshark:** Free packet analyser. Download or sign up at https://www.wireshark.org/download.html
- **Nmap:** Free host and port scanner for lab targets. Download or sign up at https://nmap.org/download.html

Create one notes folder before Lab 1. Save screenshots with names such as `cybersecurity-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `ip addr` — Show local IP addresses.
- `ping -c 3 192.168.56.20` — Test lab connectivity.
- `nmap -sn 192.168.56.0/24` — Discover live lab hosts.
- `sudo ss -tulpn` — List listening services.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Scanning a public IP or a home router instead of the lab VM.
- Bridging vulnerable VMs to the internet.
- Skipping screenshots and then being unable to prove the result.
- Treating a single failed login as a confirmed breach.
- Writing a report with no timestamps or source addresses.

## 9. Entry-level interview questions and model answers
**Q: What is the CIA triad?**

A: Confidentiality keeps data private, integrity keeps data accurate, and availability keeps systems usable.

**Q: Why isolate a lab?**

A: Vulnerable machines can be attacked or can attack others if they are bridged to a real network.

**Q: What is the difference between a log and an alert?**

A: A log is a raw record. An alert is a rule or analyst decision that a record may matter.

**Q: What should an incident note include?**

A: Time, source, target, evidence, action taken, and the next step.

**Q: What is least privilege?**

A: Give an account only the access it needs for its job.

**Q: When is a scan authorised?**

A: Only when you own the target or have written permission.

## 10. Six-week free-resource study roadmap
1. Week 1: Build the isolated VirtualBox lab and finish Lab 1.
2. Week 2: Practise authorised Nmap scans in Lab 2.
3. Week 3: Capture and filter packets in Lab 3.
4. Week 4: Install Wazuh and find SSH alerts in Lab 4.
5. Week 5: Write the incident-response capstone in Lab 5.
6. Week 6: Rebuild the timeline from saved evidence and present it in five minutes.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can explain CIA and authorisation in plain English.
- I can keep lab VMs on an isolated network.
- I can run a scan only against my own lab host.
- I can filter a packet capture.
- I can write a short incident note with evidence.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
## Employer knowledge: Tier 1 SOC and junior cyber analyst
Australian SOC work is commonly described as Monitor, Validate, Triage, Escalate, Record. Interviews test investigation thinking. The usual question is: walk me through a suspicious login.

### Investigation flow
1. Validate the alert and confirm the source system.
2. Gather user, host, and asset context.
3. Analyse the indicator, including logon type and failure code.
4. Correlate a wider time window and other log sources.
5. Decide and document, including what would change your mind.
6. Escalate with a plain handover if confidence or impact requires it.

### Windows Event IDs
| ID | Meaning | Analyst use |
|---|---|---|
| 4624 | Successful logon | Check logon type, account, source IP, workstation |
| 4625 | Failed logon | Brute force or spray; check Status and Sub Status |
| 4648 | Explicit credential logon | runas or stolen credentials |
| 4672 | Special privileges | Admin session, noisy for SYSTEM |
| 4740 | Account lockout | Often first sign of spray |
| 4688 | Process created | Command line needs the audit GPO |
| 4720 | User created | Persistence |
| 4732 | Member added to local group | 4720 then 4732 can mean a backdoor admin |
| 7045 | New service installed | Persistence or PsExec-style service |
| 1102 | Security log cleared | High priority |
| 4104 | PowerShell script block | Deobfuscated script content |

Logon types to memorise: 2 interactive, 3 network, 5 service, 7 unlock, 10 RDP, 11 cached.

4625 codes: 0xC000006A valid user wrong password; 0xC0000064 user does not exist; 0xC0000234 locked out. Many 0xC000006A across many accounts from one IP suggests password spray.

### Sysmon IDs
| ID | Meaning |
|---|---|
| 1 | Process creation with command line, parent, hashes |
| 3 | Network connection |
| 10 | Process access, including LSASS |
| 11 | File created |
| 12/13/14 | Registry persistence |
| 22 | DNS query with process |

Correlate processes with ProcessGuid, not PID.

### Linux log sources
- Ubuntu: `/var/log/auth.log`
- RHEL family: `/var/log/secure`
- `journalctl -u ssh`, `last`, `lastb`, `ss -tulpn`
- SSH strings: Failed password, Accepted password, Invalid user

### Microsoft Sentinel KQL
```kusto
SecurityEvent
| where TimeGenerated > ago(1h)
| where EventID == 4625
| summarize Attempts = count() by TargetAccount, IpAddress
| where Attempts > 10
```

```kusto
SecurityEvent
| where EventID in (4624, 4625)
| summarize Fails = countif(EventID == 4625), Success = countif(EventID == 4624) by Account, IpAddress
| where Fails > 10 and Success > 0
```

### Splunk SPL
```spl
index=windows sourcetype=WinEventLog:Security EventCode=4625 earliest=-24h
| stats count by Account_Name, src_ip
| where count > 5
| sort - count
```

Wazuh is the free SIEM for labs. Test every custom rule against a malicious case and a benign look-alike.

### Phishing headers
Preserve the original `.eml`. Read Received hops bottom-up. Weigh SPF, DKIM, and DMARC together. Compare From, Reply-To, and Return-Path. If a user entered credentials: reset the password, revoke sessions, review sign-in logs, and check mailbox rules.

### PCAP triage
Use display filters such as `ip.addr ==`, `dns`, `http.request`, and `tcp.flags.syn == 1 && tcp.flags.ack == 0`. Follow TCP stream. Look for scans, cleartext credentials, odd DNS, and beaconing.

### Vulnerability prioritisation
Order: CISA KEV first, then EPSS, then CVSS as a tiebreaker, then exposure and asset criticality. CVSS should not be used alone.

### Frameworks
Teach ASD Essentials (15 October 2026) and Essential Eight together. Also know MITRE ATT&CK, NIST CSF 2.0 including Govern, NIST SP 800-61 Rev. 3, and ISO 27001.

### SC-200 alignment
From 19 January 2027, SC-200 skills cover managing a security operations environment, responding to incidents, and threat hunting. Use that as a study checklist. This path does not claim the certification.

### Escalation handover template
- Alert name and ID
- Time in UTC and local time
- User, host, IP
- What was observed and what was checked
- Queries and evidence
- Competing explanations
- Verdict and confidence
- Actions taken and recommended
- Open questions

### Interview walkthrough: suspicious login
Say the flow out loud. Name the Event IDs you would open. State one benign explanation and one malicious explanation. Finish with what you would write in the ticket.
