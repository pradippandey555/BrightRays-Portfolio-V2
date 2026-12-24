from flask import Flask, render_template, request, flash, redirect, url_for, jsonify, send_file
from flask_mail import Mail, Message
from fpdf import FPDF
from werkzeug.middleware.proxy_fix import ProxyFix
import io
import os
import shodan
from dotenv import load_dotenv

from markdown_docs import markdown_to_pdf, pdf_safe, render_markdown
from recruiter_data import FLAGSHIP_CASES, FRAMEWORKS, GRC_ALIGNMENT, RECRUITER_QUICK_VIEW, ROLE_MATRIX
from role_paths_catalog import CURRENTLY_LEARNING, FUTURE_LEARNING, ROLE_PATHS

load_dotenv()

app = Flask(__name__)
# Trust one reverse-proxy hop (Heroku router or Azure App Service) so
# request.scheme, host, and url_for(_external=True) follow X-Forwarded-* headers.
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1, x_prefix=1)
app.secret_key = os.getenv("SECRET_KEY", "default-secret-key-change-me")

app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")
app.config["MAIL_DEFAULT_SENDER"] = os.getenv("MAIL_USERNAME")

mail = Mail(app)

SHODAN_API_KEY = os.getenv("SHODAN_API_KEY")
shodan_api = shodan.Shodan(SHODAN_API_KEY) if SHODAN_API_KEY else None

GRADE_LABELS = {
    "HD": "High Distinction",
    "DI": "Distinction",
    "CR": "Credit",
    "PS": "Pass",
    "SY": "Satisfactory",
    "TCR": "Transfer Credit",
    "IP": "Upcoming",
}

PERSONAL_INFO = {
    "name": "Pradip Pandey",
    "title": "GRC Analyst · SOC Analyst · Cloud Security · Cybersecurity Analyst",
    "tagline": "Bachelor of Information Technology student targeting GRC, SOC, cloud security, and analyst roles.",
    "summary": (
        "I am a Bachelor of Information Technology student at Charles Sturt University "
        "with a Diploma of Information Technology (Networking) from TAFE NSW. My current academic record "
        "shows a GPA of 6.09 / 7.0 and 186 accumulated credit points, including High Distinctions in "
        "IT Project, Project Preparation, Building Resilience for the Workplace, Programming in Java 1, "
        "and Introduction to the Web, and Distinctions in Ethical Hacking, Ethics and Professional Practice, "
        "Cyber Security, Network Security, Cyber Security Management, Computer Systems, ICT Project Management, "
        "and Programming Principles. Coursework is nearly complete, with IT Work Placement remaining in 2027. "
        "I build hands-on labs in governance, risk and compliance, SIEM detection, AWS and Azure security, "
        "network defence, and incident investigation, and I am seeking GRC Analyst, SOC Analyst, Cloud Security, "
        "and Cybersecurity/IT Analyst opportunities in Adelaide and remotely."
    ),
    "email": "pradippandey555@gmail.com",
    "github": "pradippandey555",
    "linkedin": "pradip-pandey-317997195",
    "location": "Adelaide, SA, Australia",
    "photo": "images/pradip-headshot.png",
    "banner": "images/pradip-banner.jpg",
}

