# Systems Administration: Learning Fundamentals for Beginners

Role path: Systems Administration
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
Systems Administration work is practical. A junior administrator creates accounts, checks services, applies updates, restores a file from backup, and writes down what changed.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
A server is a shared office. Accounts are keys, services are the lights and phones, and backups are the spare copies of important papers.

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
A server is a shared office. Accounts are keys, services are the lights and phones, and backups are the spare copies of important papers.

Work through these ideas slowly:
- User account: A named login on a system.
- Group: A collection of users that can share permissions.
- sudo: A way to run a command with administrator rights.
- Service: A background program such as a web server.
- systemd: The service manager used by Ubuntu.
- DNS: The system that turns names into IP addresses.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **User account:** A named login on a system.
- **Group:** A collection of users that can share permissions.
- **sudo:** A way to run a command with administrator rights.
- **Service:** A background program such as a web server.
- **systemd:** The service manager used by Ubuntu.
- **DNS:** The system that turns names into IP addresses.
- **DHCP:** The service that assigns IP settings automatically.
- **Patch:** An update that fixes bugs or security issues.
- **Backup:** A copy of data used for restore.
- **Permission:** The read, write, and execute rights on a file.
- **Log:** A record of system or service activity.
- **Change note:** A short record of what was changed and how to reverse it.

## 6. Essential tools and free download links
- **Ubuntu 22.04:** Free server or desktop OS. Download or sign up at https://ubuntu.com/download/desktop
- **VirtualBox:** Free VM platform. Download or sign up at https://www.virtualbox.org/wiki/Downloads
- **WSL2:** Free Ubuntu environment on Windows. Download or sign up at https://learn.microsoft.com/windows/wsl/install

Create one notes folder before Lab 1. Save screenshots with names such as `administration-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `sudo adduser helpdesk` — Create a local user.
- `systemctl status nginx --no-pager` — Check a service.
- `sudo apt update && sudo apt upgrade -y` — Apply package updates.
- `tar -czvf backup.tgz folder` — Create a compressed backup.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Giving every user sudo rights.
- Restarting a service without reading the error first.
- Editing a config file without making a backup copy.
- Assuming a backup works without testing a restore.
- Leaving a test share open to the internet.

## 9. Entry-level interview questions and model answers
**Q: What is the difference between a user and a group?**

A: A user is one login. A group lets several users share the same permissions.

**Q: Why use sudo?**

A: It grants temporary administrator rights without logging in as root.

**Q: How do you check a failed service?**

A: Read systemctl status and the service journal, then fix the reported error.

**Q: Why test a restore?**

A: A backup is only useful if the files can actually be recovered.

**Q: What is DNS?**

A: It translates names such as intranet.lab.local into IP addresses.

**Q: What belongs in a change note?**

A: What changed, why, the verification result, and how to undo it.

## 10. Six-week free-resource study roadmap
1. Week 1: Install Ubuntu and finish the users and groups lab.
2. Week 2: Install nginx and practise service checks.
3. Week 3: Configure local name resolution.
4. Week 4: Patch the VM and restore a backup.
5. Week 5: Build the departmental file-server capstone.
6. Week 6: Repeat the capstone and write an operations checklist.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can create a user and check group membership.
- I can start a service and read its status.
- I can resolve a local lab name.
- I can create and restore a tar backup.
- I can explain folder permissions to a non-technical person.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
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
