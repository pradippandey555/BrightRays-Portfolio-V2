#!/usr/bin/env python3
"""Append employer-required knowledge and practice to every fundamentals guide and lab."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "role_paths"

FUNDAMENTALS = {
    "cybersecurity": """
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
""",
    "ccna": """
## Employer knowledge: CCNA 200-301 v1.1 and v2.0
CCNA 200-301 v1.1 remains available until 2 February 2027. v2.0 starts 3 February 2027. v1.1 domains: Network Fundamentals 20%, Network Access 20%, IP Connectivity 25%, IP Services 10%, Security Fundamentals 15%, Automation and Programmability 10%.

v2.0 regroups into Network Infrastructure and Connectivity, Switching and Network Access, IP Routing, Network Services and Security, and a new AI, Network Operations and Management domain at 10%. Expect more troubleshooting and output-reading questions. This path does not claim a CCNA certificate.

### Command reference
| Task | Commands |
|---|---|
| Health | `show ip interface brief`, `show interfaces status`, `show version`, `show running-config` |
| VLANs | `show vlan brief`, `show interfaces trunk` |
| Routing | `show ip route`, `show ip route ospf` |
| OSPF | `show ip ospf neighbor`, `show ip ospf interface brief` |
| ACLs | `show access-lists` |
| NAT | `show ip nat translations` |
| Client | `ipconfig /all`, `ping`, `tracert`, `nslookup` |

### Administrative distances
Connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120, iBGP 200.

### OSPF neighbour states
Down, Init, 2-Way, ExStart, Exchange, Loading, Full. Neighbours must match area, subnet, hello/dead timers, authentication, and MTU. ExStart often means MTU mismatch.

### ACL placement
Standard ACLs, numbered 1-99 or 1300-1999, go near the destination. Extended ACLs, numbered 100-199 or 2000-2699, go near the source. Every ACL ends with an implicit deny.

### Junior troubleshooting scenarios
1. PC cannot reach another VLAN: check IP, mask, gateway, VLAN, trunk, SVI, routing, then ACL.
2. DHCP failure: pool, relay `ip helper-address`, or VLAN.
3. OSPF stuck: timers, area, subnet, auth, passive interface, MTU.
4. Err-disabled port: port security or BPDU Guard.
5. ACL blocks legitimate traffic: order, implicit deny, wrong direction.
6. NAT not translating: missing inside/outside or ACL mismatch.

Use the method: identify, gather facts, hypothesise, test, fix, verify, document.

### AI and network operations
v2.0 adds AI and network operations. At entry level, know that telemetry, baselines, and automation can assist troubleshooting, and that an analyst still verifies the device output.
""",
    "cloud": """
## Employer knowledge: cloud and cloud security
Know the shared responsibility model, IaaS/PaaS/SaaS, and Zero Trust: verify explicitly, least privilege, assume breach.

### Azure focus
- Entra ID users, groups, roles
- RBAC roles and scopes
- VNets, subnets, NSGs, route tables
- Azure Monitor, Activity Log, Log Analytics
- Microsoft Sentinel and Defender for Cloud
- Key Vault and managed identities
- Storage public access disabled

### AWS equivalents
IAM, VPC, security groups, CloudTrail, GuardDuty, Security Hub, AWS Config, KMS, S3 Block Public Access.

### Certification alignment
Study path often listed in ads: AZ-900, then AZ-104, then AZ-500 or SC-200. This path does not claim those certifications.

### Portfolio evidence
Least-privilege assessment: excessive policy, restricted policy, allowed test, denied test, audit log.
""",
    "administration": """
## Employer knowledge: systems administration
### Active Directory and Group Policy
Domains, OUs, users, groups, AGDLP, FSMO awareness. GPO order LSDOU. Verify with `gpupdate /force` and `gpresult /r`.

### DNS and DHCP
A, AAAA, CNAME, MX, PTR, SRV, TXT. Scopes, reservations, relay.

### PowerShell
`Get-ADUser`, `Get-WinEvent`, `Get-Service`, `Import-Csv`.

### Operations
Patch windows, CIS or Microsoft baselines, 3-2-1 backups, restore testing, RPO and RTO. Interviewers ask when you last restored something.

### Practical test style
A sandbox with several faults. Read logs before changing settings. Ask before rebooting. Document remaining issues.
""",
    "iam": """
## Employer knowledge: identity and access management
IAM analyst work includes access requests, joiner-mover-leaver, access reviews, and audit reporting.

### Core controls
Least privilege, RBAC, separation of duties, MFA, phishing-resistant MFA, Conditional Access signals and controls, SAML, OAuth 2.0 with PKCE, OIDC.

### Privileged access
PIM eligible versus active roles, just-in-time access, break-glass accounts.

### Free labs
Keycloak, FreeIPA, Entra ID free tier.

### SC-300 alignment
SC-300 covers user identities, authentication and access management, workload identities, and identity governance. This path does not claim the certification.

### Interview scenarios
A manager approved admin rights for an intern. How do you find accounts of people who left? A mover kept old access.
""",
    "devops": """
## Employer knowledge: DevOps and DevSecOps
Git clone, branch, commit, pull request, protected branches, `.gitignore`.

GitHub Actions: workflows, jobs, steps, secrets, environments.

Docker: image versus container, Dockerfile, `docker run`, `docker ps`, `docker logs`.

Terraform: `init`, `plan`, `apply`, state.

