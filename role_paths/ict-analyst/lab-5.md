# Lab 5 Advanced Capstone: Dashboard and recommendation pack

Level: Advanced Capstone
Estimated time: 120 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Visualise ticket trends
- Combine requirements, process, and data
- Present a recommendation

## 2. Free tools and prerequisites
- Power BI Desktop free on Windows, or Python matplotlib
- Previous ICT labs

## 3. Setup
1. Export tickets to CSV: sqlite3 -header -csv tickets.db 'SELECT * FROM tickets;' > tickets.csv

## 4. Scenario and architecture
Build a free dashboard and a two-page recommendation pack for the clinic manager.

## 5. Step-by-step procedure
1. If using Windows, install Power BI Desktop from Microsoft and import tickets.csv.
2. Create a bar chart of tickets by category and a card for open tickets.
3. If Power BI is unavailable, create the same charts with Python matplotlib and save PNG files.
4. Write recommendation-pack.md with problem, evidence, options, and preferred option.
5. Include the future-state process and the closure-rate number.
6. Add implementation next steps and a simple risk.
7. Save dashboard screenshots with the pack.

## 6. Expected results
- A dashboard or chart image exists.
- The recommendation pack cites the data.
- Next steps are listed.

## 7. Verification
1. Confirm the chart totals match SQLite counts.
2. Confirm the pack can be read without opening the database.

## 8. Troubleshooting
- **Power BI unavailable:** Use Python charts; the free requirement is still met.
- **Chart totals wrong:** Refresh the CSV export.

## 9. Cleanup
1. Keep the pack, charts, and CSV.
2. No paid BI licence is required.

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
