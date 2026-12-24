# Lab 4 Intermediate: Python reporting from SQLite

Level: Intermediate
Estimated time: 85 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Query SQLite from Python
- Calculate closure rate
- Write a findings note

## 2. Free tools and prerequisites
- Python 3
- tickets.db

## 3. Setup
1. Have tickets.db from Lab 3.

## 4. Scenario and architecture
Write report.py that prints ticket counts and closure rate, then write a short findings note for the clinic manager.

## 5. Step-by-step procedure
1. Create report.py using sqlite3.
2. Print total tickets, open tickets, and closed tickets.
3. Calculate closure rate as closed / total.
4. Print the top category.
5. Run: python3 report.py > report-output.txt
6. Write findings.md with three observations and two recommendations.

## 6. Expected results
- report-output.txt contains counts and closure rate.
- findings.md has recommendations.

## 7. Verification
1. Re-run the script and confirm the numbers match SQL.
2. Check findings use the actual numbers.

## 8. Troubleshooting
- **Script error:** Print the exception and check column names.
- **Numbers disagree:** Use the same database file in SQL and Python.

## 9. Cleanup
1. Keep the script and findings.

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
