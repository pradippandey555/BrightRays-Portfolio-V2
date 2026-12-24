RECRUITER_QUICK_VIEW = {
    "headline": "90-second proof-of-work for hiring managers",
    "roles": [
        "SOC Analyst (Tier 1)",
        "Junior Network Engineer (CCNA)",
        "Cloud Security",
        "ICT / Cybersecurity Analyst",
    ],
    "location": "Adelaide, SA, Australia",
    "education": "CSU Bachelor of Information Technology, GPA 6.09 / 7.0, 186 credit points, 5 High Distinctions, 8 Distinctions. TAFE NSW Diploma of Information Technology (Networking).",
    "tools": "Splunk SPL, Wazuh, Wireshark, Nmap, Cisco Packet Tracer, Azure/AWS free-tier labs, Python, Linux, Windows event review",
    "honesty": "All projects below are personal labs or university exercises. This site describes study and lab work only.",
}

ROLE_MATRIX = [
    {
        "requirement": "SIEM queries and alert triage",
        "soc": "AWS SOC Lab SPL detections",
        "network": "Traffic and ACL logs",
        "cloud": "CloudTrail / GuardDuty review",
        "analyst": "Ticket notes and evidence",
        "evidence": "https://github.com/pradippandey555/SOC-Lab",
    },
    {
        "requirement": "Windows and Linux log sources",
        "soc": "Cybersecurity path Event ID labs",
        "network": "Device syslog awareness",
        "cloud": "Activity log review",
        "analyst": "Auth and service logs",
        "evidence": "/paths/cybersecurity/fundamentals",
    },
    {
        "requirement": "Phishing and email triage",
        "soc": "Header and SPF/DKIM/DMARC checks",
        "network": "Mail path awareness",
        "cloud": "Mailbox and identity follow-up",
        "analyst": "User-report handling",
        "evidence": "/paths/cybersecurity/lab-4",
    },
    {
        "requirement": "Networking and CCNA troubleshooting",
        "soc": "Ports, DNS, and packet context",
        "network": "VLANs, OSPF, ACLs, NAT",
        "cloud": "VNet / VPC segmentation",
        "analyst": "Layered fault isolation",
        "evidence": "https://github.com/pradippandey555/Network-Security-Project",
    },
    {
        "requirement": "Identity and least privilege",
        "soc": "Account creation and group changes",
        "network": "AAA concepts",
        "cloud": "IAM / RBAC labs",
        "analyst": "Access review notes",
        "evidence": "/paths/iam",
    },
    {
        "requirement": "Cloud logging and segmentation",
        "soc": "Cloud SOC telemetry",
        "network": "NSG / security group rules",
        "cloud": "Azure and AWS labs",
        "analyst": "Control evidence",
        "evidence": "https://github.com/pradippandey555/SOC_LAB1",
    },
    {
        "requirement": "Scripting and documentation",
        "soc": "Query and report writing",
        "network": "Config templates",
        "cloud": "Bash / CloudFormation",
        "analyst": "SQL, Python, write-ups",
        "evidence": "/paths/ict-analyst",
    },
    {
        "requirement": "ASD Essentials, Essential Eight, ATT&CK, NIST CSF 2.0, ISO 27001",
        "soc": "Detection mapping and gap notes",
        "network": "Boundary and identity controls",
        "cloud": "Cloud control mapping",
        "analyst": "Gap assessment write-up",
        "evidence": "/#frameworks",
    },
]

FRAMEWORKS = [
    {
        "name": "ASD Essentials (October 2026)",
        "detail": "ASD published ASD Essentials on 15 October 2026 as the framework that evolves from the Essential Eight. It uses principles, actions, and domains, three priority phases, and effectiveness ratings: not assessed, not effective, partially effective, fully effective. Deployment is not the same as effectiveness.",
    },
    {
        "name": "ACSC Essential Eight",
        "detail": "The Essential Eight remains on ASD guidance during the transition and is still named in PSPF Policy 10 Maturity Level Two for non-corporate Commonwealth entities. Interviewers still ask about the eight strategies and maturity levels 0 to 3.",
    },
    {
        "name": "MITRE ATT&CK",
        "detail": "Used to describe tactics and techniques such as T1110 Brute Force, T1566 Phishing, T1059.001 PowerShell, and T1078 Valid Accounts when writing detections and incident notes.",
    },
    {
        "name": "NIST CSF 2.0",
        "detail": "Six functions: Govern, Identify, Protect, Detect, Respond, Recover. Useful for explaining where a lab control or detection sits.",
    },
    {
        "name": "ISO/IEC 27001",
        "detail": "Information security management system standard. Relevant to ICT analyst and GRC-flavoured work: risk assessment, treatment, and Annex A control evidence.",
    },
]

FLAGSHIP_CASES = [
    {
        "title": "Suspicious authentication investigation",
        "role": "SOC Analyst (Tier 1)",
        "problem": "A lab host shows a burst of failed logons followed by a success from the same source.",
        "method": "Validate the alert, collect account and source context, review 4625 failure codes and Linux auth logs, then correlate a wider time window.",
        "artefact": "SPL or KQL-style search notes, timeline, and escalation handover from the SOC lab and cybersecurity path.",
        "result": "A documented verdict with competing explanations, including a mistyped password versus a guessed password.",
        "href": "https://github.com/pradippandey555/SOC-Lab",
    },
    {
        "title": "Detection rule validation",
        "role": "SOC Analyst (Tier 1)",
        "problem": "A brute-force or encoded PowerShell pattern needs a detection that does not fire on ordinary admin work.",
        "method": "Write the search, run a malicious test, then run a benign look-alike and record whether the rule stays quiet.",
        "artefact": "SPL examples from the AWS SOC Lab and Wazuh/KQL practice notes in the cybersecurity path.",
        "result": "A detection with positive and negative test notes, plus known limitations.",
        "href": "/paths/cybersecurity/lab-5",
    },
    {
        "title": "Cloud IAM least-privilege review",
        "role": "Cloud Security",
        "problem": "A lab identity has broader access than the workload needs.",
        "method": "List current roles, restrict the policy, then prove allowed actions still work and prohibited actions fail.",
        "artefact": "Azure/AWS lab notes, NSG or security-group rules, and activity-log evidence.",
        "result": "A before-and-after access note with verification of both success and denial.",
        "href": "https://github.com/pradippandey555/SOC_LAB1",
    },
    {
        "title": "Segmented campus network build",
        "role": "Junior Network Engineer (CCNA)",
        "problem": "Staff, guest, and server networks need separation, routing, and controlled internet access.",
        "method": "Build VLANs, inter-VLAN routing, OSPF, DHCP, ACLs, and NAT in Packet Tracer, then verify with show commands.",
        "artefact": "Network Security Project configs, command tables, and troubleshooting notes.",
        "result": "Verified connectivity for allowed flows and blocked guest access where the ACL requires it.",
        "href": "https://github.com/pradippandey555/Network-Security-Project",
    },
    {
        "title": "Essential Eight to ASD Essentials gap note",
        "role": "ICT / Cybersecurity Analyst",
        "problem": "A fictional small organisation still reports Essential Eight maturity while ASD Essentials is the 2026 successor framework.",
        "method": "Map the eight strategies to Essentials priority phases, then rate each action by evidence of effectiveness rather than a tool install.",
        "artefact": "Framework notes on this site and the ICT Analyst / cybersecurity path write-ups.",
        "result": "A short gap assessment that keeps Essential Eight language for current contracts and adds ASD Essentials ratings.",
        "href": "/paths/ict-analyst/lab-5",
    },
]
