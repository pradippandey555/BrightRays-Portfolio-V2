# Lab 3 Intermediate: SQLite ticket analysis

Level: Intermediate
Estimated time: 80 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create a tickets table
- Insert sample rows
- Run SQL summaries

## 2. Free tools and prerequisites
- Python 3
- SQLite

## 3. Setup
1. Confirm python3 and sqlite3 are available.

## 4. Scenario and architecture
Analyse a week of fictional helpdesk tickets by category and status.

## 5. Step-by-step procedure
1. Create tickets.db with sqlite3.
2. Create table tickets(id, category, status, opened_at, closed_at).
3. Insert at least 12 sample rows covering password, printer, and network.
4. Run: SELECT category, COUNT(*) FROM tickets GROUP BY category;
5. Run: SELECT status, COUNT(*) FROM tickets GROUP BY status;
6. Run a query for open tickets older than two days.
7. Export the query results to analysis.txt

## 6. Expected results
- The database exists.
- Category and status counts are produced.
- Open-ticket query returns rows.

## 7. Verification
1. Run: sqlite3 tickets.db '.tables'
2. Confirm analysis.txt is not empty.

## 8. Troubleshooting
- **sqlite3 missing:** Install sqlite3 or use Python sqlite3 module.
- **No rows:** Insert the sample data again.

## 9. Cleanup
1. Keep tickets.db for Lab 4.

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
