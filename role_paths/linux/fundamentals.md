# Linux: Learning Fundamentals for Beginners

Role path: Linux
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
Linux work is practical. A junior Linux admin logs in, checks disk and services, reads logs, and makes one careful change at a time.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
The Linux filesystem is a filing cabinet. / is the cabinet, /home is your drawer, and permissions decide who may open each folder.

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
The Linux filesystem is a filing cabinet. / is the cabinet, /home is your drawer, and permissions decide who may open each folder.

Work through these ideas slowly:
- Shell: The program that reads your commands, usually Bash.
- Terminal: The window where you type shell commands.
- Path: The location of a file, such as /home/student/labs.
- Root: The administrator account, or the top of the filesystem at /.
- sudo: A command that runs another command with admin rights.
- Permission: Read, write, and execute rights.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **Shell:** The program that reads your commands, usually Bash.
- **Terminal:** The window where you type shell commands.
- **Path:** The location of a file, such as /home/student/labs.
- **Root:** The administrator account, or the top of the filesystem at /.
- **sudo:** A command that runs another command with admin rights.
- **Permission:** Read, write, and execute rights.
- **Package:** Installable software from Ubuntu repositories.
- **Service:** A background program managed by systemd.
- **SSH:** A secure remote login protocol.
- **Log:** A record of system activity.
- **Cron:** A scheduler for repeated jobs.
- **UFW:** Ubuntu's uncomplicated firewall.

## 6. Essential tools and free download links
- **Ubuntu 22.04:** Free Linux distribution. Download or sign up at https://ubuntu.com/download/desktop
- **VirtualBox:** Free VM platform. Download or sign up at https://www.virtualbox.org/wiki/Downloads
- **WSL2:** Free Ubuntu on Windows. Download or sign up at https://learn.microsoft.com/windows/wsl/install

Create one notes folder before Lab 1. Save screenshots with names such as `linux-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `pwd` — Print the current directory.
- `ls -la` — List files, including hidden files.
- `sudo apt update` — Refresh package lists.
- `journalctl -u ssh -n 20 --no-pager` — Read recent SSH logs.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Running every command with sudo.
- Editing a system file without a backup copy.
- Enabling the firewall before allowing SSH.
- Disabling password SSH before key login works.
- Deleting the VM before later labs are finished.

## 9. Entry-level interview questions and model answers
**Q: What does pwd show?**

A: The current working directory.

**Q: Why use sudo?**

A: It grants admin rights for one command without staying logged in as root.

**Q: What do file permissions control?**

A: Who can read, write, or execute a file.

**Q: How do you check a service?**

A: Use systemctl status and journalctl for that service.

**Q: Why use SSH keys?**

A: They avoid sending a reusable password over the network.

**Q: What should you do before a risky change?**

A: Take a snapshot or backup and write the undo step.

## 10. Six-week free-resource study roadmap
1. Week 1: Install Ubuntu and learn basic navigation.
2. Week 2: Create users and set permissions.
3. Week 3: Install SSH and inspect listening ports.
4. Week 4: Read logs and create a cron job.
5. Week 5: Complete the hardening capstone.
6. Week 6: Rebuild the hardened VM from a clean snapshot.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can open a terminal and move around the filesystem.
- I can create a user and set folder permissions.
- I can install and check SSH.
- I can read a service log.
- I can explain each hardening control I applied.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
## Employer knowledge: Linux administration
Must-haves: CLI, permissions, sudo, systemd, journald, logs, DNS, `ss`, ticketing, change windows, Bash.

### Commands
`ls -l`, `chmod`, `chown`, `useradd`, `usermod -aG`, `systemctl status`, `journalctl -u`, `df -h`, `du -sh`, `ss -tulpn`, `ip a`, `ufw status`, `crontab -l`, `tar`.

### Hardening
`PermitRootLogin no`, `PasswordAuthentication no`, key auth, default-deny firewall, updates, fail2ban, auditd, CIS awareness.

### Practical exercises
Disk full triage, service will not start, least-privilege sudo request, Bash script listing the largest directories in `/var`.

Red flags: `chmod -R 777`, disabling the firewall without a reason, rebooting first, no verification.
