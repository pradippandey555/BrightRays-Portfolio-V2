#!/usr/bin/env python3
"""Add install detail, expected outputs, and extra troubleshooting to every path document."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "role_paths"

INSTALL = {
    "ccna": """
## Appendix A. Free tool installation
1. Open https://www.netacad.com and create a free Networking Academy account.
2. Confirm the account email.
3. Open Resources, then Download Packet Tracer.
4. Install Packet Tracer with the default options for Windows, macOS, or Linux.
5. Launch Packet Tracer and sign in.
6. Create a practice file and confirm you can drag a PC and a 2960 switch onto the workspace.
7. If the installer is blocked, use the NetAcad web download page again and allow the installer through the OS security prompt.
""",
    "cybersecurity": """
## Appendix A. Free tool installation
1. Download VirtualBox from https://www.virtualbox.org and install it.
2. Download Ubuntu 22.04 and Kali Linux ISO files from the official sites.
3. In VirtualBox, create Host-only network LabNet.
4. Create one VM for Ubuntu and one for Kali, each with 2 CPU and 2-4 GB RAM.
5. Attach both VMs to LabNet only.
6. Install Nmap on Kali with: sudo apt update && sudo apt install -y nmap
7. Install Wireshark with: sudo apt install -y wireshark
8. Confirm both VMs boot to a login prompt before starting the lab steps.
""",
    "cloud": """
## Appendix A. Free tool installation
1. Create an Azure free or Azure for Students account at https://azure.microsoft.com/free
2. Sign in to https://portal.azure.com and confirm the subscription is active.
3. Install Azure CLI from the Microsoft documentation for your operating system.
4. Run: az version
5. Run: az login
6. Optional AWS path: create an AWS Free Tier account and install AWS CLI v2.
7. Create a budget alert in the cloud portal before deploying any resource.
""",
    "administration": """
## Appendix A. Free tool installation
1. Install VirtualBox or enable WSL2.
2. Install Ubuntu 22.04 and create a local admin user.
3. Run: sudo apt update && sudo apt upgrade -y
4. Confirm systemd with: systemctl --version
5. Optional: download a Windows evaluation ISO only if you want to repeat the same checks in a Windows VM.
""",
    "iam": """
## Appendix A. Free tool installation
1. Install Ubuntu or use WSL2.
2. Install Docker: sudo apt update && sudo apt install -y docker.io
3. Start Docker: sudo systemctl enable --now docker
4. Add your user to the docker group and sign out and back in.
5. Confirm Docker with: docker run --rm hello-world
6. Pull Keycloak only when Lab 1 asks for it. No paid identity tenant is required.
""",
    "devops": """
## Appendix A. Free tool installation
1. Install Git from https://git-scm.com
2. Create a free GitHub account.
3. Install Docker and confirm with: docker run --rm hello-world
4. Install Python 3 and confirm with: python3 --version
5. Download the free Terraform CLI from HashiCorp and confirm with: terraform version
6. Create a GitHub personal access token or SSH key for pushes.
""",
    "linux": """
## Appendix A. Free tool installation
1. Install VirtualBox from https://www.virtualbox.org or run wsl --install -d Ubuntu on Windows.
2. Download Ubuntu 22.04 LTS from https://ubuntu.com/download
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user.
5. Run: sudo apt update && sudo apt upgrade -y
6. Confirm the release with: lsb_release -a
""",
    "ict-analyst": """
## Appendix A. Free tool installation
1. Install Python 3 and confirm with: python3 --version
2. Confirm SQLite with: python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
3. Install a free editor such as VS Code or use a plain text editor.
4. On Windows, download Power BI Desktop free from Microsoft if you want the desktop dashboard.
5. If Power BI is unavailable, install matplotlib with: python3 -m pip install matplotlib
6. LibreOffice Calc can open the CSV exports at no cost.
""",
}

EXPECTED = """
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
"""

TROUBLE = """
## Appendix C. Extra troubleshooting
- If a command is not found, install the missing free package and reopen the terminal.
- If a permission error appears, confirm you are using the lab admin account and sudo where the step requires it.
- If a web console does not load, confirm the service is running and the URL uses the correct localhost port.
- If a cloud command fails, run the matching login command again and confirm the free subscription is selected.
- If a verification step fails, do not continue to the next lab. Recheck the previous milestone first.
- If you are unsure whether a resource is billable, delete the lab resource group, container, or VM and recreate it later.
"""


def enrich(path: Path, slug: str) -> None:
    text = path.read_text(encoding="utf-8")
    if "## Appendix A. Free tool installation" in text:
        return
    extra = INSTALL[slug] + "\n" + EXPECTED + "\n" + TROUBLE
    path.write_text(text.rstrip() + "\n" + extra, encoding="utf-8")


def main():
    count = 0
    for slug_dir in sorted(ROOT.iterdir()):
        if not slug_dir.is_dir():
            continue
        for doc in sorted(slug_dir.glob("*.md")):
            enrich(doc, slug_dir.name)
            count += 1
    print(f"Enriched {count} documents")


if __name__ == "__main__":
    main()