Shift-left tools: Gitleaks, Dependabot, `pip-audit`, Trivy, Semgrep awareness, SBOM awareness, OWASP Top 10, STRIDE.

Australian junior ads often ask for Linux CLI, Python or Bash, networking basics, CI troubleshooting, and runbooks. AWS Cloud Practitioner is sometimes listed as desirable. This path does not claim that certification.
""",
    "linux": """
## Employer knowledge: Linux administration
Must-haves: CLI, permissions, sudo, systemd, journald, logs, DNS, `ss`, ticketing, change windows, Bash.

### Commands
`ls -l`, `chmod`, `chown`, `useradd`, `usermod -aG`, `systemctl status`, `journalctl -u`, `df -h`, `du -sh`, `ss -tulpn`, `ip a`, `ufw status`, `crontab -l`, `tar`.

### Hardening
`PermitRootLogin no`, `PasswordAuthentication no`, key auth, default-deny firewall, updates, fail2ban, auditd, CIS awareness.

### Practical exercises
Disk full triage, service will not start, least-privilege sudo request, Bash script listing the largest directories in `/var`.

Red flags: `chmod -R 777`, disabling the firewall without a reason, rebooting first, no verification.
""",
    "ict-analyst": """
## Employer knowledge: ICT and cybersecurity analyst
Freshers are often asked for SQL joins and aggregates, spreadsheet analysis, Power BI, requirements, user stories, and process mapping.

BA workflow: Elicit, Analyse, Document, Communicate, Validate.

ITIL 4: incident versus problem versus change versus request. Priority is impact times urgency.

Security-flavoured analyst work: risk register, gap analysis against Essential Eight, ASD Essentials, or ISO 27001 Annex A, and control evidence.

Portfolio evidence: requirements for a fictional SOC ticket improvement, SQL of incident data, dashboard of trends, and an Essential Eight to ASD Essentials gap note.
""",
}

LAB_APPEND = {
    "cybersecurity": """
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
""",
    "ccna": """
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
""",
    "cloud": """
## Employer practice addendum

## Analyst interpretation
Record which identity performed the change and where the Activity Log, CloudTrail, or NSG evidence lives.

## Deliberate fault
Remove one required rule or role, observe the failure, then restore least privilege and retest.

## Portfolio deliverable
Before-and-after access, allowed test, denied test, and cleanup confirmation.

## Interview questions from this lab
- What is the shared responsibility in this lab?
- How did you prove least privilege?
- How did you avoid leftover billable resources?
""",
    "administration": """
## Employer practice addendum

## Analyst interpretation
Record the log or command that proved the service, account, or restore worked.

## Deliberate fault
Introduce one fault, such as a stopped service or a missing restore file. Read the status before changing settings.

## Portfolio deliverable
Change note: what changed, verification, and backout step.

## Interview questions from this lab
- How do you check a failed service?
- When did you last test a restore?
- Why read logs before rebooting?
""",
    "iam": """
## Employer practice addendum

## Analyst interpretation
Record who received which role and how you proved another user did not receive it.

## Deliberate fault
Assign the wrong role, observe the access review finding, then correct it.

## Portfolio deliverable
Access matrix, review note, and disabled unused account evidence.

## Interview questions from this lab
- What is the difference between authentication and authorisation?
- How do you handle a leaver account?
- Why is least privilege reviewed after a mover change?
""",
    "devops": """
## Employer practice addendum

## Analyst interpretation
Record the pipeline stage that failed or passed and the log line that proves it.

## Deliberate fault
Break a test or Dockerfile path, read the Actions log, then restore the pipeline.

## Portfolio deliverable
Repository link, successful run note, and rollback step. No secrets in the workflow.

## Interview questions from this lab
- What does CI check on every push?
- How do you keep secrets out of Git?
- How would you roll back a bad change?
""",
    "linux": """
## Employer practice addendum

## Analyst interpretation
Record the log or command that proves the change. For auth work, check `auth.log` or `journalctl -u ssh`.

## Deliberate fault
Stop a service or use the wrong permission, then diagnose with `systemctl status` or `ls -l` before changing anything else.

## Portfolio deliverable
Commands, expected output, verification, and cleanup note.

## Interview questions from this lab
- How do you investigate a service that will not start?
- Why is `chmod -R 777` a red flag?
- How do you confirm SSH hardening did not lock you out?
""",
    "ict-analyst": """
## Employer practice addendum

## Analyst interpretation
Tie every recommendation to a requirement, process step, or query result.

## Deliberate fault
Use a vague requirement or an unchecked chart total, then correct it with acceptance criteria or a matching SQL count.

## Portfolio deliverable
Brief, evidence, recommendation, risk, and next step.

## Interview questions from this lab
- What makes this requirement testable?
- How did you check the dashboard totals?
- How would Essential Eight and ASD Essentials both appear in a gap note?
""",
}


def append_once(path: Path, marker: str, extra: str) -> None:
    text = path.read_text(encoding="utf-8")
    if marker in text:
        return
    path.write_text(text.rstrip() + "\n" + extra.strip() + "\n", encoding="utf-8")


def main():
    count = 0
    for slug, extra in FUNDAMENTALS.items():
        append_once(ROOT / slug / "fundamentals.md", "## Employer knowledge:", extra)
        count += 1
        for lab in sorted((ROOT / slug).glob("lab-*.md")):
            append_once(lab, "## Employer practice addendum", LAB_APPEND[slug])
            count += 1
    print(f"Upgraded {count} documents")


if __name__ == "__main__":
    main()