SKILLS_DATA = [
    {
        "id": "soc",
        "category": "SOC Operations & Detection",
        "icon": "fa-shield-halved",
        "summary": "Alert triage, log review, and investigation workflows from SOC labs and security coursework.",
        "items": [
            {"name": "SIEM monitoring with Splunk", "source": "AWS SOC Lab"},
            {"name": "SPL detections for SQLi, brute force, and reverse shells", "source": "AWS SOC Lab"},
            {"name": "Alert triage, ticketing notes, and incident reporting", "source": "Cyber-HandsOnLab Module 7"},
            {"name": "Network traffic analysis with Wireshark", "source": "Network Forensics ITC271 · Wireshark course"},
            {"name": "Network forensics and packet investigation", "source": "ITC271 Network Forensics"},
            {"name": "Phishing triage and email-header analysis", "source": "Cyber-HandsOnLab Module 6"},
            {"name": "Incident response lifecycle and reporting", "source": "ITC240 Cyber Security Management · IR capstone labs"},
        ],
    },
    {
        "id": "cloud",
        "category": "Cloud & Infrastructure",
        "icon": "fa-cloud",
        "summary": "Azure and AWS lab environments with identity, logging, and least-privilege controls.",
        "items": [
            {"name": "Azure VNets, subnets, and Network Security Groups", "source": "Cloud Infrastructure Lab"},
            {"name": "AWS VPC, EC2, IAM, and security groups", "source": "SOC_LAB1 · AWS SOC Lab"},
            {"name": "CloudTrail, GuardDuty, and Security Hub visibility", "source": "SOC_LAB1"},
            {"name": "CloudFormation and Bash deployment automation", "source": "SOC_LAB1"},
            {"name": "IAM least privilege and cloud monitoring", "source": "Cyber-HandsOnLab Module 11"},
            {"name": "DevSecOps foundations", "source": "ITC274 Development, Security & Operations"},
            {"name": "This portfolio deployed on Azure App Service", "source": "BrightRays Portfolio"},
        ],
    },
    {
        "id": "network",
        "category": "Networking & Systems",
        "icon": "fa-network-wired",
        "summary": "Cisco networking, Windows and Linux administration, and layered network defence.",
        "items": [
            {"name": "VLANs, inter-VLAN routing, OSPF, and ACLs", "source": "TAFE NSW Diploma · Network Security Project"},
            {"name": "Port security, NAT, and network segmentation", "source": "Network Security Project · Cisco lab"},
            {"name": "Windows Server AD, DNS, DHCP, and Group Policy", "source": "Windows AD lab"},
            {"name": "Linux server hardening, SSH, UFW, and Fail2Ban", "source": "Linux hardening lab"},
            {"name": "Computer systems and operating-system fundamentals", "source": "ITC161 Computer Systems"},
            {"name": "Network security controls and defensive design", "source": "ITC292 Network Security"},
        ],
    },
    {
        "id": "scripting",
        "category": "Scripting & Analysis",
        "icon": "fa-code",
        "summary": "Programming, web, and analysis skills used to automate checks and document findings.",
        "items": [
            {"name": "Java programming", "source": "ITC206 Programming in Java 1 · High Distinction"},
            {"name": "Programming principles and problem solving", "source": "ITC106 Programming Principles · Distinction"},
            {"name": "HTML, CSS, and web fundamentals", "source": "ITC293 Introduction to the Web · High Distinction"},
            {"name": "Python, Flask, and Bash automation", "source": "Portfolio · SOC_LAB1 scripts"},
            {"name": "Systems analysis and design documentation", "source": "ITC211 Systems Analysis and Design"},
            {"name": "Database fundamentals", "source": "ITC114 Intro to Database Systems · Transfer Credit"},
            {"name": "Nmap reconnaissance and service enumeration", "source": "Nmap course · Ethical Hacking labs"},
        ],
    },
]

CERTIFICATES = [
    {
        "id": 1,
        "title": "Network Analysis Using Wireshark 3",
        "issuer": "Mind Luster · Course certificate",
        "src": "Wireshark 3.jpg",
        "description": "Packet capture, filtering, and traffic analysis.",
        "date": "2025-08-08",
    },
    {
        "id": 2,
        "title": "Kali Linux Wireless Penetration",
        "issuer": "Mind Luster · Course certificate",
        "src": "Kali Wireless Pen Test.jpg",
        "description": "Wireless auditing practice in an authorised lab context.",
        "date": "2025-08-09",
    },
    {
        "id": 3,
        "title": "Cyber Security Fundamentals",
        "issuer": "Mind Luster · Course certificate",
        "src": "Cyber.jpg",
        "description": "Core security concepts, risk, and defensive controls.",
        "date": "2025-07-22",
    },
    {
        "id": 4,
        "title": "Metasploit Penetration Testing Recipes",
        "issuer": "Mind Luster · Course certificate",
        "src": "Metasploit Testing Recipes.jpg",
        "description": "Lab-based vulnerability assessment and exploitation workflow.",
        "date": "2025-08-10",
    },
    {
        "id": 5,
        "title": "Outlook Essentials for Beginners",
        "issuer": "Mind Luster · Course certificate",
        "src": "Outlook.jpg",
        "description": "Email, calendar, and workplace productivity tools.",
        "date": "2025-07-20",
    },
    {
        "id": 6,
        "title": "Network Scanning with Nmap",
        "issuer": "Mind Luster · Course certificate",
        "src": "Network Scanning With NMAP.jpg",
        "description": "Host discovery, port scanning, and service enumeration.",
        "date": "2025-08-10",
    },
    {
        "id": 7,
        "title": "CompTIA Network Certification Exam Prep",
        "issuer": "Mind Luster · Course certificate",
        "src": "Comptia Network Certification Exam Essentials.jpg",
        "description": "Networking exam-prep coursework. This is a course certificate, not a CompTIA certification.",
        "date": "2025-08-10",
    },
]

SECURITY_SUBJECTS = {"ITC358", "ITC292", "ITC240", "ITC271", "ITC274", "ITC398"}

