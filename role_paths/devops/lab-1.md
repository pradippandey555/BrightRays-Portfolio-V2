# Lab 1 Beginner: Git and GitHub repository basics

Level: Beginner
Estimated time: 60 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a repo
- Commit files
- Push to GitHub

## 2. Free tools and prerequisites
- Git
- GitHub free account

## 3. Setup
1. Install Git.
2. Create a free GitHub account.
3. Configure git user.name and user.email.

## 4. Scenario and architecture
Create a local repo devops-lab1 with a README and push it to GitHub.

## 5. Step-by-step procedure
1. Run: mkdir devops-lab1 && cd devops-lab1
2. Run: git init
3. Create README.md with a project title.
4. Run: git add README.md
5. Run: git commit -m "Initial lab commit"
6. Create an empty GitHub repository named devops-lab1.
7. Add the remote and run: git push -u origin main

## 6. Expected results
- The GitHub repo shows the README.
- git log shows the commit.

## 7. Verification
1. Open the repo in the browser.
2. Run: git status

## 8. Troubleshooting
- **Push rejected:** Pull first or confirm the remote URL.
- **Auth failed:** Use a GitHub personal access token or SSH key.

## 9. Cleanup
1. Keep the repo for later labs.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install Git from https://git-scm.com
2. Create a free GitHub account.
3. Install Docker and confirm with: docker run --rm hello-world
4. Install Python 3 and confirm with: python3 --version
5. Download the free Terraform CLI from HashiCorp and confirm with: terraform version
6. Create a GitHub personal access token or SSH key for pushes.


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
