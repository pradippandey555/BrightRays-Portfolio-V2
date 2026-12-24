#!/usr/bin/env python3
"""Rewrite every fundamentals guide and lab into a beginner, zero-guesswork document."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "role_paths"

PATH_META = {
    "ccna": {
        "title": "CCNA Networking",
        "role": "junior network engineer or SOC analyst who must read packets and device configs",
        "day": "A junior network engineer checks interface status, confirms VLANs, traces a failed ping, and writes a short change note. A SOC analyst uses the same skills to decide whether traffic belongs on a given VLAN.",
        "analogy": "Think of a network as a city. IP addresses are street addresses, switches are local intersections, routers are highways between suburbs, and ACLs are locked gates.",
        "tools": [
            ("Cisco Packet Tracer", "https://www.netacad.com", "Free student simulator for Cisco routers and switches."),
            ("Wireshark", "https://www.wireshark.org/download.html", "Optional free packet viewer."),
        ],
        "commands": [
            ("enable", "Enter privileged EXEC mode on a Cisco device."),
            ("show ip interface brief", "List interfaces and IP addresses."),
            ("show vlan brief", "List VLANs and access ports."),
            ("ping 192.168.10.11", "Test reachability to another host."),
        ],
        "glossary": [
            ("IP address", "A numeric label for a host, such as 192.168.10.10."),
            ("Subnet mask", "The value that tells a host which part of the address is the network."),
            ("Default gateway", "The router address a host uses to leave its local network."),
            ("Switch", "A Layer 2 device that forwards frames using MAC addresses."),
            ("Router", "A Layer 3 device that forwards packets between networks."),
            ("VLAN", "A logical separation of switch ports into isolated broadcast domains."),
            ("Trunk", "A link that carries more than one VLAN, usually with 802.1Q tags."),
            ("ACL", "An access control list that permits or denies traffic."),
            ("OSPF", "A routing protocol that lets routers learn remote networks."),
            ("NAT", "Network Address Translation, often used to share one public address."),
            ("DHCP", "A service that automatically assigns IP settings to hosts."),
            ("Packet Tracer", "Cisco's free simulator used in every lab on this path."),
        ],
        "pitfalls": [
            "Using the wrong cable type or connecting the wrong interfaces.",
            "Giving two PCs addresses from different subnets and expecting a local ping to work.",
            "Forgetting the default gateway when traffic must leave the VLAN.",
            "Leaving a switch port in VLAN 1 after creating STAFF and GUEST VLANs.",
            "Moving to OSPF before VLAN and inter-VLAN labs verify cleanly.",
        ],
        "interview": [
            ("What is the difference between a switch and a router?", "A switch forwards frames inside a LAN using MAC addresses. A router forwards packets between networks using IP addresses."),
            ("What does a /24 mask mean?", "255.255.255.0. The first 24 bits are the network, and the last 8 bits are host addresses."),
            ("Why use VLANs?", "They separate broadcast domains so staff and guest traffic do not share the same Layer 2 network."),
            ("What is a default gateway?", "The router interface address a host uses to reach destinations outside its local subnet."),
            ("How do you verify a new VLAN?", "Use show vlan brief, confirm access ports, then ping hosts in the same VLAN and a host in another VLAN."),
            ("What does an ACL do?", "It matches traffic and then permits or denies it according to the rule order."),
        ],
        "weeks": [
            "Week 1: Install Packet Tracer, learn IPv4 addressing, and finish Lab 1.",
            "Week 2: Build VLANs and prove isolation in Lab 2.",
            "Week 3: Add router-on-a-stick inter-VLAN routing in Lab 3.",
            "Week 4: Configure OSPF and a guest ACL in Lab 4.",
            "Week 5: Complete the campus capstone in Lab 5 and write a one-page design note.",
            "Week 6: Rebuild Lab 5 from memory and explain every show command out loud.",
        ],
        "ready": [
            "I can install Packet Tracer and save a .pkt file.",
            "I can assign an IP, mask, and gateway without guessing.",
            "I can create VLANs and prove isolation.",
            "I can read show vlan brief and show ip interface brief.",
            "I can explain one ACL rule in plain English.",
        ],
        "setup0": [
            "Open a browser and go to https://www.netacad.com.",
            "Create a free Networking Academy account and confirm the email.",
            "Download Packet Tracer for Windows, macOS, or Linux.",
            "Install Packet Tracer with the default options.",
            "Launch Packet Tracer and sign in.",
            "Click File, then New, and confirm a blank workspace opens.",
            "Create a folder named ccna-labs on your computer for saved .pkt files and screenshots.",
        ],
    },
    "cybersecurity": {
        "title": "Cybersecurity",
        "role": "junior SOC analyst or defensive security trainee",
        "day": "A junior SOC analyst watches alerts, checks logs, decides whether activity is expected, and writes a clear ticket. The work is careful, evidence-based, and limited to authorised systems.",
        "analogy": "Treat a lab like a locked workshop. You may test the machines inside the workshop. You may not walk into a neighbour's house and try the locks.",
        "tools": [
            ("VirtualBox", "https://www.virtualbox.org/wiki/Downloads", "Free hypervisor for isolated VMs."),
            ("Ubuntu 22.04", "https://ubuntu.com/download/desktop", "Free defender VM."),
            ("Kali Linux", "https://www.kali.org/get-kali/", "Free lab workstation for authorised tests."),
            ("Wireshark", "https://www.wireshark.org/download.html", "Free packet analyser."),
            ("Nmap", "https://nmap.org/download.html", "Free host and port scanner for lab targets."),
        ],
        "commands": [
            ("ip addr", "Show local IP addresses."),
            ("ping -c 3 192.168.56.20", "Test lab connectivity."),
            ("nmap -sn 192.168.56.0/24", "Discover live lab hosts."),
            ("sudo ss -tulpn", "List listening services."),
        ],
        "glossary": [
            ("CIA triad", "Confidentiality, integrity, and availability."),
            ("Threat", "Something that can cause harm, such as a stolen password."),
            ("Vulnerability", "A weakness that a threat can use."),
            ("Risk", "The chance and impact of a harmful event."),
            ("Attack surface", "Every exposed service or account that could be targeted."),
            ("Log", "A time-stamped record of activity."),
            ("Alert", "A notice that something may need investigation."),
            ("IOC", "An indicator of compromise, such as a suspicious IP or hash."),
            ("SIEM", "A system that collects and searches security logs."),
            ("Authorisation", "Written permission to test a system."),
            ("Containment", "Actions that stop an incident from spreading."),
            ("LabNet", "The isolated host-only network used in these labs."),
        ],
        "pitfalls": [
            "Scanning a public IP or a home router instead of the lab VM.",
            "Bridging vulnerable VMs to the internet.",
            "Skipping screenshots and then being unable to prove the result.",
            "Treating a single failed login as a confirmed breach.",
            "Writing a report with no timestamps or source addresses.",
        ],
        "interview": [
            ("What is the CIA triad?", "Confidentiality keeps data private, integrity keeps data accurate, and availability keeps systems usable."),
            ("Why isolate a lab?", "Vulnerable machines can be attacked or can attack others if they are bridged to a real network."),
            ("What is the difference between a log and an alert?", "A log is a raw record. An alert is a rule or analyst decision that a record may matter."),
            ("What should an incident note include?", "Time, source, target, evidence, action taken, and the next step."),
            ("What is least privilege?", "Give an account only the access it needs for its job."),
            ("When is a scan authorised?", "Only when you own the target or have written permission."),
        ],
        "weeks": [
            "Week 1: Build the isolated VirtualBox lab and finish Lab 1.",
            "Week 2: Practise authorised Nmap scans in Lab 2.",
            "Week 3: Capture and filter packets in Lab 3.",
            "Week 4: Install Wazuh and find SSH alerts in Lab 4.",
            "Week 5: Write the incident-response capstone in Lab 5.",
            "Week 6: Rebuild the timeline from saved evidence and present it in five minutes.",
        ],
        "ready": [
            "I can explain CIA and authorisation in plain English.",
            "I can keep lab VMs on an isolated network.",
            "I can run a scan only against my own lab host.",
            "I can filter a packet capture.",
            "I can write a short incident note with evidence.",
        ],
        "setup0": [
            "Download VirtualBox from https://www.virtualbox.org/wiki/Downloads and install it.",
            "Download Ubuntu 22.04 from https://ubuntu.com/download/desktop.",
            "Download Kali Linux from https://www.kali.org/get-kali/.",
            "Open VirtualBox and create a Host-only network named LabNet.",
            "Create two VMs and attach both to LabNet only.",
            "Install both operating systems and take a snapshot named clean-start.",
            "Create a folder named cyber-labs for notes, scans, and screenshots.",
        ],
    },
    "cloud": {
        "title": "Cloud",
        "role": "junior cloud engineer or cloud security analyst",
        "day": "A junior cloud engineer creates a resource group, checks identity and network rules, reviews logs, and deletes unused resources so the bill stays at zero.",
        "analogy": "A cloud account is a rented workshop. You can build quickly, but every machine you leave running can create cost or exposure.",
        "tools": [
            ("Azure free account", "https://azure.microsoft.com/free", "Free or student Azure subscription."),
            ("Azure CLI", "https://learn.microsoft.com/cli/azure/install-azure-cli", "Command-line tool for Azure."),
            ("AWS Free Tier", "https://aws.amazon.com/free", "Optional alternative cloud account."),
        ],
        "commands": [
            ("az login", "Sign in to Azure from the terminal."),
            ("az account show", "Show the active subscription."),
            ("az group list --output table", "List resource groups."),
            ("az group delete --name rg-cloud-lab1 --yes", "Delete a lab resource group."),
        ],
        "glossary": [
            ("Subscription", "The billing and access boundary for Azure resources."),
            ("Resource group", "A folder that holds related Azure resources."),
            ("Region", "The Azure location where a resource is created."),
            ("VNet", "An Azure virtual network."),
            ("Subnet", "A smaller address range inside a VNet."),
            ("NSG", "A network security group that filters traffic."),
            ("RBAC", "Role-based access control."),
            ("Least privilege", "The smallest set of permissions needed."),
            ("Public IP", "An address reachable from the internet."),
            ("Activity log", "A record of Azure control-plane actions."),
            ("Free tier", "A limited set of services that can be used at no cost if cleaned up."),
            ("CLI", "A command-line interface."),
        ],
        "pitfalls": [
            "Creating resources and forgetting to delete the resource group.",
            "Opening SSH to 0.0.0.0/0 instead of one public IP.",
            "Using a paid VM size when a free-tier size is required.",
            "Storing keys or passwords in a public GitHub repo.",
            "Assuming a free account can never create charges.",
        ],
        "interview": [
            ("What is a resource group?", "A container for related Azure resources that can be managed or deleted together."),
            ("What does an NSG do?", "It allows or denies inbound and outbound traffic using rules."),
            ("Why restrict SSH to one IP?", "It reduces who can even attempt to log in to the VM."),
            ("What is least privilege?", "Give a user or service only the permissions required."),
            ("How do you avoid surprise charges?", "Use free-tier sizes, set a budget alert, and delete the resource group after the lab."),
            ("What is the shared responsibility model?", "The provider secures the cloud platform. You secure identities, data, and configuration."),
        ],
        "weeks": [
            "Week 1: Create the free account, install Azure CLI, and finish Lab 1.",
            "Week 2: Build the VNet, subnet, and NSG in Lab 2.",
            "Week 3: Deploy a free-tier VM and SSH to it in Lab 3.",
            "Week 4: Practise storage and role review in Lab 4.",
            "Week 5: Review logs and delete the lab in Lab 5.",
            "Week 6: Repeat the full path and write a cleanup checklist.",
        ],
        "ready": [
            "I can sign in with Azure CLI.",
            "I can create and delete a resource group.",
            "I can explain VNet, subnet, and NSG.",
            "I can restrict SSH to my current IP.",
            "I can prove the lab resources are gone.",
        ],
        "setup0": [
            "Open https://azure.microsoft.com/free and create a free or student account.",
            "Sign in to https://portal.azure.com and confirm the subscription is active.",
            "Install Azure CLI from https://learn.microsoft.com/cli/azure/install-azure-cli.",
            "Open a terminal and run: az version",
            "Run: az login and complete the browser sign-in.",
            "Run: az account show and confirm the subscription name.",
            "Create a budget alert in the portal before deploying any resource.",
        ],
    },
    "administration": {
        "title": "Systems Administration",
        "role": "junior systems administrator or IT operations analyst",
        "day": "A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.",
        "analogy": "A server is a shared office. Accounts are keys, services are the lights and phones, and backups are the spare copies of important papers.",
        "tools": [
            ("Ubuntu 22.04", "https://ubuntu.com/download/desktop", "Free server or desktop OS."),
            ("VirtualBox", "https://www.virtualbox.org/wiki/Downloads", "Free VM platform."),
            ("WSL2", "https://learn.microsoft.com/windows/wsl/install", "Free Ubuntu environment on Windows."),
        ],
        "commands": [
            ("sudo adduser helpdesk", "Create a local user."),
            ("systemctl status nginx --no-pager", "Check a service."),
            ("sudo apt update && sudo apt upgrade -y", "Apply package updates."),
            ("tar -czvf backup.tgz folder", "Create a compressed backup."),
        ],
        "glossary": [
            ("User account", "A named login on a system."),
            ("Group", "A collection of users that can share permissions."),
            ("sudo", "A way to run a command with administrator rights."),
            ("Service", "A background program such as a web server."),
            ("systemd", "The service manager used by Ubuntu."),
            ("DNS", "The system that turns names into IP addresses."),
            ("DHCP", "The service that assigns IP settings automatically."),
            ("Patch", "An update that fixes bugs or security issues."),
            ("Backup", "A copy of data used for restore."),
            ("Permission", "The read, write, and execute rights on a file."),
            ("Log", "A record of system or service activity."),
            ("Change note", "A short record of what was changed and how to reverse it."),
        ],
        "pitfalls": [
            "Giving every user sudo rights.",
            "Restarting a service without reading the error first.",
            "Editing a config file without making a backup copy.",
            "Assuming a backup works without testing a restore.",
            "Leaving a test share open to the internet.",
        ],
        "interview": [
            ("What is the difference between a user and a group?", "A user is one login. A group lets several users share the same permissions."),
            ("Why use sudo?", "It grants temporary administrator rights without logging in as root."),
            ("How do you check a failed service?", "Read systemctl status and the service journal, then fix the reported error."),
            ("Why test a restore?", "A backup is only useful if the files can actually be recovered."),
            ("What is DNS?", "It translates names such as intranet.lab.local into IP addresses."),
            ("What belongs in a change note?", "What changed, why, the verification result, and how to undo it."),
        ],
        "weeks": [
            "Week 1: Install Ubuntu and finish the users and groups lab.",
            "Week 2: Install nginx and practise service checks.",
            "Week 3: Configure local name resolution.",
            "Week 4: Patch the VM and restore a backup.",
            "Week 5: Build the departmental file-server capstone.",
            "Week 6: Repeat the capstone and write an operations checklist.",
        ],
        "ready": [
            "I can create a user and check group membership.",
            "I can start a service and read its status.",
            "I can resolve a local lab name.",
            "I can create and restore a tar backup.",
            "I can explain folder permissions to a non-technical person.",
        ],
        "setup0": [
            "Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or enable WSL2 with: wsl --install -d Ubuntu",
            "Download Ubuntu 22.04 from https://ubuntu.com/download/desktop if using VirtualBox.",
            "Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.",
            "Install Ubuntu with a local administrator user.",
            "Open a terminal.",
            "Run: sudo apt update && sudo apt upgrade -y",
            "Create a folder named admin-labs for notes and backups.",
        ],
    },
    "iam": {
        "title": "Identity and Access Management",
        "role": "junior IAM analyst or cloud identity administrator",
        "day": "A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.",
        "analogy": "Identity is a building pass. Authentication checks the pass is real. Authorisation decides which doors that pass can open.",
        "tools": [
            ("Docker", "https://docs.docker.com/get-docker/", "Free container engine."),
            ("Keycloak", "https://www.keycloak.org/downloads", "Free identity server run as a container."),
        ],
        "commands": [
            ("docker ps", "List running containers."),
            ("docker logs keycloak", "Read Keycloak startup logs."),
            ("docker stop keycloak", "Stop the lab identity server."),
        ],
        "glossary": [
            ("Identity", "A person or workload that can sign in."),
            ("Authentication", "Proof that the identity is genuine."),
            ("Authorisation", "The actions an identity is allowed to perform."),
            ("Realm", "A Keycloak tenant that holds users, roles, and clients."),
            ("Role", "A named set of permissions."),
            ("Group", "A collection of users that can share roles."),
            ("Least privilege", "The minimum access needed."),
            ("OIDC", "OpenID Connect, a login protocol used by web apps."),
            ("Client", "An application registered with the identity server."),
            ("MFA", "Multi-factor authentication."),
            ("Access review", "A check of who still needs which access."),
            ("Break-glass account", "An emergency admin account stored offline."),
        ],
        "pitfalls": [
            "Giving every lab user the admin role.",
            "Leaving the Keycloak console open to the internet.",
            "Using a temporary password and then being unable to log in.",
            "Creating a client with a redirect URI that does not match exactly.",
            "Skipping the access review after adding roles.",
        ],
        "interview": [
            ("What is the difference between authentication and authorisation?", "Authentication proves who you are. Authorisation decides what you may do."),
            ("What is RBAC?", "Role-based access control assigns permissions through roles instead of one-off user rights."),
            ("Why review access?", "People change jobs, and leftover access becomes risk."),
            ("What is a realm?", "A Keycloak container for one set of users, roles, and clients."),
            ("Why use a break-glass account?", "It provides emergency admin access if the normal admin path fails."),
            ("What is least privilege?", "Give only the access required for the current task."),
        ],
        "weeks": [
            "Week 1: Install Docker and start Keycloak.",
            "Week 2: Create a realm, users, and a group.",
            "Week 3: Assign roles and write an access matrix.",
            "Week 4: Register an OIDC client and test login.",
            "Week 5: Complete the access-review capstone.",
            "Week 6: Repeat the review and explain every role mapping.",
        ],
        "ready": [
            "I can start Keycloak with Docker.",
            "I can create a user and group.",
            "I can assign one role and prove another user does not have it.",
            "I can read an OIDC discovery document.",
            "I can write a short access-review report.",
        ],
        "setup0": [
            "Install Ubuntu or enable WSL2.",
            "Install Docker from https://docs.docker.com/get-docker/ or with: sudo apt install -y docker.io",
            "Start Docker: sudo systemctl enable --now docker",
            "Add your user to the docker group, then sign out and back in.",
            "Run: docker run --rm hello-world",
            "Create a folder named iam-labs for notes and screenshots.",
            "Keep Keycloak on localhost only.",
        ],
    },
    "devops": {
        "title": "DevOps",
        "role": "junior DevOps or DevSecOps engineer",
        "day": "A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.",
        "analogy": "DevOps is a kitchen line. Git is the recipe book, CI is the taste test, and the container is the packed meal that should taste the same everywhere.",
        "tools": [
            ("Git", "https://git-scm.com/downloads", "Free version control."),
            ("GitHub", "https://github.com", "Free repository hosting and Actions."),
            ("Docker", "https://docs.docker.com/get-docker/", "Free container engine."),
            ("Terraform", "https://developer.hashicorp.com/terraform/install", "Free infrastructure-as-code CLI."),
        ],
        "commands": [
            ("git status", "Show changed files."),
            ("git commit -m \"message\"", "Save a snapshot."),
            ("docker build -t lab .", "Build an image from a Dockerfile."),
            ("terraform plan", "Preview infrastructure changes."),
        ],
        "glossary": [
            ("Repository", "A project folder tracked by Git."),
            ("Commit", "A saved snapshot of changes."),
            ("Remote", "The GitHub copy of the repository."),
            ("CI", "Continuous integration, usually automated tests on push."),
            ("Workflow", "A GitHub Actions file that defines jobs."),
            ("Image", "A packaged container filesystem."),
            ("Container", "A running instance of an image."),
            ("Dockerfile", "The recipe used to build an image."),
            ("IaC", "Infrastructure as code."),
            ("Plan", "A Terraform preview of changes."),
            ("Secret", "A password or token that must not be committed."),
            ("Rollback", "The steps used to undo a bad change."),
        ],
        "pitfalls": [
            "Committing passwords or tokens.",
            "Pushing to the wrong branch.",
            "Building a container without checking the port mapping.",
            "Running terraform apply without reading the plan.",
            "Leaving test containers running after the lab.",
        ],
        "interview": [
            ("What is a commit?", "A saved snapshot of repository changes with a message."),
            ("Why use CI?", "It runs the same checks every time code is pushed."),
            ("What is a container?", "A running package of an app and its runtime."),
            ("What does terraform plan show?", "The resources Terraform intends to create, change, or destroy."),
            ("Where should secrets live?", "In a secret store or local environment file, never in Git."),
            ("What is a rollback?", "A planned way to return to the last known good version."),
        ],
        "weeks": [
            "Week 1: Install Git and push the first repository.",
            "Week 2: Dockerise a tiny Python app.",
            "Week 3: Add a GitHub Actions test workflow.",
            "Week 4: Use Terraform with the local Docker provider.",
            "Week 5: Complete the build, test, and scan pipeline.",
            "Week 6: Break the pipeline on purpose, then restore it.",
        ],
        "ready": [
            "I can commit and push a repository.",
            "I can build and run a container.",
            "I can read a GitHub Actions log.",
            "I can run terraform plan, apply, and destroy.",
            "I can explain how I would roll back a bad change.",
        ],
        "setup0": [
            "Install Git from https://git-scm.com/downloads.",
            "Create a free GitHub account at https://github.com.",
            "Install Docker from https://docs.docker.com/get-docker/.",
            "Install Python 3 and run: python3 --version",
            "Install Terraform from https://developer.hashicorp.com/terraform/install.",
            "Run: git --version && docker --version && terraform version",
            "Create a folder named devops-labs for repositories and notes.",
        ],
    },
    "linux": {
        "title": "Linux",
        "role": "junior Linux administrator, SOC analyst, or cloud support engineer",
        "day": "A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.",
        "analogy": "The Linux filesystem is a filing cabinet. / is the cabinet, /home is your drawer, and permissions decide who may open each folder.",
        "tools": [
            ("Ubuntu 22.04", "https://ubuntu.com/download/desktop", "Free Linux distribution."),
            ("VirtualBox", "https://www.virtualbox.org/wiki/Downloads", "Free VM platform."),
            ("WSL2", "https://learn.microsoft.com/windows/wsl/install", "Free Ubuntu on Windows."),
        ],
        "commands": [
            ("pwd", "Print the current directory."),
            ("ls -la", "List files, including hidden files."),
            ("sudo apt update", "Refresh package lists."),
            ("journalctl -u ssh -n 20 --no-pager", "Read recent SSH logs."),
        ],
        "glossary": [
            ("Shell", "The program that reads your commands, usually Bash."),
            ("Terminal", "The window where you type shell commands."),
            ("Path", "The location of a file, such as /home/student/labs."),
            ("Root", "The administrator account, or the top of the filesystem at /."),
            ("sudo", "A command that runs another command with admin rights."),
            ("Permission", "Read, write, and execute rights."),
            ("Package", "Installable software from Ubuntu repositories."),
            ("Service", "A background program managed by systemd."),
            ("SSH", "A secure remote login protocol."),
            ("Log", "A record of system activity."),
            ("Cron", "A scheduler for repeated jobs."),
            ("UFW", "Ubuntu's uncomplicated firewall."),
        ],
        "pitfalls": [
            "Running every command with sudo.",
            "Editing a system file without a backup copy.",
            "Enabling the firewall before allowing SSH.",
            "Disabling password SSH before key login works.",
            "Deleting the VM before later labs are finished.",
        ],
        "interview": [
            ("What does pwd show?", "The current working directory."),
            ("Why use sudo?", "It grants admin rights for one command without staying logged in as root."),
            ("What do file permissions control?", "Who can read, write, or execute a file."),
            ("How do you check a service?", "Use systemctl status and journalctl for that service."),
            ("Why use SSH keys?", "They avoid sending a reusable password over the network."),
            ("What should you do before a risky change?", "Take a snapshot or backup and write the undo step."),
        ],
        "weeks": [
            "Week 1: Install Ubuntu and learn basic navigation.",
            "Week 2: Create users and set permissions.",
            "Week 3: Install SSH and inspect listening ports.",
            "Week 4: Read logs and create a cron job.",
            "Week 5: Complete the hardening capstone.",
            "Week 6: Rebuild the hardened VM from a clean snapshot.",
        ],
        "ready": [
            "I can open a terminal and move around the filesystem.",
            "I can create a user and set folder permissions.",
            "I can install and check SSH.",
            "I can read a service log.",
            "I can explain each hardening control I applied.",
        ],
        "setup0": [
            "Install VirtualBox from https://www.virtualbox.org/wiki/Downloads or run: wsl --install -d Ubuntu",
            "Download Ubuntu 22.04 from https://ubuntu.com/download/desktop if using VirtualBox.",
            "Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk.",
            "Install Ubuntu with a local user named student.",
            "Open a terminal.",
            "Run: sudo apt update && sudo apt upgrade -y",
            "Create a folder named linux-labs for notes and screenshots.",
        ],
    },
    "ict-analyst": {
        "title": "ICT Analyst",
        "role": "junior ICT analyst, business analyst, or security reporting analyst",
        "day": "A junior ICT analyst interviews a stakeholder, writes a testable requirement, checks the data, and presents a recommendation with evidence.",
        "analogy": "An analyst is a translator. Stakeholders describe a problem in everyday language. The analyst turns that into requirements, process steps, and numbers a manager can act on.",
        "tools": [
            ("Python 3", "https://www.python.org/downloads/", "Free language for reports."),
            ("SQLite", "https://www.sqlite.org/download.html", "Free local database."),
            ("Power BI Desktop", "https://www.microsoft.com/download/details.aspx?id=58494", "Free Windows dashboard tool."),
            ("LibreOffice", "https://www.libreoffice.org/download/download/", "Free spreadsheet alternative."),
        ],
        "commands": [
            ("python3 --version", "Confirm Python is installed."),
            ("sqlite3 tickets.db", "Open the lab database."),
            ("python3 report.py", "Run the reporting script."),
        ],
        "glossary": [
            ("Stakeholder", "A person who uses, funds, or is affected by a system."),
            ("Requirement", "A testable statement of what the system must do."),
            ("Acceptance criteria", "The checks that prove a requirement is met."),
            ("Process map", "A drawing of how work moves from start to finish."),
            ("Current state", "How the work happens today."),
            ("Future state", "How the work should happen after the change."),
            ("CSV", "A simple table file of comma-separated values."),
            ("SQL", "The language used to query a database."),
            ("Dashboard", "A visual summary of the numbers."),
            ("Recommendation", "A proposed action supported by evidence."),
            ("Risk", "Something that could stop the change from succeeding."),
            ("Scope", "What is included and excluded from the work."),
        ],
        "pitfalls": [
            "Writing vague requirements such as make it faster.",
            "Drawing a process map with no named owner for each step.",
            "Charting data before checking the row counts.",
            "Presenting a chart with no recommendation.",
            "Using a paid BI tool when a free option is required.",
        ],
        "interview": [
            ("What makes a requirement testable?", "A reviewer can observe a pass or fail result."),
            ("Why map the current process first?", "You cannot improve a flow you have not described accurately."),
            ("Why use SQLite in this path?", "It is free, local, and enough for small analysis labs."),
            ("What belongs in a recommendation pack?", "Problem, evidence, options, preferred option, risks, and next steps."),
            ("What is a stakeholder?", "Anyone who uses, funds, supports, or is affected by the system."),
            ("How do you check a dashboard?", "Compare the chart totals with the source query."),
        ],
        "weeks": [
            "Week 1: Write the stakeholder brief and requirements.",
            "Week 2: Map the current and future process.",
            "Week 3: Load ticket data into SQLite and run counts.",
            "Week 4: Build the Python report and findings note.",
            "Week 5: Create the dashboard and recommendation pack.",
            "Week 6: Present the pack in five minutes and answer questions.",
        ],
        "ready": [
            "I can write a testable requirement.",
            "I can map a simple process with owners.",
            "I can query SQLite and explain the counts.",
            "I can produce a free chart or dashboard.",
            "I can recommend one action and name one risk.",
        ],
        "setup0": [
            "Install Python 3 from https://www.python.org/downloads/.",
            "Open a terminal and run: python3 --version",
            "Confirm SQLite with: python3 -c \"import sqlite3; print(sqlite3.sqlite_version)\"",
            "Install a free editor such as VS Code or use a plain text editor.",
            "On Windows, download Power BI Desktop from https://www.microsoft.com/download/details.aspx?id=58494 if you want the desktop dashboard.",
            "If Power BI is unavailable, run: python3 -m pip install matplotlib",
            "Create a folder named ict-labs for briefs, databases, and charts.",
        ],
    },
}


def bullets(items):
    return "\n".join(f"- {item}" for item in items)


def numbered(items):
    return "\n".join(f"{i}. {item}" for i, item in enumerate(items, 1))


def write_fundamentals(slug, meta):
    glossary = "\n".join(f"- **{term}:** {meaning}" for term, meaning in meta["glossary"])
    tools = "\n".join(f"- **{name}:** {why} Download or sign up at {url}" for name, url, why in meta["tools"])
    commands = "\n".join(f"- `{cmd}` — {why}" for cmd, why in meta["commands"])
    interview = "\n\n".join(f"**Q: {q}**\n\nA: {a}" for q, a in meta["interview"])
    text = f"""# {meta['title']}: Learning Fundamentals for Beginners