SUBJECTS = [
    {"code": "ITC308", "name": "IT Project", "grade": "HD", "points": 8, "session": "202660"},
    {"code": "ITC306", "name": "Project Preparation", "grade": "HD", "points": 8, "session": "202630"},
    {"code": "EMP100", "name": "Building Resilience for the Workplace", "grade": "HD", "points": 2, "session": "202630"},
    {"code": "ITC206", "name": "Programming in Java 1", "grade": "HD", "points": 8, "session": "202460"},
    {"code": "ITC293", "name": "Introduction to the Web", "grade": "HD", "points": 8, "session": "202430"},
    {"code": "ITC398", "name": "Ethical Hacking", "grade": "DI", "points": 8, "session": "202630"},
    {"code": "ITC331", "name": "Ethics and Professional Practice", "grade": "DI", "points": 8, "session": "202630"},
    {"code": "ITC358", "name": "Cyber Security", "grade": "DI", "points": 8, "session": "202460"},
    {"code": "ITC292", "name": "Network Security", "grade": "DI", "points": 8, "session": "202530"},
    {"code": "ITC240", "name": "Cyber Security Management", "grade": "DI", "points": 8, "session": "202560"},
    {"code": "ITC161", "name": "Computer Systems", "grade": "DI", "points": 8, "session": "202530"},
    {"code": "ITC218", "name": "ICT Project Management", "grade": "DI", "points": 8, "session": "202560"},
    {"code": "ITC106", "name": "Programming Principles", "grade": "DI", "points": 8, "session": "202430"},
    {"code": "ITC211", "name": "Systems Analysis and Design", "grade": "CR", "points": 8, "session": "202460"},
    {"code": "ITC290", "name": "Personal Portfolio", "grade": "SY", "points": 2, "session": "202630"},
    {"code": "ITC271", "name": "Network Forensics", "grade": "SY", "points": 2, "session": "202574"},
    {"code": "ITC274", "name": "Development, Security & Operations", "grade": "SY", "points": 2, "session": "202574"},
    {"code": "EMP101", "name": "Build Emotional Intelligence", "grade": "SY", "points": 2, "session": "202460"},
    {"code": "IKC101", "name": "First Nations: Knowledge of Country", "grade": "PS", "points": 8, "session": "202490"},
    {"code": "ITC212", "name": "Internet Technologies", "grade": "TCR", "points": 8, "session": "202430"},
    {"code": "ITC114", "name": "Intro to Database Systems", "grade": "TCR", "points": 8, "session": "202430"},
    {"code": "ITC105", "name": "Communication & Information Management", "grade": "TCR", "points": 8, "session": "202430"},
    {"code": "ITC05C", "name": "Unspecified Information Technology subjects", "grade": "TCR", "points": 40, "session": "202430"},
    {"code": "ITC396", "name": "IT Work Placement", "grade": "IP", "points": 6, "session": "202760"},
]

for subject in SUBJECTS:
    filters = []
    if subject["grade"] in {"HD", "DI"}:
        filters.append("highlight")
    if subject["code"] in SECURITY_SUBJECTS:
        filters.append("security")
    if subject["grade"] == "IP":
        filters.append("current")
    subject["filters"] = filters

EDUCATION = [
    {
        "degree": "Bachelor of Information Technology",
        "institution": "Charles Sturt University",
        "year": "Active student · Coursework nearly complete",
        "code": "2423IT",
        "details": (
            "GPA 6.09 / 7.0 with 186 accumulated credit points. The record includes 5 High Distinctions "
            "and 8 Distinctions, including IT Project, Project Preparation, Ethical Hacking, and Ethics "
            "and Professional Practice. ITC396 IT Work Placement (6 points, session 202760, online) "
            "remains for 2027. Transfer credit was granted from the TAFE NSW Diploma of Information "
            "Technology (Networking)."
        ),
        "tags": ["GPA 6.09 / 7.0", "186 credit points", "5 HD · 8 DI", "ITC396 remaining"],
    },
    {
        "degree": "Diploma of Information Technology (Networking)",
        "institution": "TAFE NSW",
        "year": "2022",
        "code": "",
        "details": (
            "Networking diploma covering server and network infrastructure. This qualification granted "
            "transfer credit into the CSU Bachelor of Information Technology, including Internet Technologies, "
            "Intro to Database Systems, Communication & Information Management, and related IT subjects."
        ),
        "tags": ["Networking", "Server infrastructure", "Transfer credit to CSU"],
    },
]

