# Cybersecurity: Learning by Doing

Role path: Cybersecurity
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A Tier 1 analyst validates the alert, inspects the log, and writes what was checked. Interviews usually ask you to walk through a suspicious login. Practise on systems you own, then write the ticket.

## Setup before Tier 1
1. Install VirtualBox from https://www.virtualbox.org/wiki/Downloads.
2. Create Host-only network `LabNet`. Attach Ubuntu and Kali to LabNet only.
3. On Ubuntu run `ip a` and `sudo grep -i fail /var/log/auth.log | tail`.
Expected output: LabNet addresses appear. Auth log lines are readable.

## Tier 1: Beginner (Do It First)

### Exercise 1: Read a failed SSH login
Why it matters: most first tickets start with a failed authentication line.
Do this: from Kali, SSH to Ubuntu with a wrong password. On Ubuntu run `sudo grep -i "failed password" /var/log/auth.log | tail`.
Expected output: a Failed password line with user, source IP, and time.

### Exercise 2: Scan only your lab
Why it matters: scanning systems you do not own is not a lab, it is an incident.
Do this: from Kali run `nmap -sn 192.168.56.0/24` using your LabNet range.
Expected output: only your lab hosts appear.

### Exercise 3: Filter a capture
Why it matters: analysts live in display filters, not full packet dumps.
Do this: capture a ping in Wireshark and apply `icmp`.
Expected output: only ICMP packets remain.

### Exercise 4: Name the Windows events
Why it matters: SOC tickets cite Event IDs, logon types, and failure codes.
Do this: fill a table for 4624, 4625, 4688, 4720, 4732, 7045, 1102, and 4104. Add logon types 2, 3, 5, 7, 10, 11.
Expected output: each ID has a meaning and one analyst use.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Triage a login burst
Why it matters: one failure is noise. Many failures from one IP is a ticket.
Do this: generate five failed SSH logins. Write time, user, source, count, and whether a success followed.
Expected output: the ticket note has those fields.

### Exercise 2: Write the KQL and SPL searches
Why it matters: Sentinel and Splunk ads ask for a KQL or SPL query, not a product slogan.
Do this: save these queries in `detections.md`.

```kusto
SecurityEvent
| where TimeGenerated > ago(1h)
| where EventID == 4625
| summarize Attempts = count() by TargetAccount, IpAddress
| where Attempts > 10
```

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4625 earliest=-24h
| stats count by Account_Name, src_ip
| where count > 5
| sort - count
```

Expected output: both queries are saved and you can explain every line.

### Exercise 3: Phishing header check
Why it matters: From and Reply-To mismatches are a common first clue.
Do this: open a sample `.eml`. Record From, Reply-To, Return-Path, SPF, DKIM, and DMARC.
Expected output: a mismatch or fail is recorded, or you write why the message looks aligned.

### Exercise 4: PCAP triage
Why it matters: a capture is useful only after a filter and a stream follow.
Do this: apply `dns`, `http.request`, and `tcp.flags.syn == 1 && tcp.flags.ack == 0`. Follow one TCP stream.
Expected output: notes list scan, cleartext, odd DNS, or beaconing, or state that none were seen.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Benign look-alike test
Why it matters: a detection that fires on normal admin work will be ignored.
Do this: run the same failed-login search against a planned admin password mistake.
Expected output: the benign case does not alert, or the exception is documented.

### Exercise 2: Prioritise a CVE
Why it matters: CVSS alone is not how current SOC and vuln teams rank work.
Do this: rank one finding with CISA KEV first, then EPSS, then CVSS, then exposure.
Expected output: the ranking note uses that order.

### Exercise 3: Wazuh true positive and false positive
Why it matters: a free SIEM rule is unfinished until both cases are tested.
Do this: install Wazuh or use the lab in this path. Trigger one malicious case and one benign look-alike.
Expected output: the rule fires on the malicious case. The benign result is recorded.

### Exercise 4: Escalation handover
Why it matters: Tier 2 should understand the ticket in 30 seconds.
Do this: write alert ID, UTC time, user, host, IP, evidence, competing explanations, verdict, confidence, and next action.
Expected output: the handover can be read without opening the raw log.

### Exercise 5: Suspicious login walkthrough
Why it matters: this is the interview.
Do this: say the flow out loud: validate, gather context, check 4625 status and sub-status, correlate, decide, escalate. Name one benign and one malicious explanation.
Expected output: a recording or written script covers Event IDs, logon type, and the ticket sentence.

## Job tables you use while doing the work

### Windows Event IDs
| ID | Meaning | Analyst use |
|---|---|---|
| 4624 | Successful logon | Check logon type, account, source IP |
| 4625 | Failed logon | Check Status and Sub Status |
| 4688 | Process created | Command line needs audit policy |
| 4720 | User created | Persistence |
| 4732 | Local group member added | 4720 then 4732 can mean a backdoor admin |
| 7045 | New service | Persistence or remote service |
| 1102 | Security log cleared | High priority |
| 4104 | PowerShell script block | Script content |

4625 codes: `0xC000006A` valid user wrong password; `0xC0000064` user does not exist; `0xC0000234` locked out. Many `0xC000006A` across many accounts from one IP suggests password spray.

### Sysmon
| ID | Meaning |
|---|---|
| 1 | Process create with command line and hashes |
| 3 | Network connect |
| 10 | Process access, including LSASS |
| 11 | File create |
| 22 | DNS query |

Correlate with ProcessGuid, not PID.

### Linux logs
Ubuntu `/var/log/auth.log`. RHEL `/var/log/secure`. Also `journalctl -u ssh`, `last`, `lastb`, `ss -tulpn`.

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [TryHackMe free rooms](https://tryhackme.com/): defensive practice rooms.
- [LetsDefend](https://letsdefend.io/): free SOC simulator tier.
- [PortSwigger Web Security Academy](https://portswigger.net/web-security): free web labs.
- [Microsoft Learn SC-200 / Sentinel](https://learn.microsoft.com/en-us/training/): Sentinel study modules. This path does not claim SC-200.
- [Blue Team Labs Online](https://blueteamlabs.online/): free defensive labs.
- [MITRE ATT&CK](https://attack.mitre.org/): technique reference for ticket mapping.
- [freeCodeCamp cybersecurity](https://www.freecodecamp.org/news/tag/cybersecurity/): free security lessons.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): information security practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Lab 3 Intermediate, Labs 4-5 Advanced.

## Portfolio rule
Publish the query, the log excerpt, and the ticket sentence. Practise only on LabNet or other systems you own. Do not publish secrets or real personal data.