Role path: {meta['title']}
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
{meta['title']} work is practical. {meta['day']}

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
{meta['analogy']}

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
{meta['analogy']}

Work through these ideas slowly:
{bullets([f"{term}: {meaning}" for term, meaning in meta['glossary'][:6]])}

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
{glossary}

## 6. Essential tools and free download links
{tools}

Create one notes folder before Lab 1. Save screenshots with names such as `{slug}-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
{commands}

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
{bullets(meta['pitfalls'])}

## 9. Entry-level interview questions and model answers
{interview}

## 10. Six-week free-resource study roadmap
{numbered(meta['weeks'])}

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
{bullets(meta['ready'])}

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
"""
    (ROOT / slug / "fundamentals.md").write_text(text.strip() + "\n", encoding="utf-8")


def section(text, heading):
    pattern = rf"## {re.escape(heading)}\n(.*?)(?=\n## |\Z)"
    match = re.search(pattern, text, re.S)
    return match.group(1).strip() if match else ""


def parse_list(block):
    items = []
    for line in block.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(line[2:].strip())
        elif re.match(r"^\d+\.\s+", line):
            items.append(re.sub(r"^\d+\.\s+", "", line))
    return items


def unique_steps(items):
    seen = set()
    result = []
    markers = [
        "virtualbox",
        "ubuntu 22.04",
        "wsl",
        "apt update",
        "packet tracer",
        "netacad",
        "azure cli",
        "az login",
        "docker",
        "keycloak",
        "git",
        "terraform",
        "python3 --version",
    ]
    for item in items:
        key = " ".join(item.lower().split())
        if key in seen:
            continue
        marker_hit = next((marker for marker in markers if marker in key), None)
        if marker_hit and any(marker_hit in existing for existing in seen):
            continue
        seen.add(key)
        result.append(item)
    return result


def expected_for_step(step):
    text = step.lower()
    if "open a terminal" in text:
        return "A terminal window opens and shows a command prompt."
    if "man " in text:
        return "The manual page opens. Press q to return to the prompt."
    if text.startswith("run: pwd") or step.strip() == "Run: pwd" or "run: pwd" in text:
        return "The terminal prints the current directory path, usually the home folder."
    if "history" in text:
        return "The terminal prints the most recent commands, including the lab commands just used."
    if "cat " in text:
        return "The terminal prints the file contents."
    if "echo " in text:
        return "The command returns to the prompt. A later cat of the file shows the written text."
    if "mkdir" in text or "create a folder" in text or "create folder" in text:
        return "The new folder exists. A later ls or file explorer view shows it."
    if "cd " in text:
        return "The prompt changes to the new directory. pwd confirms the new path."
    if "cp " in text:
        return "The copy exists beside the original file."
    if "mv " in text:
        return "The file appears under the new name and the old name is gone."
    if "ping" in text:
        return "The ping output shows replies and 0 percent packet loss, or a clear failure if the lab expects isolation."
    if "mkdir" in text or "create a folder" in text or "create folder" in text:
        return "The new folder exists. A later ls or file explorer view shows it."
    if "ls " in text or text.endswith("ls") or "ls -" in text:
        return "The terminal lists the files or folders in the current directory."
    if "whoami" in text:
        return "The terminal prints the current username."
    if "apt update" in text or "apt upgrade" in text or "apt install" in text:
        return "The package command finishes without an error and returns to the prompt."
    if "docker" in text:
        return "Docker prints the container, image, or hello-world success message."
    if "az " in text:
        return "Azure CLI prints the requested resource details or a success message."
    if "git " in text:
        return "Git prints the status, commit, or push result with no error."
    if "terraform" in text:
        return "Terraform prints a plan, apply complete, or destroy complete message."
    if "nmap" in text:
        return "Nmap lists the lab host and any open ports found on that host only."
    if "ssh" in text:
        return "The SSH client connects, or the lab records the expected failed login."
    if "systemctl" in text:
        return "The service status shows active, enabled, or the exact state required by the lab."
    if "show " in text:
        return "The device prints the requested table, such as interfaces, VLANs, routes, or neighbours."
    if "click" in text or "open" in text or "drag" in text:
        return "The requested window, device, or page is visible on screen."
    if "save" in text:
        return "The file is saved and can be reopened."
    return "The screen or command output matches this step, and no error message appears."


def expand_lab(slug, path, meta):
    original = path.read_text(encoding="utf-8")
    title = original.splitlines()[0].lstrip("# ").strip()
    level = "Beginner"
    minutes = "60"
    for line in original.splitlines():
        if line.startswith("Level:"):
            level = line.split(":", 1)[1].strip()
        if line.startswith("Estimated time:"):
            minutes = line.split(":", 1)[1].replace("minutes", "").strip()

    objectives = parse_list(section(original, "1. Objectives"))
    tools = parse_list(section(original, "2. Free tools and prerequisites"))
    setup = parse_list(section(original, "3. Setup"))
    scenario = section(original, "4. Scenario and architecture")
    steps = parse_list(section(original, "5. Step-by-step procedure"))
    expected = parse_list(section(original, "6. Expected results"))
    verify = parse_list(section(original, "7. Verification"))
    trouble_block = section(original, "8. Troubleshooting")
    cleanup = parse_list(section(original, "9. Cleanup"))

    trouble = []
    for line in trouble_block.splitlines():
        line = line.strip()
        if line.startswith("- "):
            trouble.append(line[2:].strip())
    extra_trouble = [
        "Wrong folder or device: run pwd or check the selected VM, then repeat the step.",
        "Verification fails: stop, compare the screen with the expected output, and fix this step before continuing.",
        "A cloud or container resource is still running: stop or delete it before you finish.",
        "The tool opens but the lab file is missing: recreate the notes folder and repeat Step 0.",
    ]
    existing = " ".join(trouble).lower()
    for item in extra_trouble:
        if len(trouble) >= 5:
            break
        key = item.split(":", 1)[0].lower()
        if key not in existing and item not in trouble:
            trouble.append(item)
            existing += " " + item.lower()

    setup_steps = unique_steps(meta["setup0"] + setup)
    expanded_steps = []
    for index, step in enumerate(steps, 1):
        expanded_steps.append(
            f"### Step {index}\n"
            f"What you are doing: {step}\n\n"
            f"Why this step matters: this action creates or checks one piece of the lab. Finish it before the next step.\n\n"
            f"Do this now: {step}\n\n"
            f"Expected output: {expected_for_step(step)}\n\n"
            f"Success check: if the expected output is missing, use Troubleshooting before you continue."
        )

    tool_lines = []
    for name, url, why in meta["tools"]:
        tool_lines.append(f"- {name}: {why} Link: {url}")
    for tool in tools:
        tool_lines.append(f"- {tool}")

    text = f"""# {title}

Level: {level}
Estimated time: {minutes} minutes
Cost: free resources only
Author: Pradip Pandey
Path: {meta['title']}

## Overview and why it matters
This lab is part of the {meta['title']} path. {meta['day']}

Learning objectives:
{bullets(objectives or ['Complete the lab procedure and verify the result.'])}

Real-world relevance: junior staff are trusted when they can follow a procedure, prove the result, and explain it in plain English.

Exact free tools:
{chr(10).join(tool_lines)}

## Step 0 - Basic environment and tool setup
Do these checks before the main procedure. If any check fails, fix it first.

{numbered(setup_steps)}

After setup, confirm you can open the main tool, see a terminal or console if the lab needs one, and save a file in your notes folder.

## Lab scenario and architecture
{scenario}

Draw or write the layout before you start. Include names, addresses, users, or folders used in this lab.

## Granular step-by-step procedure
Work through one step at a time. Read the expected output before you continue.

{chr(10).join(expanded_steps)}

## Expected results
{bullets(expected or ['The verification commands succeed and the lab goal is met.'])}

## Verification and testing
Run every check below. Save a screenshot of each successful result.
{numbered((verify or []) + [
    'Repeat the main success test from the procedure and save the output.',
    'Confirm every expected result in the previous section is true.',
    'Write pass or fail for each check in your lab journal.',
])}

## Troubleshooting common beginner mistakes
{bullets(trouble[:5])}

## Cleanup and portfolio tips
{numbered(cleanup or ['Stop lab resources and keep your notes.'])}

Portfolio tips:
- Save the verification screenshots in a folder named after this lab.
- Write three sentences: what you built, how you tested it, and what you would improve.
- Add the write-up to GitHub or LinkedIn only after secrets and public IPs are removed.
- Keep cloud, container, and VM resources stopped or deleted when the lab is finished.
"""
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main():
    count = 0
    for slug, meta in PATH_META.items():
        write_fundamentals(slug, meta)
        count += 1
        for lab in sorted((ROOT / slug).glob("lab-*.md")):
            expand_lab(slug, lab, meta)
            count += 1
    print(f"Expanded {count} documents")


if __name__ == "__main__":
    main()