PROJECTS = [
    {
        "id": 1,
        "title": "AWS SOC Lab with Splunk",
        "role": "SOC Analyst Lab",
        "category": "SOC Operations",
        "filters": ["soc", "cloud"],
        "featured": True,
        "description": (
            "Designed an AWS-hosted SOC lab with Splunk Enterprise monitoring Docker targets. "
            "Simulated SQL injection, FTP brute force, and reverse-shell activity, then wrote SPL "
            "detections and high-severity alerts from the resulting logs."
        ),
        "tech": ["AWS EC2", "Splunk", "Docker", "SPL", "Kali Linux"],
        "icon": "fa-chart-line",
        "github_url": "https://github.com/pradippandey555/SOC-Lab",
        "guide_file": "",
    },
    {
        "id": 2,
        "title": "AWS Cloud Security SOC Lab",
        "role": "Cloud Security",
        "category": "Cloud Security",
        "filters": ["soc", "cloud"],
        "featured": True,
        "description": (
            "Built a segmented AWS environment with public and private subnets, IAM roles, CloudTrail, "
            "GuardDuty, Security Hub, CloudFormation, and Bash automation. The lab pairs cloud telemetry "
            "with workload visibility for SOC-style investigation."
        ),
        "tech": ["AWS VPC", "CloudTrail", "GuardDuty", "CloudFormation", "IAM"],
        "icon": "fa-cloud",
        "github_url": "https://github.com/pradippandey555/SOC_LAB1",
        "guide_file": "",
    },
    {
        "id": 3,
        "title": "16-Module Cyber Hands-On Lab",
        "role": "Security Training Path",
        "category": "SOC Operations",
        "filters": ["soc", "cloud", "network"],
        "featured": True,
        "description": (
            "Authored a 16-module cybersecurity lab course covering reconnaissance, Linux hardening, "
            "scanning, traffic analysis, Active Directory, phishing triage, SOC monitoring, cloud IAM, "
            "Essential Eight mapping, threat intelligence, and an incident-response capstone."
        ),
        "tech": ["SOC workflows", "SIEM", "Cloud IAM", "IR reporting", "Essential Eight"],
        "icon": "fa-book-open",
        "github_url": "https://github.com/pradippandey555/Cyber-HandsOnLab",
        "guide_file": "",
    },
    {
        "id": 4,
        "title": "Network Security Project",
        "role": "Network Defence",
        "category": "Networking",
        "filters": ["network"],
        "featured": True,
        "description": (
            "Documented an enterprise network-security build covering VLANs, OSPF, EIGRP, ACLs, NAT, "
            "firewalling, VPN concepts, IDS/IPS, and segmentation. Includes configuration templates "
            "and Python/Bash helper scripts."
        ),
        "tech": ["Cisco", "VLANs", "OSPF", "ACLs", "Segmentation"],
        "icon": "fa-network-wired",
        "github_url": "https://github.com/pradippandey555/Network-Security-Project",
        "guide_file": "",
    },
    {
        "id": 5,
        "title": "Ethical Hacking University Lab",
        "role": "Offensive Security Lab",
        "category": "Ethical Hacking",
        "filters": ["hacking", "soc"],
        "featured": True,
        "description": (
            "University ethical-hacking lab covering isolated reconnaissance, web application testing, "
            "password auditing, vulnerability assessment, cloud misconfiguration review, and incident "
            "response. All exercises are scoped to authorised lab environments."
        ),
        "tech": ["Nmap", "OWASP", "Kali Linux", "Vulnerability Assessment"],
        "icon": "fa-user-secret",
        "github_url": "https://github.com/pradippandey555/Ethical-Hacking-Uni-Project---Hands-on-Lab",
        "guide_file": "",
    },
    {
        "id": 6,
        "title": "CyberTutor Threat Agent",
        "role": "Security Automation",
        "category": "Analysis",
        "filters": ["soc", "scripting"],
        "featured": True,
        "description": (
            "Local cybersecurity assistant that queries threat-intelligence sources such as NVD, "
            "MITRE ATT&CK, and Shodan, then returns structured terminal output. Session queries are logged "
            "for review."
        ),
        "tech": ["Python", "Shodan", "NVD", "MITRE ATT&CK", "Ollama"],
        "icon": "fa-terminal",
        "github_url": "https://github.com/pradippandey555/CYB_Tutor_Agent",
        "guide_file": "",
    },
    {
        "id": 7,
        "title": "Cloud Infrastructure Lab (Azure/AWS)",
        "role": "Cloud Engineer",
        "category": "Cloud Security",
        "filters": ["cloud"],
        "featured": False,
        "description": (
            "Deployed a hybrid-style cloud lab with Azure VNets and AWS VPC concepts, Network Security "
            "Groups, IAM least privilege, and load-balanced web servers. Includes a downloadable lab manual."
        ),
        "tech": ["Azure", "AWS", "VNET/VPC", "NSG", "IAM"],
        "icon": "fa-cloud",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/02_Cloud_Lab",
        "guide_file": "2.md",
    },
    {
        "id": 8,
        "title": "Hydra & Metasploitable Penetration Test",
        "role": "Lab Assessment",
        "category": "Ethical Hacking",
        "filters": ["hacking", "soc"],
        "featured": False,
        "description": (
            "Isolated lab assessment of weak SSH credentials on Metasploitable 2 using Hydra, followed "
            "by defensive recommendations including key-based SSH and Fail2Ban. Includes a downloadable lab manual."
        ),
        "tech": ["Hydra", "Metasploitable 2", "Nmap", "Fail2Ban"],
        "icon": "fa-key",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/01_Hydra_PenTest",
        "guide_file": "1.md",
    },
    {
        "id": 9,
        "title": "Digital Forensics Investigation",
        "role": "Forensic Analyst Lab",
        "category": "SOC Operations",
        "filters": ["soc"],
        "featured": False,
        "description": (
            "Forensic lab using FTK Imager and Autopsy to image media, recover deleted artefacts, "
            "and document chain of custody. Aligns with investigation and evidence-handling practice."
        ),
        "tech": ["Autopsy", "FTK Imager", "Hashing", "Chain of Custody"],
        "icon": "fa-magnifying-glass",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/04_Digital_Forensics",
        "guide_file": "4.md",
    },
    {
        "id": 10,
        "title": "Enterprise Switching & Routing",
        "role": "Network Engineer Lab",
        "category": "Networking",
        "filters": ["network"],
        "featured": False,
        "description": (
            "Cisco lab covering VLANs, inter-VLAN routing, OSPF, and Layer 2 protections such as "
            "port security. Built from TAFE networking foundations and documented as a lab manual."
        ),
        "tech": ["Cisco IOS", "OSPF", "VLANs", "Port Security"],
        "icon": "fa-sitemap",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/03_Cisco_Network",
        "guide_file": "3.md",
    },
    {
        "id": 11,
        "title": "Linux Server Hardening",
        "role": "SysAdmin Lab",
        "category": "Networking",
        "filters": ["network", "soc"],
        "featured": False,
        "description": (
            "Ubuntu server hardening lab covering least privilege, SSH configuration, UFW, and Fail2Ban "
            "to reduce brute-force exposure and support later log review."
        ),
        "tech": ["Ubuntu", "SSH", "UFW", "Fail2Ban"],
        "icon": "fa-server",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/05_Linux_Hardening",
        "guide_file": "5.md",
    },
    {
        "id": 12,
        "title": "Windows Server AD & Group Policy",
        "role": "Systems Admin Lab",
        "category": "Networking",
        "filters": ["network"],
        "featured": False,
        "description": (
            "Windows Server domain lab covering Active Directory, DNS, DHCP, and Group Policy for "
            "password and device controls. Useful background for identity-focused SOC investigations."
        ),
        "tech": ["Active Directory", "Group Policy", "DNS", "DHCP"],
        "icon": "fa-windows",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/06_Windows_AD",
        "guide_file": "6.md",
    },
    {
        "id": 13,
        "title": "IT Project Management Simulation",
        "role": "Project Coordination",
        "category": "Analysis",
        "filters": ["scripting"],
        "featured": False,
        "description": (
            "Simulated cloud-migration project with charter, WBS, risk tracking, and stakeholder "
            "communication. Complements Distinction-level ICT Project Management coursework."
        ),
        "tech": ["WBS", "Risk Register", "Cloud Migration", "Stakeholder Comms"],
        "icon": "fa-diagram-project",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/07_Project_Management",
        "guide_file": "7.md",
    },
    {
        "id": 14,
        "title": "Help Desk & Support Lab",
        "role": "IT Analyst Lab",
        "category": "Analysis",
        "filters": ["scripting"],
        "featured": False,
        "description": (
            "L1/L2 support simulation covering ticket intake, troubleshooting, SLA handling, and "
            "knowledge-base notes. Relevant to IT Analyst and operations-support pathways."
        ),
        "tech": ["Ticketing", "Troubleshooting", "SLA", "Knowledge Base"],
        "icon": "fa-headset",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio/tree/main/08_Help_Desk",
        "guide_file": "8.md",
    },
    {
        "id": 15,
        "title": "IT Projects Portfolio Repository",
        "role": "Lab Archive",
        "category": "Analysis",
        "filters": ["soc", "cloud", "network", "hacking"],
        "featured": False,
        "description": (
            "Public archive of the eight documented labs used on this site, including penetration testing, "
            "cloud, Cisco networking, forensics, Linux hardening, Active Directory, project management, "
            "and help-desk practice."
        ),
        "tech": ["Lab manuals", "GitHub", "Documentation"],
        "icon": "fa-folder-open",
        "github_url": "https://github.com/pradippandey555/IT-Projects-Portfolio",
        "guide_file": "",
    },
]


