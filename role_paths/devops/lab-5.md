# Lab 5 Advanced Capstone: Build, test, and scan pipeline

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Build the image in CI
- Run tests
- Add a free security check
- Document the pipeline

## 2. Free tools and prerequisites
- GitHub Actions
- Docker

## 3. Setup
1. Use the Lab 2 app and Lab 3 workflow as the starting point.

## 4. Scenario and architecture
Extend CI to install dependencies, run tests, build the Docker image, and run a free check such as pip-audit or a simple Dockerfile lint. Publish the pipeline notes.

## 5. Step-by-step procedure
1. Add requirements or keep the standard library app.
2. Update the workflow to run tests first.
3. Add a docker build step.
4. Add a free audit step such as python -m pip install pip-audit && pip-audit || true if dependencies exist.
5. Push and watch the Actions run.
6. If a step fails, fix it and push again.
7. Write devops-lab5-pipeline.md describing each stage and the rollback plan.

## 6. Expected results
- CI runs test and build stages.
- The pipeline note explains each stage.

## 7. Verification
1. Confirm the latest Actions run includes the new steps.
2. Save the successful run URL.

## 8. Troubleshooting
- **Docker build fails in CI:** Check Dockerfile paths.
- **Audit tool missing:** Install it in the workflow before running it.

## 9. Cleanup
1. Keep the repo public or private as you prefer.
2. Do not store secrets in the workflow file.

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
