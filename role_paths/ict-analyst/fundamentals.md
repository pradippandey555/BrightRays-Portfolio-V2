# ICT Analyst: Learning by Doing

Role path: ICT Analyst
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
An ICT analyst turns a messy request into a testable requirement and a number that can be defended. Write the query, then check the total. Priority is impact times urgency.

## Setup before Tier 1
1. Install Python 3 and confirm `python3 --version`.
2. Confirm SQLite with `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`.
3. Create folder `ict-labs`.
Expected output: Python and SQLite versions print.

## Tier 1: Beginner (Do It First)

### Exercise 1: Write a requirement
Why it matters: "make it faster" cannot be tested.
Do this: write FR-01 as a pass/fail statement, for example "A ticket export completes in under 10 seconds for 1,000 rows."
Expected output: a reviewer can test it.

### Exercise 2: Create a table
Why it matters: analyst work starts with a known row count.
Do this: create SQLite table `tickets` with columns `id`, `category`, `status`, `opened_at`. Insert three rows.
Expected output: `SELECT COUNT(*) FROM tickets;` returns `3`.

### Exercise 3: Group counts
Why it matters: managers ask "how many of each".
Do this: `SELECT category, COUNT(*) FROM tickets GROUP BY category;`
Expected output: each category has a count.

### Exercise 4: SQLBolt warm-up
Why it matters: joins and filters are interview basics.
Do this: complete SQLBolt lessons 1 to 6 at https://sqlbolt.com/.
Expected output: each lesson query returns the expected rows.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Filter open tickets
Why it matters: closed tickets inflate the backlog.
Do this: `SELECT * FROM tickets WHERE status = 'open';`
Expected output: closed tickets are excluded.

### Exercise 2: Python report
Why it matters: the script total must match SQL.
Do this: write `report.py` that prints total and open counts.
Expected output: the numbers match SQL.

### Exercise 3: Process map
Why it matters: a step with no owner will stall.
Do this: list each step of ticket intake and one owner.
Expected output: no step has a blank owner.

### Exercise 4: Incident versus request
Why it matters: ITIL language appears in analyst ads.
Do this: classify four fictional items as incident, problem, change, or request, with impact and urgency.
Expected output: each item has a type and a priority.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Dashboard check
Why it matters: a chart that does not match SQL is a false report.
Do this: build a Power BI or spreadsheet chart of ticket counts. Compare chart totals with the SQL count.
Expected output: the totals match.

### Exercise 2: Recommendation memo
Why it matters: a chart without a decision is unfinished.
Do this: write problem, evidence, option, risk, next step.
Expected output: the memo cites the query result.

### Exercise 3: API check
Why it matters: analysts often verify a service with a request, not a screenshot of a homepage.
Do this: in Postman or with `curl -i https://httpbin.org/get`, record status code and one JSON field.
Expected output: status `200` and the field are recorded.

### Exercise 4: Gap note
Why it matters: security-flavoured analyst work maps evidence to a framework.
Do this: map one control gap to Essential Eight or ASD Essentials.
Expected output: the note names the framework and the evidence gap.

### Exercise 5: Broken total break-fix
Why it matters: duplicate rows and wrong filters are common analyst faults.
Do this: insert a duplicate ticket, show the inflated count, then fix the query or the data.
Expected output: the corrected total matches the unique ticket list.

## Job tables you use while doing the work
| Workflow | Do this |
|---|---|
| BA | Elicit, analyse, document, communicate, validate |
| ITIL | Separate incident, problem, change, request |
| SQL | Filter, group, join, then check the total |
| Evidence | Requirement, query, chart, recommendation |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): Python, SQL, and data analysis practice.
- [SQLBolt](https://sqlbolt.com/): interactive SQL lessons.
- [Microsoft Learn Power BI](https://learn.microsoft.com/en-us/training/powerplatform/power-bi): free Power BI modules.
- [Postman Learning Center](https://learning.postman.com/): API testing lessons.
- [roadmap.sh](https://roadmap.sh/): data and business analyst roadmaps.
- [freeCodeCamp News](https://www.freecodecamp.org/news/): free tutorials.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish the requirement, the SQL, the matching total, and the recommendation. Use fictional ticket data only.
