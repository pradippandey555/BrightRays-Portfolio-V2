#!/usr/bin/env python3
"""Generate fundamentals guides and hands-on labs for the eight role paths."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "role_paths"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def fundamentals(title, role, outcomes, concepts, tools, study_plan, first_lab):
    concept_block = "\n".join(f"- **{name}:** {detail}" for name, detail in concepts)
    tool_block = "\n".join(f"- {item}" for item in tools)
    outcome_block = "\n".join(f"- {item}" for item in outcomes)
    plan_block = "\n".join(f"{i}. {item}" for i, item in enumerate(study_plan, 1))
    return f"""
# {title}: Learning Fundamentals for Beginners

Role path: {role}
Audience: beginners and career switchers
Cost: free tools only
Author: Pradip Pandey

## 1. Why this path matters
This guide is the starting document for the {role} path. Read it before Lab 1. Every later lab assumes you can install the free tools listed here, keep notes, and verify your own work.

## 2. Learning outcomes
After this guide you should be able to:
{outcome_block}

## 3. Core concepts
{concept_block}

## 4. Free tools you will use
{tool_block}

## 5. Safe lab rules
- Practise only on systems you own or on isolated virtual networks.
- Never scan, exploit, or log in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 6. Beginner study plan
{plan_block}

## 7. How to use the labs
1. Open Lab 1 and complete every numbered step.
2. Copy expected outputs into a lab journal.
3. If a verification command fails, use the troubleshooting section before moving on.
4. Finish Lab 5 only after Labs 1-4 verify cleanly.

## 8. First action
Start {first_lab} after you install the tools in section 4.

## 9. Evidence to keep
- Screenshots of successful verification commands
- A one-page summary of what you built
- Cleanup confirmation so no paid cloud resources remain
"""


def lab_doc(title, level, minutes, tools, objectives, setup, scenario, steps, expected, verify, troubleshoot, cleanup):
    obj = "\n".join(f"- {item}" for item in objectives)
    setup_txt = "\n".join(f"{i}. {item}" for i, item in enumerate(setup, 1))
    steps_txt = "\n".join(f"{i}. {item}" for i, item in enumerate(steps, 1))
    exp = "\n".join(f"- {item}" for item in expected)
    ver = "\n".join(f"{i}. {item}" for i, item in enumerate(verify, 1))
    trouble = "\n".join(f"- **{name}:** {fix}" for name, fix in troubleshoot)
    clean = "\n".join(f"{i}. {item}" for i, item in enumerate(cleanup, 1))
    tool_txt = "\n".join(f"- {item}" for item in tools)
    return f"""
# {title}

Level: {level}
Estimated time: {minutes} minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
{obj}

## 2. Free tools and prerequisites
{tool_txt}

## 3. Setup
{setup_txt}

## 4. Scenario and architecture
{scenario}

## 5. Step-by-step procedure
{steps_txt}

## 6. Expected results
{exp}

## 7. Verification
{ver}

## 8. Troubleshooting
{trouble}

