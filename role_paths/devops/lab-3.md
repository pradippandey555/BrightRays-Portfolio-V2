# Lab 3 Intermediate: GitHub Actions CI

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Add a workflow
- Run tests on push
- Read the Actions log

## 2. Free tools and prerequisites
- GitHub repo
- GitHub Actions

## 3. Setup
1. Use the devops-lab1 or a new repo.
2. Add a tiny Python test file.

## 4. Scenario and architecture
Create .github/workflows/ci.yml that checks out the repo, sets up Python, and runs pytest or python -m unittest.

## 5. Step-by-step procedure
1. Create tests/test_sample.py with a simple assertion.
2. Create the workflow file with on: push and a ubuntu-latest job.
3. Commit and push.
4. Open the Actions tab.
5. Wait for the workflow to finish.
6. Open the job log and confirm the test ran.

## 6. Expected results
- The workflow appears in Actions.
- The job succeeds.

## 7. Verification
1. Confirm the latest run is green.
2. Screenshot the log line that ran the test.

## 8. Troubleshooting
- **Workflow missing:** Confirm the file path is .github/workflows/ci.yml.
- **Test fails:** Fix the assertion and push again.

## 9. Cleanup
1. Keep the workflow enabled.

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
