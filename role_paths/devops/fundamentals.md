# DevOps: Learning by Doing

Role path: DevOps
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
A junior DevOps engineer commits, lets CI run, and reads the failing log. If the pipeline is red, fix the log line. Shift-left means the secret, dependency, and image checks run before merge.

## Setup before Tier 1
1. Install Git, Docker, and Python 3.
2. Run `git --version && docker --version && python3 --version`.
3. Create a GitHub repository for lab notes.
Expected output: all three version commands print a version.

## Tier 1: Beginner (Do It First)

### Exercise 1: First commit
Why it matters: if it is not in Git, it is not a change record.
Do this: create `README.md`, commit, and push.
Expected output: the file appears on GitHub.

### Exercise 2: Run a container
Why it matters: image and container are different objects.
Do this: write a tiny Dockerfile, `docker build -t lab-app .`, `docker run -d --name lab-app -p 8080:8080 lab-app`.
Expected output: `docker ps` shows the container.

### Exercise 3: Read a log
Why it matters: the container log is the first ticket artefact.
Do this: `docker logs lab-app`.
Expected output: the app output appears.

### Exercise 4: Ignore secrets
Why it matters: a committed token is an incident.
Do this: add `.env` to `.gitignore` and confirm `git status` does not list it.
Expected output: `.env` is untracked.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Add CI
Why it matters: a test that only runs on your laptop is not CI.
Do this: create `.github/workflows/ci.yml` that runs a unit test on push.
Expected output: the Actions run is green.

### Exercise 2: Break the test
Why it matters: you must be able to read a red pipeline.
Do this: make the assertion fail, read the log, then fix it.
Expected output: the next run is green.

### Exercise 3: Terraform plan
Why it matters: `plan` is the review. `apply` is the change.
Do this: run `terraform init` and `terraform plan` for a local Docker resource.
Expected output: the plan lists the resource and does not apply until you say so.

### Exercise 4: Pull request review
Why it matters: protected branches exist so one person cannot silently ship.
Do this: open a pull request from a branch and write one review comment.
Expected output: the PR shows the diff and the comment.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: Secret check
Why it matters: workflows must use secrets storage, not plaintext.
Do this: confirm no token is in the workflow file. If a secret is needed, reference `${{ secrets.NAME }}`.
Expected output: the workflow file contains no live token.

### Exercise 2: Image rebuild
Why it matters: a running container can hide an old image.
Do this: change the app, rebuild, recreate the container, confirm the new output.
Expected output: the container serves the new text.

### Exercise 3: Shift-left scan
Why it matters: dependency and image findings should fail the pipeline, not the customer.
Do this: run `pip-audit` or Trivy against the lab app. Record one finding or a clean result.
Expected output: the scan output is saved. A high finding has an owner.

### Exercise 4: Rollback note
Why it matters: production needs a known last-good commit.
Do this: write the command that returns to the last good commit, such as `git revert` or a redeploy of the previous image tag.
Expected output: the note names the commit or tag and the command.

### Exercise 5: Pipeline break-fix
Why it matters: CI faults are usually path, secret, or dependency issues.
Do this: break the workflow path on purpose, read the Actions log, restore the path.
Expected output: the log names the missing file, and the next run is green.

## Job tables you use while doing the work
| Tool | Commands |
|---|---|
| Git | `clone`, `checkout -b`, `commit`, `push`, pull request |
| Docker | `build`, `run`, `ps`, `logs`, `stop` |
| Terraform | `init`, `plan`, `apply`, `destroy` |
| CI | workflow, job, step, secret, artefact |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [Killercoda](https://killercoda.com/): free Linux, Docker, and Kubernetes labs.
- [freeCodeCamp DevOps](https://www.freecodecamp.org/news/tag/devops/): free DevOps lessons.
- [GitHub Skills](https://skills.github.com/): interactive GitHub courses.
- [Play with Docker](https://labs.play-with-docker.com/): free browser Docker labs.
- [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/): shift-left guidance.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish the green and red pipeline screenshots, the Dockerfile, and the rollback note. Do not publish tokens.