def pdf_safe(text):
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u00a0": " ",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return text.encode("latin-1", errors="replace").decode("latin-1")


def academic_highlights():
    graded = [s for s in SUBJECTS if s["grade"] in {"HD", "DI", "CR"}]
    return {
        "gpa": "6.09 / 7.0",
        "credit_points": 186,
        "hd_count": sum(1 for s in SUBJECTS if s["grade"] == "HD"),
        "distinction_count": sum(1 for s in SUBJECTS if s["grade"] == "DI"),
        "graded_subjects": graded,
    }


def template_context(**extra):
    context = {
        "personal_info": PERSONAL_INFO,
        "skills": SKILLS_DATA,
        "projects": PROJECTS,
        "featured_projects": [p for p in PROJECTS if p.get("featured")],
        "certificates": CERTIFICATES,
        "education": EDUCATION,
        "subjects": SUBJECTS,
        "grade_labels": GRADE_LABELS,
        "highlights": academic_highlights(),
        "shodan_enabled": bool(shodan_api),
        "role_paths": ROLE_PATHS,
        "currently_learning": CURRENTLY_LEARNING,
        "future_learning": FUTURE_LEARNING,
        "recruiter": RECRUITER_QUICK_VIEW,
        "role_matrix": ROLE_MATRIX,
        "grc_alignment": GRC_ALIGNMENT,
        "frameworks": FRAMEWORKS,
        "flagship_cases": FLAGSHIP_CASES,
    }
    context.update(extra)
    return context


