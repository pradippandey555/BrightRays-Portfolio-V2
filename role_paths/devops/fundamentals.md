# DevOps: Learning Fundamentals for Beginners

Role path: DevOps
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
DevOps work is practical. A junior DevOps engineer commits a small change, lets CI run tests, builds a container, and records how to roll the change back.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
DevOps is a kitchen line. Git is the recipe book, CI is the taste test, and the container is the packed meal that should taste the same everywhere.

Read this guide once before Lab 1. Then keep it open while you work. If a lab step uses a word you do not know, come back to the glossary.

## 3. Learning outcomes
After this guide you should be able to:
- Explain the role in two or three plain sentences.
- Install or open the free tools listed below.
- Use the starter commands or clicks without guessing.
- Avoid the common beginner mistakes.
- Answer the entry-level interview questions.
- Follow the six-week roadmap and tick the readiness checklist.

## 4. Core concepts from scratch
DevOps is a kitchen line. Git is the recipe book, CI is the taste test, and the container is the packed meal that should taste the same everywhere.

Work through these ideas slowly:
- Repository: A project folder tracked by Git.
- Commit: A saved snapshot of changes.
- Remote: The GitHub copy of the repository.
- CI: Continuous integration, usually automated tests on push.
- Workflow: A GitHub Actions file that defines jobs.
- Image: A packaged container filesystem.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **Repository:** A project folder tracked by Git.
- **Commit:** A saved snapshot of changes.
- **Remote:** The GitHub copy of the repository.
- **CI:** Continuous integration, usually automated tests on push.
- **Workflow:** A GitHub Actions file that defines jobs.
- **Image:** A packaged container filesystem.
- **Container:** A running instance of an image.
- **Dockerfile:** The recipe used to build an image.
- **IaC:** Infrastructure as code.
- **Plan:** A Terraform preview of changes.
- **Secret:** A password or token that must not be committed.
- **Rollback:** The steps used to undo a bad change.

## 6. Essential tools and free download links
- **Git:** Free version control. Download or sign up at https://git-scm.com/downloads
- **GitHub:** Free repository hosting and Actions. Download or sign up at https://github.com
- **Docker:** Free container engine. Download or sign up at https://docs.docker.com/get-docker/
- **Terraform:** Free infrastructure-as-code CLI. Download or sign up at https://developer.hashicorp.com/terraform/install

Create one notes folder before Lab 1. Save screenshots with names such as `devops-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `git status` — Show changed files.
- `git commit -m "message"` — Save a snapshot.
- `docker build -t lab .` — Build an image from a Dockerfile.
- `terraform plan` — Preview infrastructure changes.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Committing passwords or tokens.
- Pushing to the wrong branch.
- Building a container without checking the port mapping.
- Running terraform apply without reading the plan.
- Leaving test containers running after the lab.

## 9. Entry-level interview questions and model answers
**Q: What is a commit?**

A: A saved snapshot of repository changes with a message.

**Q: Why use CI?**

A: It runs the same checks every time code is pushed.

**Q: What is a container?**

A: A running package of an app and its runtime.

**Q: What does terraform plan show?**

A: The resources Terraform intends to create, change, or destroy.

**Q: Where should secrets live?**

A: In a secret store or local environment file, never in Git.

**Q: What is a rollback?**

A: A planned way to return to the last known good version.

## 10. Six-week free-resource study roadmap
1. Week 1: Install Git and push the first repository.
2. Week 2: Dockerise a tiny Python app.
3. Week 3: Add a GitHub Actions test workflow.
4. Week 4: Use Terraform with the local Docker provider.
5. Week 5: Complete the build, test, and scan pipeline.
6. Week 6: Break the pipeline on purpose, then restore it.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can commit and push a repository.
- I can build and run a container.
- I can read a GitHub Actions log.
- I can run terraform plan, apply, and destroy.
- I can explain how I would roll back a bad change.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
## Employer knowledge: DevOps and DevSecOps
Git clone, branch, commit, pull request, protected branches, `.gitignore`.

GitHub Actions: workflows, jobs, steps, secrets, environments.

Docker: image versus container, Dockerfile, `docker run`, `docker ps`, `docker logs`.

Terraform: `init`, `plan`, `apply`, state.

Shift-left tools: Gitleaks, Dependabot, `pip-audit`, Trivy, Semgrep awareness, SBOM awareness, OWASP Top 10, STRIDE.

Australian junior ads often ask for Linux CLI, Python or Bash, networking basics, CI troubleshooting, and runbooks. AWS Cloud Practitioner is sometimes listed as desirable. This path does not claim that certification.
