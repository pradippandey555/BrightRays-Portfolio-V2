# Linux: Learning Fundamentals for Beginners

Role path: Linux
Audience: beginners and career switchers
Cost: free tools only
Author: Pradip Pandey

## 1. Why this path matters
This guide is the starting document for the Linux path. Read it before Lab 1. Every later lab assumes you can install the free tools listed here, keep notes, and verify your own work.

## 2. Learning outcomes
After this guide you should be able to:
- Install Ubuntu using VirtualBox or WSL2.
- Navigate the filesystem and read man pages.
- Explain users, permissions, and sudo.
- Collect command output for a lab journal.

## 3. Core concepts
- **Shell:** Bash is the command interpreter used in these labs.
- **Filesystem:** Everything is a file, starting at /.
- **Permissions:** Read, write, and execute bits apply to owner, group, and others.
- **Packages:** apt installs software from Ubuntu repositories.
- **Logs:** systemd journals and /var/log record service activity.

## 4. Free tools you will use
- VirtualBox or WSL2
- Ubuntu 22.04 LTS
- A terminal
- Optional: VS Code

## 5. Safe lab rules
- Practise only on systems you own or on isolated virtual networks.
- Never scan, exploit, or log in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 6. Beginner study plan
1. Install Ubuntu and update packages.
2. Complete the CLI navigation lab.
3. Complete users and permissions before SSH hardening.
4. Finish the hardening capstone and snapshot the VM.

## 7. How to use the labs
1. Open Lab 1 and complete every numbered step.
2. Copy expected outputs into a lab journal.
3. If a verification command fails, use the troubleshooting section before moving on.
4. Finish Lab 5 only after Labs 1-4 verify cleanly.

## 8. First action
Start Lab 1: Ubuntu install and command-line navigation after you install the tools in section 4.

## 9. Evidence to keep
- Screenshots of successful verification commands
- A one-page summary of what you built
- Cleanup confirmation so no paid cloud resources remain

## Appendix A. Free tool installation
1. Install VirtualBox from https://www.virtualbox.org or run wsl --install -d Ubuntu on Windows.
2. Download Ubuntu 22.04 LTS from https://ubuntu.com/download
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user.
5. Run: sudo apt update && sudo apt upgrade -y
6. Confirm the release with: lsb_release -a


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


## Appendix C. Extra troubleshooting
- If a command is not found, install the missing free package and reopen the terminal.
- If a permission error appears, confirm you are using the lab admin account and sudo where the step requires it.
- If a web console does not load, confirm the service is running and the URL uses the correct localhost port.
- If a cloud command fails, run the matching login command again and confirm the free subscription is selected.
- If a verification step fails, do not continue to the next lab. Recheck the previous milestone first.
- If you are unsure whether a resource is billable, delete the lab resource group, container, or VM and recreate it later.