## 9. Cleanup
{clean}

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.
"""


PATHS = {}

PATHS["ccna"] = {
    "fundamentals": fundamentals(
        "CCNA Networking",
        "CCNA Networking",
        [
            "Explain OSI and TCP/IP layers with a real packet example.",
            "Subnet a /24 network and assign host addresses.",
            "Install Cisco Packet Tracer and build a two-PC topology.",
            "Verify connectivity with ping and show commands.",
        ],
        [
            ("OSI model", "Seven layers from physical cabling to application protocols such as HTTP and DNS."),
            ("IPv4 addressing", "A host needs an IP address, subnet mask, and usually a default gateway."),
            ("Switching", "Switches forward frames using MAC addresses and can separate traffic with VLANs."),
            ("Routing", "Routers forward packets between networks using a routing table."),
            ("Verification", "Use ping, traceroute, show ip interface brief, and show vlan brief."),
        ],
        [
            "Cisco Packet Tracer from Cisco Networking Academy (free student account).",
            "A notes file for IP plans and command output.",
            "Optional: Wireshark on the host PC for later packet captures.",
        ],
        [
            "Create a Packet Tracer account and install Packet Tracer.",
            "Complete Lab 1 and record every ping result.",
            "Complete VLAN and inter-VLAN labs before touching OSPF.",
            "Finish the campus capstone and export the .pkt file plus screenshots.",
        ],
        "Lab 1: Packet Tracer topology and IP connectivity",
    ),
    "labs": [
        lab_doc(
            "Lab 1 Beginner: Packet Tracer topology and IP connectivity",
            "Beginner",
            60,
            ["Cisco Packet Tracer", "Windows, macOS, or Linux host"],
            ["Install Packet Tracer", "Place two PCs and one switch", "Assign IPs", "Prove connectivity"],
            [
                "Go to https://www.netacad.com and create a free Networking Academy account.",
                "Download Packet Tracer for your operating system and install it with default options.",
                "Launch Packet Tracer and sign in with the NetAcad account.",
                "Create a new file named ccna-lab1.pkt.",
            ],
            "Two PCs connect to one 2960 switch. Both PCs sit in 192.168.10.0/24. PC0 is 192.168.10.10 and PC1 is 192.168.10.11. The switch needs no IP for this Layer 2 lab.",
            [
                "From the device panel, drag two PCs and one 2960 switch onto the workspace.",
                "Choose Connections, then Copper Straight-Through. Connect PC0 FastEthernet0 to Switch FastEthernet0/1.",
                "Connect PC1 FastEthernet0 to Switch FastEthernet0/2.",
                "Click PC0, open Desktop, then IP Configuration. Set IP 192.168.10.10 and mask 255.255.255.0.",
                "Click PC1 and set IP 192.168.10.11 and mask 255.255.255.0.",
                "On PC0 Desktop, open Command Prompt and run: ping 192.168.10.11",
                "On the switch CLI run: enable",
                "Then run: show mac address-table",
                "Then run: show interfaces status",
                "Save the file.",
            ],
            [
                "Ping from PC0 to PC1 shows replies with 0 percent loss.",
                "show interfaces status shows Fa0/1 and Fa0/2 connected.",
                "The MAC table lists both PC MAC addresses.",
            ],
            [
                "Confirm both PCs use mask 255.255.255.0.",
                "Confirm ping succeeds in both directions.",
                "Confirm the .pkt file is saved.",
            ],
            [
                ("Ping fails", "Check cable type, interface lights, and that both PCs share the same subnet."),
                ("Ports show down", "Use a copper straight-through cable and wait for STP to move the port to forwarding."),
            ],
            ["Save the topology.", "Close Packet Tracer. No cloud resources are used."],
        ),
        lab_doc(
            "Lab 2 Beginner: VLANs and access ports",
            "Beginner",
            75,
            ["Cisco Packet Tracer", "ccna-lab1 skills"],
            ["Create VLAN 10 and VLAN 20", "Assign access ports", "Prove same-VLAN ping works and cross-VLAN ping fails"],
            [
                "Open Packet Tracer and create ccna-lab2.pkt.",
                "Place one 2960 switch and four PCs.",
                "Cable PC0 and PC1 to Fa0/1 and Fa0/2. Cable PC2 and PC3 to Fa0/3 and Fa0/4.",
            ],
            "VLAN 10 is STAFF: PC0 192.168.10.10 and PC1 192.168.10.11. VLAN 20 is GUEST: PC2 192.168.20.10 and PC3 192.168.20.11. No router is present, so VLANs must stay isolated.",
            [
                "Configure PC IPs as listed in the scenario.",
                "On the switch run: enable",
                "Run: configure terminal",
                "Run: vlan 10",
                "Run: name STAFF",
                "Run: vlan 20",
                "Run: name GUEST",
                "Run: interface range fa0/1-2",
                "Run: switchport mode access",
                "Run: switchport access vlan 10",
                "Run: interface range fa0/3-4",
                "Run: switchport mode access",
                "Run: switchport access vlan 20",
                "Run: end",
                "Run: show vlan brief",
                "From PC0 ping 192.168.10.11. This should succeed.",
                "From PC0 ping 192.168.20.10. This should fail.",
            ],
            [
                "show vlan brief lists Fa0/1 and Fa0/2 in VLAN 10 and Fa0/3 and Fa0/4 in VLAN 20.",
                "Same-VLAN ping succeeds. Cross-VLAN ping fails.",
            ],
            [
                "Run show vlan brief and screenshot the port assignments.",
                "Record both ping results in the lab journal.",
            ],
            [
                ("Cross-VLAN ping succeeds", "A port is still in VLAN 1 or a PC has the wrong IP."),
                ("Same-VLAN ping fails", "Check access VLAN, cable, and PC mask."),
            ],
            ["Save ccna-lab2.pkt.", "No cloud cleanup is required."],
        ),
        lab_doc(
            "Lab 3 Intermediate: Router-on-a-stick inter-VLAN routing",
            "Intermediate",
            90,
            ["Cisco Packet Tracer", "Lab 2 VLAN skills"],
            ["Add a router", "Create 802.1Q subinterfaces", "Enable inter-VLAN routing"],
            [
                "Create ccna-lab3.pkt with one 2911 router, one 2960 switch, and two PCs.",
                "Connect switch Fa0/24 to router G0/0 with a copper straight-through cable.",
                "Connect PC0 to Fa0/1 and PC1 to Fa0/2.",
            ],
            "PC0 is STAFF 192.168.10.10/24 with gateway 192.168.10.1. PC1 is GUEST 192.168.20.10/24 with gateway 192.168.20.1. The router uses subinterfaces on G0/0.",
            [
                "Configure switch VLAN 10 and VLAN 20 as in Lab 2.",
                "Set Fa0/1 to access VLAN 10 and Fa0/2 to access VLAN 20.",
                "Run: interface fa0/24",
                "Run: switchport mode trunk",
                "On the router run: enable",
                "Run: configure terminal",
                "Run: interface g0/0.10",
                "Run: encapsulation dot1Q 10",
                "Run: ip address 192.168.10.1 255.255.255.0",
                "Run: interface g0/0.20",
                "Run: encapsulation dot1Q 20",
                "Run: ip address 192.168.20.1 255.255.255.0",
                "Run: interface g0/0",
                "Run: no shutdown",
                "Configure PC0 gateway 192.168.10.1 and PC1 gateway 192.168.20.1.",
                "From PC0 ping 192.168.20.10.",
                "On the router run: show ip interface brief",
            ],
            [
                "G0/0.10 and G0/0.20 show up/up.",
                "PC0 can ping PC1 across VLANs.",
            ],
            [
                "Verify both gateways reply to ping.",
                "Verify show ip route includes 192.168.10.0 and 192.168.20.0 as connected.",
            ],
            [
                ("Inter-VLAN ping fails", "Confirm trunk mode, matching VLAN IDs, and PC default gateways."),
                ("Subinterface down", "Bring up the physical G0/0 interface with no shutdown."),
            ],
            ["Save the topology.", "No cloud resources to delete."],
        ),
        lab_doc(
            "Lab 4 Advanced: Single-area OSPF and extended ACLs",
            "Advanced",
            110,
            ["Cisco Packet Tracer"],
            ["Connect two routers with OSPF", "Advertise LAN networks", "Block guest HTTP to a staff server"],
            [
                "Create ccna-lab4.pkt with two 2911 routers, two 2960 switches, two PCs, and one server.",
                "Cable R1 G0/0 to R2 G0/0 using a crossover cable or the automatic Packet Tracer serial/copper option that comes up.",
                "Place STAFF PC and Server on R1 LAN 192.168.10.0/24. Place GUEST PC on R2 LAN 192.168.20.0/24.",
            ],
            "R1-R2 link is 10.0.0.0/30. OSPF process 1 area 0 advertises all connected networks. An extended ACL on R2 blocks guest TCP/80 to the staff server while still allowing ping for testing.",
            [
                "Address R1 G0/0 as 10.0.0.1/30 and R2 G0/0 as 10.0.0.2/30. Bring both interfaces up.",
                "Address R1 LAN gateway 192.168.10.1 and R2 LAN gateway 192.168.20.1.",
                "On R1 run: router ospf 1",
                "Run: network 10.0.0.0 0.0.0.3 area 0",
                "Run: network 192.168.10.0 0.0.0.255 area 0",
                "On R2 run: router ospf 1",
                "Run: network 10.0.0.0 0.0.0.3 area 0",
                "Run: network 192.168.20.0 0.0.0.255 area 0",
                "Verify with: show ip ospf neighbor",
                "Configure the staff server as 192.168.10.20 with HTTP enabled.",
                "On R2 create ACL: ip access-list extended GUEST-FILTER",
                "Run: deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.20 eq 80",
                "Run: permit ip any any",
                "Apply inbound on the guest LAN interface: ip access-group GUEST-FILTER in",
                "From the guest PC, open the browser to http://192.168.10.20 and confirm it fails.",
                "From the guest PC ping 192.168.10.20 and confirm it still succeeds.",
            ],
            [
                "OSPF neighbour state is FULL.",
                "Guest HTTP to the staff server is denied.",
                "Guest ICMP to the staff server still works.",
            ],
            [
                "Run show ip route ospf on both routers.",
                "Run show access-lists and confirm hit counts increase after the HTTP test.",
            ],
            [
                ("No OSPF neighbour", "Check the /30 addresses, no shutdown, and matching area 0 statements."),
                ("HTTP still works", "Confirm the ACL is applied inbound on the guest LAN interface."),
            ],
            ["Save the file.", "No cloud resources are used."],
        ),
        lab_doc(
            "Lab 5 Advanced Capstone: Segmented campus with DHCP, NAT, and ACLs",
            "Advanced Capstone",
            140,
            ["Cisco Packet Tracer"],
            ["Build a three-VLAN campus", "Provide DHCP", "Translate inside users to a simulated ISP", "Apply a least-privilege ACL"],
            [
                "Create ccna-lab5-capstone.pkt.",
                "Place one 2911 router, one 2960 switch, three PCs, one server, and one cloud/ISP router.",
                "Create VLANs 10 STAFF, 20 GUEST, and 30 SERVERS.",
            ],
            "The campus router performs router-on-a-stick, DHCP for STAFF and GUEST, NAT overload toward a simulated ISP address 203.0.113.2, and an ACL that lets STAFF reach the server while GUEST can only use DNS and HTTP.",
            [
                "Configure trunking and subinterfaces for VLANs 10, 20, and 30 using the Lab 3 method.",
                "Create DHCP pools for STAFF and GUEST with default-router set to each VLAN gateway.",
                "Set PCs to DHCP and confirm they receive addresses.",
                "Place the server in VLAN 30 with static IP 192.168.30.20.",
                "Configure the ISP-facing interface and a default route toward the ISP router.",
                "Configure NAT overload with an access list that permits inside LANs.",
                "Create an ACL that permits STAFF to the server and permits GUEST only to UDP/53 and TCP/80.",
                "Apply the ACL on the guest subinterface inbound.",
                "Test STAFF DHCP, STAFF-to-server ping, GUEST HTTP, and GUEST blocked admin ports.",
                "Document the IP plan, VLAN table, and test results.",
            ],
            [
                "PCs receive DHCP addresses and gateways.",
                "STAFF can reach the server.",
                "GUEST HTTP works and unauthorised ports fail.",
                "NAT translations appear when inside hosts reach the ISP side.",
            ],
            [
                "show ip dhcp binding",
                "show ip nat translations",
                "show access-lists",
                "Record pass/fail for each test case.",
            ],
            [
                ("PCs get 169.254 addresses", "DHCP pool, helper, or VLAN assignment is wrong."),
                ("NAT is empty", "Generate traffic and confirm ip nat inside/outside roles."),
            ],
            ["Save the capstone file and screenshots.", "No cloud resources are used."],
        ),
    ],
}

# Remaining paths are appended below by helper builders to keep each lab complete.


def linux_setup_steps():
    return [
        "Install VirtualBox from https://www.virtualbox.org or enable WSL2 on Windows.",
        "Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu",
        "Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.",
        "Install Ubuntu with a local user named student.",
        "Open a terminal and run: sudo apt update && sudo apt upgrade -y",
        "Confirm the shell with: whoami && lsb_release -a",
    ]


PATHS["linux"] = {
    "fundamentals": fundamentals(
        "Linux",
        "Linux",
        [
            "Install Ubuntu using VirtualBox or WSL2.",
            "Navigate the filesystem and read man pages.",
            "Explain users, permissions, and sudo.",
            "Collect command output for a lab journal.",
        ],
        [
            ("Shell", "Bash is the command interpreter used in these labs."),
            ("Filesystem", "Everything is a file, starting at /."),
            ("Permissions", "Read, write, and execute bits apply to owner, group, and others."),
            ("Packages", "apt installs software from Ubuntu repositories."),
            ("Logs", "systemd journals and /var/log record service activity."),
        ],
        ["VirtualBox or WSL2", "Ubuntu 22.04 LTS", "A terminal", "Optional: VS Code"],
        [
            "Install Ubuntu and update packages.",
            "Complete the CLI navigation lab.",
            "Complete users and permissions before SSH hardening.",
            "Finish the hardening capstone and snapshot the VM.",
        ],
        "Lab 1: Ubuntu install and command-line navigation",
    ),
    "labs": [
        lab_doc(
            "Lab 1 Beginner: Ubuntu install and command-line navigation",
            "Beginner", 70, ["VirtualBox or WSL2", "Ubuntu 22.04"],
            ["Install Ubuntu", "Navigate directories", "Create a lab folder", "Read a man page"],
            linux_setup_steps(),
            "You will create ~/labs/linux-lab1 and practise pwd, ls, cd, mkdir, cp, mv, and man.",
            [
                "Open a terminal.",
                "Run: pwd",
                "Run: ls -la",
                "Run: mkdir -p ~/labs/linux-lab1",
                "Run: cd ~/labs/linux-lab1",
                "Run: echo 'linux lab 1' > notes.txt",
                "Run: cat notes.txt",
                "Run: cp notes.txt notes-copy.txt",
                "Run: mv notes-copy.txt archive.txt",
                "Run: man ls and quit with q.",
                "Run: history | tail",
            ],
            ["The lab directory exists.", "notes.txt and archive.txt both contain text.", "man ls opens the manual."],
            ["Run: ls -l ~/labs/linux-lab1", "Confirm two files are present."],
            [("Permission denied", "Stay inside your home directory."), ("Command not found", "Check spelling and PATH.")],
            ["Keep the VM for later labs.", "Do not delete Ubuntu yet."],
        ),
        lab_doc(
            "Lab 2 Beginner: Users, groups, sudo, and permissions",
            "Beginner", 80, ["Ubuntu VM from Lab 1"],
            ["Create a second user", "Use sudo", "Set file permissions"],
            ["Boot the Ubuntu VM.", "Log in as student.", "Open a terminal."],
            "Create user analyst, add it to a group, and lock down a reports directory.",
            [
                "Run: sudo adduser analyst",
                "Set a local lab password when prompted.",
                "Run: sudo groupadd soclab",
                "Run: sudo usermod -aG soclab analyst",
                "Run: id analyst",
                "Run: sudo mkdir -p /srv/soclab/reports",
                "Run: sudo chown -R analyst:soclab /srv/soclab",
                "Run: sudo chmod 750 /srv/soclab/reports",
                "Run: ls -ld /srv/soclab/reports",
                "Switch user: su - analyst",
                "Run: echo finding > /srv/soclab/reports/lab2.txt",
                "Run: cat /srv/soclab/reports/lab2.txt",
            ],
            ["id analyst shows group soclab.", "Permissions on reports are drwxr-x---.", "analyst can write the report file."],
            ["Run: getent group soclab", "Confirm student cannot write the reports directory without sudo."],
            [("adduser fails", "Use sudo."), ("analyst cannot write", "Check owner and group with ls -ld.")],
            ["Keep the users for later labs.", "Do not delete the VM."],
        ),
        lab_doc(
            "Lab 3 Intermediate: Networking tools and SSH",
            "Intermediate", 90, ["Ubuntu VM", "OpenSSH server package"],
            ["Inspect addressing", "Install SSH", "Connect locally", "Capture a simple listening port"],
            ["Boot Ubuntu.", "Confirm internet access with: ping -c 2 1.1.1.1"],
            "You will inspect IP settings, install OpenSSH, and confirm port 22 is listening on the lab VM only.",
            [
                "Run: ip addr",
                "Run: ip route",
                "Run: sudo apt install -y openssh-server",
                "Run: sudo systemctl enable --now ssh",
                "Run: sudo systemctl status ssh --no-pager",
                "Run: ss -tlnp | grep 22",
                "Run: ssh student@127.0.0.1",
                "Accept the host key, log in, then run: exit",
                "Run: sudo ufw allow OpenSSH",
                "Run: sudo ufw enable",
                "Run: sudo ufw status",
            ],
            ["ssh service is active.", "Port 22 is listening.", "Local SSH login succeeds.", "UFW shows OpenSSH allowed."],
            ["Run: systemctl is-active ssh", "Run: ss -tln | grep ':22'"],
            [("ssh connection refused", "Install and start openssh-server."), ("UFW blocks you later", "Allow OpenSSH before enabling UFW.")],
            ["Leave SSH running for later labs.", "Do not expose the VM to the public internet."],
        ),
        lab_doc(
            "Lab 4 Intermediate: systemd, logs, and cron",
            "Intermediate", 85, ["Ubuntu VM"],
            ["Inspect a service", "Read logs", "Create a cron job"],
            ["Boot Ubuntu.", "Confirm Lab 3 SSH is installed."],
            "You will inspect ssh.service, read journal logs, and schedule a log snapshot.",
            [
                "Run: systemctl status ssh --no-pager",
                "Run: journalctl -u ssh -n 20 --no-pager",
                "Run: sudo mkdir -p /var/log/lab-snapshots",
                "Run: crontab -e and choose nano if asked.",
                "Add: */15 * * * * journalctl -u ssh -n 5 --no-pager > /tmp/ssh-snapshot.txt",
                "Save and exit.",
                "Run: crontab -l",
                "Run: sudo journalctl -n 10 --no-pager",
                "Create a manual snapshot: journalctl -u ssh -n 5 --no-pager > ~/labs/ssh-snapshot.txt",
            ],
            ["crontab -l shows the new job.", "ssh journal entries are visible.", "The snapshot file exists."],
            ["Run: ls -l ~/labs/ssh-snapshot.txt", "Run: systemctl is-enabled ssh"],
            [("crontab empty", "Re-run crontab -e and save."), ("No ssh logs", "Generate a local SSH login first.")],
            ["Keep the cron job or remove it with crontab -e after screenshots.", "Keep the VM."],
        ),
        lab_doc(
            "Lab 5 Advanced Capstone: Ubuntu hardening baseline",
            "Advanced Capstone", 120, ["Ubuntu VM", "UFW", "OpenSSH"],
            ["Apply a baseline hardening checklist", "Disable password SSH if keys work", "Verify listening services"],
            ["Boot Ubuntu.", "Create an SSH key with: ssh-keygen -t ed25519", "Copy it with: ssh-copy-id student@127.0.0.1"],
            "Harden the lab VM: updates, unattended upgrades, UFW default deny, SSH key login, and a listening-service review.",
            [
                "Run: sudo apt update && sudo apt upgrade -y",
                "Run: sudo apt install -y unattended-upgrades ufw",
                "Confirm key login works: ssh -o PasswordAuthentication=no student@127.0.0.1",
                "Edit SSH config: sudo nano /etc/ssh/sshd_config",
                "Set: PasswordAuthentication no",
                "Set: PermitRootLogin no",
                "Run: sudo sshd -t",
                "Run: sudo systemctl reload ssh",
                "Run: sudo ufw default deny incoming",
                "Run: sudo ufw default allow outgoing",
                "Run: sudo ufw allow OpenSSH",
                "Run: sudo ufw enable",
                "Run: sudo ss -tulpn",
                "Write a one-page hardening note listing each control and the verification command.",
            ],
            ["SSH key login works.", "Password SSH is disabled.", "UFW is active.", "Only expected ports are listening."],
            ["Run: sudo ufw status verbose", "Run: sudo sshd -T | grep -E 'passwordauthentication|permitrootlogin'"],
            [("Locked out of SSH", "Use the VM console and restore PasswordAuthentication yes until keys work."), ("sshd -t fails", "Fix the config syntax before reload.")],
            ["Keep the VM snapshot named linux-lab5-hardened.", "Do not publish the VM to the internet."],
        ),
    ],
}

print("partial generator loaded")
