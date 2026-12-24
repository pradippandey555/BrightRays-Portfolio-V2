# Lab 1 Beginner: Stakeholder interview and requirements brief

Level: Beginner
Estimated time: 70 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Identify stakeholders
- Write functional requirements
- Define acceptance criteria

## 2. Free tools and prerequisites
- Text editor
- Optional voice notes

## 3. Setup
1. Create folder ict-lab1.
2. Choose a fictional Adelaide clinic helpdesk scenario.

## 4. Scenario and architecture
The clinic wants a simple ticket intake process for password resets and printer faults.

## 5. Step-by-step procedure
1. List stakeholders: receptionist, nurse, IT support, clinic manager.
2. Write five interview questions.
3. Answer them as if you interviewed the manager.
4. Write five functional requirements, each with an ID such as FR-01.
5. Write three non-functional requirements such as privacy and response time.
6. Write acceptance criteria for FR-01.
7. Save requirements-brief.md

## 6. Expected results
- The brief names stakeholders.
- Each requirement is testable.
- Acceptance criteria exist.

## 7. Verification
1. Review the brief for vague words such as fast or user-friendly.
2. Confirm every FR has an ID.

## 8. Troubleshooting
- **Requirements too vague:** Rewrite them as observable outcomes.
- **Missing stakeholder:** Add anyone who submits or resolves tickets.

## 9. Cleanup
1. Keep the brief for later labs.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install Python 3 and confirm with: python3 --version
2. Confirm SQLite with: python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
3. Install a free editor such as VS Code or use a plain text editor.
4. On Windows, download Power BI Desktop free from Microsoft if you want the desktop dashboard.
5. If Power BI is unavailable, install matplotlib with: python3 -m pip install matplotlib
6. LibreOffice Calc can open the CSV exports at no cost.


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
