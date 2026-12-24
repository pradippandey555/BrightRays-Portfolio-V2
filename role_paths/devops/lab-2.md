# Lab 2 Beginner: Dockerise a tiny Python app

Level: Beginner
Estimated time: 75 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Write a tiny app
- Create a Dockerfile
- Run the container

## 2. Free tools and prerequisites
- Docker
- Python 3

## 3. Setup
1. Install Docker.
2. Create folder devops-lab2.

## 4. Scenario and architecture
Serve a one-line Python HTTP app from a container on port 8000.

## 5. Step-by-step procedure
1. Create app.py that prints hello from devops lab 2 using http.server or Flask if already installed.
2. Create Dockerfile with FROM python:3.11-slim, COPY, and CMD.
3. Run: docker build -t devops-lab2 .
4. Run: docker run --rm -p 8000:8000 devops-lab2
5. Open http://localhost:8000 or curl it.
6. Run: docker images

## 6. Expected results
- The image builds.
- The container responds on port 8000.

## 7. Verification
1. Run: docker ps while the container is running.
2. Confirm curl returns the lab message.

## 8. Troubleshooting
- **Port conflict:** Map 8001:8000.
- **Build fails:** Check Dockerfile filenames and context.

## 9. Cleanup
1. Stop the container.
2. Keep the image for Lab 3 if useful.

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
