# Systems Administration: Learning by Doing

Role path: Systems Administration
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A junior administrator checks the service, reads the log, then changes one thing. Interviewers ask when you last restored a file. Do not reboot first.

## Setup before Tier 1
1. Install Ubuntu or enable WSL2 from https://learn.microsoft.com/windows/wsl/install.
2. Run `sudo apt update` and `whoami && hostname`.
3. Create folder `admin-labs`.
Expected output: package lists refresh and the hostname prints.

## Tier 1: Beginner (Do It First)

### Exercise 1: Create a user
Why it matters: shared admin accounts destroy accountability.
Do this: `sudo adduser helpdesk` then `id helpdesk`.
Expected output: `id` shows the new user and a primary group.

### Exercise 2: Check a service
Why it matters: status and logs come before restart.
Do this: `sudo apt install -y nginx` then `systemctl status nginx --no-pager`.
Expected output: status shows `active (running)`.

### Exercise 3: Read a log
Why it matters: the error is usually already written down.
Do this: `sudo journalctl -u nginx -n 10 --no-pager`.
Expected output: recent nginx lines appear.

### Exercise 4: PowerShell equivalent
Why it matters: Windows Server ads ask for PowerShell, not only Bash.
Do this: on a Windows lab or Microsoft Learn sandbox run `Get-Service | Select-Object -First 5` and `Get-WinEvent -LogName System -MaxEvents 5`.
Expected output: five services and five system events appear.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Backup and restore
Why it matters: a backup that was never restored is a hope.
Do this: `tar -czvf backup.tgz ~/admin-labs`, delete one file, restore it, compare hashes with `sha256sum`.
Expected output: the deleted file returns and hashes match.

### Exercise 2: Local name resolution
Why it matters: DNS tickets start with "does the name resolve".
Do this: add `intranet.lab.local` to `/etc/hosts` and run `getent hosts intranet.lab.local`.
Expected output: the name resolves to `127.0.0.1`.

### Exercise 3: Failed service drill
Why it matters: restarting without reading status hides the fault.
Do this: `sudo systemctl stop nginx`, read `systemctl status nginx --no-pager`, then start it again.
Expected output: status moves from inactive to active.

### Exercise 4: Patch window note
Why it matters: unattended upgrades without a backout plan become outages.
Do this: run `sudo apt update && apt list --upgradable`. Write the packages, the window, and the backout.
Expected output: the change note has those three parts.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Permission hardening
Why it matters: `chmod -R 777` is a red flag.
Do this: create group `dept`, set a share to `770`, prove a non-member cannot write.
Expected output: the write fails for the non-member.

### Exercise 2: Restore to a second folder
Why it matters: restore testing should not overwrite the only copy.
Do this: restore `backup.tgz` to `~/restore-test` and compare hashes.
Expected output: hashes match the original files.

### Exercise 3: AD and GPO paper lab
Why it matters: Australian admin ads still list AD, GPO, DNS, and DHCP.
Do this: write the LSDOU order: Local, Site, Domain, OU. Note the verify commands `gpupdate /force` and `gpresult /r`. If you have a Windows Server eval VM, create one OU and one user.
Expected output: the note names LSDOU and the two verify commands.

### Exercise 4: 3-2-1 backup design
Why it matters: one disk is not a backup.
Do this: write a 3-2-1 plan for the lab share: three copies, two media, one off the VM. Include RPO and RTO.
Expected output: the plan names copies, media, RPO, RTO, and the last restore test date.

### Exercise 5: Multi-fault sandbox
Why it matters: practical tests hide several faults.
Do this: stop nginx, fill a note that disk is fine with `df -h`, and break `/etc/hosts`. Diagnose in order: disk, service, name resolution.
Expected output: each fault is named before it is fixed.

## Job tables you use while doing the work
| Area | Do this |
|---|---|
| AD | Users, groups, OUs, AGDLP awareness |
| GPO | LSDOU, then `gpresult /r` |
| DNS | A, CNAME, MX, PTR |
| DHCP | Scope, reservation, relay |
| Backups | 3-2-1 plus a restore test |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [Microsoft Learn Windows Server and PowerShell](https://learn.microsoft.com/en-us/training/): admin modules and sandboxes where offered.
- [PowerShell documentation](https://learn.microsoft.com/en-us/powershell/): command reference.
- [freeCodeCamp PowerShell](https://www.freecodecamp.org/news/tag/powershell/): free PowerShell lessons.
- [freeCodeCamp Linux](https://www.freecodecamp.org/news/tag/linux/): free command-line lessons.
- [SadServers](https://sadservers.com/): free troubleshooting scenarios.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish the command, the status output, the restore hash, and the change note. Do not publish passwords.