@app.route("/favicon.ico")
def favicon():
    return send_file(os.path.join(app.root_path, "static", "favicon.svg"), mimetype="image/svg+xml")


@app.route("/")
def home():
    return render_template("home.html", **template_context(title="Pradip Pandey · SOC, Cloud & Analyst Portfolio"))


@app.route("/annapurna")
def annapurna():
    return render_template("annapurna.html", **template_context(title="Annapurna Aspirations · Community Support"))


@app.route("/projects")
def projects():
    return render_template("projects.html", **template_context(title="Projects & Labs · Pradip Pandey"))


def strip_first_heading(html_content):
    start = html_content.find("<h1>")
    end = html_content.find("</h1>")
    if start == 0 and end != -1:
        return html_content[end + 5 :].lstrip()
    return html_content


def get_role_path(slug):
    return next((path for path in ROLE_PATHS if path["slug"] == slug), None)


def role_doc_file(slug, doc_id):
    if not get_role_path(slug):
        return None
    if doc_id == "fundamentals":
        filename = "fundamentals.md"
    elif doc_id.startswith("lab-") and doc_id.split("-", 1)[1].isdigit():
        filename = f"{doc_id}.md"
    else:
        return None
    path = os.path.join(app.root_path, "role_paths", slug, filename)
    return path if os.path.isfile(path) else None


def load_role_doc(slug, doc_id):
    path = role_doc_file(slug, doc_id)
    if not path:
        return None
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def path_documents(slug):
    fundamentals_title = (
        "GRC Fundamentals: Learning by Doing"
        if slug == "grc"
        else "Learning by Doing: Beginner to Advanced"
    )
    docs = [{
        "id": "fundamentals",
        "title": fundamentals_title,
        "kind": "Fundamentals",
        "level": "Beginner to Advanced",
    }]
    lab_dir = os.path.join(app.root_path, "role_paths", slug)
    lab_files = []
    if os.path.isdir(lab_dir):
        for name in os.listdir(lab_dir):
            if name.startswith("lab-") and name.endswith(".md"):
                try:
                    lab_files.append(int(name[4:-3]))
                except ValueError:
                    continue
    default_levels = {
        1: "Beginner",
        2: "Beginner",
        3: "Intermediate",
        4: "Intermediate",
        5: "Advanced",
        6: "Advanced",
        7: "Advanced",
        8: "Capstone",
    }
    for index in sorted(lab_files):
        markdown = load_role_doc(slug, f"lab-{index}") or ""
        title = f"Lab {index}"
        level = default_levels.get(index, "Lab")
        for line in markdown.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
            elif line.startswith("Level:"):
                level = line.split(":", 1)[1].strip()
        docs.append({
            "id": f"lab-{index}",
            "title": title,
            "kind": "Hands-on lab",
            "level": level,
        })
    return docs


@app.route("/paths")
def paths_hub():
    return render_template("paths.html", **template_context(title="Job Role Paths · Pradip Pandey"))


@app.route("/paths/<slug>")
def path_detail(slug):
    path = get_role_path(slug)
    if not path:
        return "Role path not found", 404
    return render_template(
        "path_detail.html",
        **template_context(
            title=f"{path['title']} Path · Pradip Pandey",
            path=path,
            documents=path_documents(slug),
        ),
    )


