# Linux: Learning by Doing

Role path: Linux
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A junior Linux admin runs the command, reads the output, and only then changes the system. Red flags are `chmod -R 777`, disabling the firewall without a reason, and rebooting first.

## Setup before Tier 1
1. Install Ubuntu or enable WSL2.
2. Open a terminal and run `whoami && pwd && ip a`.
3. Create folder `linux-labs`.
Expected output: username, home path, and at least one interface appear.

## Tier 1: Beginner (Do It First)

### Exercise 1: Navigate
Why it matters: every later ticket starts with "where am I".
Do this: `pwd`, `ls -la`, `mkdir -p ~/labs/linux-lab1`.
Expected output: the new folder exists.

### Exercise 2: Permissions
Why it matters: mode bits are the access control.
Do this: `chmod 750 ~/labs/linux-lab1` then `ls -ld ~/labs/linux-lab1`.
Expected output: the mode shows `drwxr-x---`.

### Exercise 3: Processes
Why it matters: a hung service is a process and a log, not a mystery.
Do this: `ps aux | head`.
Expected output: a process list appears.

### Exercise 4: Bandit warm-up
Why it matters: OverTheWire forces you to read files and permissions.
Do this: complete Bandit levels 0 to 5 at https://overthewire.org/wargames/bandit/.
Expected output: you can SSH to the next level with the password you found. Do not publish the passwords.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: SSH check
Why it matters: if port 22 is not listening, no other SSH theory matters.
Do this: install OpenSSH and run `ss -tln | grep 22`.
Expected output: port 22 is listening.

### Exercise 2: Service log
Why it matters: `journalctl` is the Ubuntu service diary.
Do this: `journalctl -u ssh -n 20 --no-pager`.
Expected output: SSH log lines appear.

### Exercise 3: Disk check
Why it matters: a full disk looks like a random application failure.
Do this: `df -h` and `du -sh ~`.
Expected output: filesystem usage is shown.

### Exercise 4: Sudo least privilege
Why it matters: every user with full sudo is an admin.
Do this: create user `helpdesk`, add a limited sudo rule or no sudo, and prove `sudo -l` as that user.
Expected output: the sudo listing matches the intended rights.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Hardening
Why it matters: password SSH on a public host is a finding.
Do this: confirm key login works, then set `PasswordAuthentication no` and `PermitRootLogin no`. Keep a second session open.
Expected output: key login works and password login fails.

### Exercise 2: Failed service
Why it matters: status output explains the failure.
Do this: stop ssh, read `systemctl status ssh --no-pager`, start it again.
Expected output: the status output explains the failure, then shows active.

### Exercise 3: Auth review
Why it matters: failed logins belong in the ticket.
Do this: `sudo grep -i fail /var/log/auth.log | tail`.
Expected output: failed attempts are visible.

### Exercise 4: Firewall default deny
Why it matters: enable UFW only after SSH is allowed, or you lock yourself out.
Do this: `sudo ufw allow OpenSSH`, `sudo ufw enable`, `sudo ufw status verbose`.
Expected output: status shows active and OpenSSH allowed.

### Exercise 5: Disk-full triage
Why it matters: this is a common SadServers-style fault.
Do this: find the largest directories with `sudo du -xh /var | sort -h | tail`. Write a Bash one-liner that lists the top five.
Expected output: the top directories are listed and the script output matches `du`.

## Job tables you use while doing the work
| Task | Command |
|---|---|
| Identity | `whoami`, `id` |
| Files | `ls -l`, `chmod`, `chown` |
| Services | `systemctl status`, `journalctl -u` |
| Network | `ip a`, `ss -tulpn` |
| Firewall | `ufw status` |
| Schedule | `crontab -l` |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [OverTheWire Bandit](https://overthewire.org/wargames/bandit/): free Linux command challenges.
- [Linux Journey](https://linuxjourney.com/): free Linux lessons.
- [SadServers](https://sadservers.com/): free troubleshooting labs.
- [freeCodeCamp Linux](https://www.freecodecamp.org/news/tag/linux/): free Linux lessons.
- [Killercoda Linux labs](https://killercoda.com/): free interactive Linux labs.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish the command, the output, and one sentence on what the result proves. Keep a second SSH session open during hardening. Do not publish keys or passwords.
