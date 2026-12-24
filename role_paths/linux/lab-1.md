# Lab 1 Beginner: Ubuntu install and command-line navigation

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Install Ubuntu
- Navigate directories
- Create a lab folder
- Read a man page

## 2. Free tools and prerequisites
- VirtualBox or WSL2
- Ubuntu 22.04

## 3. Setup
1. Install VirtualBox from https://www.virtualbox.org or enable WSL2 on Windows.
2. Download Ubuntu 22.04 LTS ISO from https://ubuntu.com/download/desktop or run: wsl --install -d Ubuntu
3. Create a VM with 2 CPU, 4 GB RAM, and 25 GB disk if using VirtualBox.
4. Install Ubuntu with a local user named student.
5. Open a terminal and run: sudo apt update && sudo apt upgrade -y
6. Confirm the shell with: whoami && lsb_release -a

## 4. Scenario and architecture
You will create ~/labs/linux-lab1 and practise pwd, ls, cd, mkdir, cp, mv, and man.

## 5. Step-by-step procedure
1. Open a terminal.
2. Run: pwd
3. Run: ls -la
4. Run: mkdir -p ~/labs/linux-lab1
5. Run: cd ~/labs/linux-lab1
6. Run: echo 'linux lab 1' > notes.txt
7. Run: cat notes.txt
8. Run: cp notes.txt notes-copy.txt
9. Run: mv notes-copy.txt archive.txt
10. Run: man ls and quit with q.
11. Run: history | tail

## 6. Expected results
- The lab directory exists.
- notes.txt and archive.txt both contain text.
- man ls opens the manual.

## 7. Verification
1. Run: ls -l ~/labs/linux-lab1
2. Confirm two files are present.

## 8. Troubleshooting
- **Permission denied:** Stay inside your home directory.
- **Command not found:** Check spelling and PATH.

## 9. Cleanup
1. Keep the VM for later labs.
2. Do not delete Ubuntu yet.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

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