@app.route("/paths/<slug>/<doc_id>")
def path_reader(slug, doc_id):
    path = get_role_path(slug)
    markdown = load_role_doc(slug, doc_id)
    if not path or markdown is None:
        return "Document not found", 404
    documents = path_documents(slug)
    current = next((item for item in documents if item["id"] == doc_id), None)
    return render_template(
        "reader.html",
        **template_context(
            title=f"{current['title'] if current else doc_id} · {path['title']}",
            path=path,
            documents=documents,
            current=current,
            doc_id=doc_id,
            html_content=strip_first_heading(render_markdown(markdown)),
        ),
    )


@app.route("/paths/<slug>/<doc_id>/pdf")
def path_pdf(slug, doc_id):
    path = get_role_path(slug)
    markdown = load_role_doc(slug, doc_id)
    if not path or markdown is None:
        return "Document not found", 404
    title = f"{path['title']} - {doc_id}"
    for line in markdown.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    pdf_buffer = markdown_to_pdf(title, markdown)
    filename = f"{slug}_{doc_id}.pdf"
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=filename,
        mimetype="application/pdf",
    )


@app.route("/project/<int:project_id>/pdf")
def generate_pdf(project_id):
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    if not project:
        return "Project not found", 404
    if not project.get("guide_file"):
        return "Lab manual not available for this project", 404

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.set_font("Arial", "B", 24)
    pdf.cell(0, 40, txt="", ln=True)
    pdf.cell(0, 10, txt="Project Lab Manual", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", "B", 18)
    pdf.set_text_color(15, 118, 110)
    pdf.multi_cell(0, 10, txt=pdf_safe(project["title"]), align="C")
    pdf.set_text_color(0, 0, 0)

    pdf.ln(20)
    pdf.set_font("Arial", size=14)
    pdf.cell(0, 10, pdf_safe(f"Role: {project['role']}"), ln=True, align="C")
    pdf.cell(0, 10, pdf_safe(f"Category: {project['category']}"), ln=True, align="C")

    pdf.ln(40)
    pdf.set_font("Arial", "I", 12)
    pdf.cell(0, 10, "Generated by Pradip Pandey Portfolio", ln=True, align="C")
    pdf.add_page()

    guide_path = os.path.join(app.root_path, "lab_guides", project.get("guide_file", ""))
    if os.path.exists(guide_path):
        with open(guide_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            line = pdf_safe(line.strip())

            if line.startswith("# "):
                pdf.ln(5)
                pdf.set_font("Arial", "B", 16)
                pdf.set_text_color(15, 118, 110)
                pdf.cell(0, 10, line.replace("# ", ""), ln=True)
                pdf.set_text_color(0, 0, 0)
            elif line.startswith("## "):
                pdf.ln(4)
                pdf.set_font("Arial", "B", 14)
                pdf.cell(0, 10, line.replace("## ", ""), ln=True)
            elif line.startswith("### "):
                pdf.ln(2)
                pdf.set_font("Arial", "B", 12)
                pdf.cell(0, 10, line.replace("### ", ""), ln=True)
            elif line.startswith("* ") or line.startswith("- "):
                pdf.set_font("Arial", size=11)
                pdf.set_x(15)
                pdf.multi_cell(0, 6, chr(149) + " " + line[2:])
            elif line.startswith("`") or line.startswith("    "):
                pdf.set_font("Courier", size=10)
                pdf.set_fill_color(240, 240, 240)
                pdf.multi_cell(0, 5, line.replace("`", ""), fill=True)
            else:
                if line:
                    pdf.set_font("Arial", size=11)
                    pdf.multi_cell(0, 6, line)
                    pdf.ln(1)
    else:
        pdf.set_font("Arial", size=12)
        pdf.cell(0, 10, "Detailed Lab Guide content not found.", ln=True)

    pdf.set_y(-15)
    pdf.set_font("Arial", "I", 8)
    pdf.cell(0, 10, f"Page {pdf.page_no()}", align="C")

    pdf_buffer = io.BytesIO()
    pdf_output = pdf.output(dest="S").encode("latin-1", errors="replace")
    pdf_buffer.write(pdf_output)
    pdf_buffer.seek(0)

    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name=f"{pdf_safe(project['title']).replace(' ', '_')}_Lab_Manual.pdf",
        mimetype="application/pdf",
    )


@app.route("/submit-help-request", methods=["POST"])
def submit_help_request():
    if request.method == "POST":
        name = request.form.get("name")
        arrival_date = request.form.get("arrival_date")
        contact_info = request.form.get("contact_info")
        message = request.form.get("message")

        try:
            msg = Message(
                f"New Help Request from {name}",
                recipients=["annapurnaaspirations@gmail.com"],
            )
            msg.body = f"""
            Name: {name}
            Arrival Date: {arrival_date}
            Contact Info: {contact_info}
            Message: {message}
            """
            mail.send(msg)
            flash("Your request has been sent successfully!", "success")
        except Exception as e:
            print(f"Error sending email: {e}")
            flash("There was an error sending your request. Please try again later.", "error")

        return redirect(url_for("annapurna"))
    return redirect(url_for("annapurna"))


def _terminal_help():
    shodan_line = (
        "shodan <ip>     Look up host exposure via Shodan"
        if shodan_api
        else "shodan <ip>     Unavailable until SHODAN_API_KEY is configured"
    )
    return (
        "Available commands:\n"
        "  help            Show this list\n"
        "  status          Show terminal and API status\n"
        "  about           Candidate summary\n"
        "  skills          Role-aligned capability groups\n"
        "  education       Academic snapshot\n"
        "  projects        Featured labs and repositories\n"
        "  contact         Recruiter contact details\n"
        f"  {shodan_line}"
    )


@app.route("/api/terminal", methods=["POST"])
def handle_terminal_command():
    data = request.get_json(silent=True) or {}
    user_command = (data.get("command") or "").strip()

    if not user_command:
        return jsonify({"response": "Error: No command provided."}), 400

    command = user_command.lower()

    if command in {"help", "?"}:
        return jsonify({"response": _terminal_help()})

    if command in {"status", "check_cyberagent_status"}:
        shodan_state = "READY" if shodan_api else "UNAVAILABLE (optional SHODAN_API_KEY not set)"
        return jsonify({
            "response": (
                "SYSTEM STATUS: ONLINE\n"
                f"Shodan API: {shodan_state}\n"
                "Local analyst commands: help, about, skills, education, projects, contact"
            )
        })

    if command == "about":
        return jsonify({"response": PERSONAL_INFO["summary"]})

    if command == "skills":
        lines = []
        for group in SKILLS_DATA:
            lines.append(f"[{group['category']}]")
            for item in group["items"]:
                lines.append(f" - {item['name']}")
            lines.append("")
        return jsonify({"response": "\n".join(lines).strip()})

    if command == "education":
        return jsonify({
            "response": (
                "Charles Sturt University — Bachelor of Information Technology (2423IT)\n"
                "GPA 6.09 / 7.0 · 186 credit points · Active student\n"
                "Coursework nearly complete · ITC396 IT Work Placement remaining in 2027\n"
                "TAFE NSW — Diploma of Information Technology (Networking), 2022\n"
                "Type the Education section on the site for subject-level grades."
            )
        })

    if command == "projects":
        lines = [f"- {p['title']}: {p['github_url']}" for p in PROJECTS if p.get("featured")]
        return jsonify({"response": "Featured labs:\n" + "\n".join(lines)})

    if command == "contact":
        return jsonify({
            "response": (
                f"Email: {PERSONAL_INFO['email']}\n"
                f"Location: {PERSONAL_INFO['location']}\n"
                f"GitHub: https://github.com/{PERSONAL_INFO['github']}\n"
                f"LinkedIn: https://www.linkedin.com/in/{PERSONAL_INFO['linkedin']}"
            )
        })

    if command.startswith("shodan "):
        if not shodan_api:
            return jsonify({
                "response": (
                    "[INFO] Shodan lookup is unavailable because SHODAN_API_KEY is not configured. "
                    "Local commands still work. Type help."
                )
            })

        ip_to_scan = user_command[7:].strip()
        if not ip_to_scan:
            return jsonify({"response": "[ERROR] Provide an IP address, for example: shodan 1.1.1.1"})

        try:
            host = shodan_api.host(ip_to_scan)
            response_text = f"[INFO] Target IP: {ip_to_scan}\n"
            response_text += f"[ORG] {host.get('org', 'Unknown')}\n"
            response_text += f"[OS] {host.get('os', 'Unknown')}\n"
            ports = host.get("ports", [])
            response_text += f"[PORTS] {', '.join(str(p) for p in ports)}\n\n"
            vulns = host.get("vulns", [])
            if vulns:
                response_text += f"[WARNING] {len(vulns)} CVEs detected.\n"
                for vuln in vulns[:5]:
                    response_text += f" - {vuln}\n"
            else:
                response_text += "[RESULT] No known CVEs detected by Shodan.\n"
            return jsonify({"response": response_text})
        except shodan.APIError as e:
            return jsonify({"response": f"[ERROR] Shodan API Error: {str(e)}"})
        except Exception:
            return jsonify({"response": "[ERROR] Shodan lookup failed. Try again later or type help."})

    return jsonify({
        "response": "[INFO] Unknown command. Type help for available analyst commands."
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
