# Identity and Access Management: Learning Fundamentals for Beginners

Role path: Identity and Access Management
Audience: true beginners and career switchers
Cost: free tools only
Author: Pradip Pandey
Estimated reading time: 35 to 45 minutes

## 1. What is this role and a day in the life
Identity and Access Management work is practical. A junior IAM analyst creates accounts, assigns the smallest useful role, reviews who still has access, and records every change.

You do not need to know every tool on day one. You do need to follow a procedure, check the result, and write down what happened.

## 2. Plain-English starting point
Identity is a building pass. Authentication checks the pass is real. Authorisation decides which doors that pass can open.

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
Identity is a building pass. Authentication checks the pass is real. Authorisation decides which doors that pass can open.

Work through these ideas slowly:
- Identity: A person or workload that can sign in.
- Authentication: Proof that the identity is genuine.
- Authorisation: The actions an identity is allowed to perform.
- Realm: A Keycloak tenant that holds users, roles, and clients.
- Role: A named set of permissions.
- Group: A collection of users that can share roles.

A useful habit is to say the idea out loud, then prove it with one command or one screenshot.

## 5. Glossary
- **Identity:** A person or workload that can sign in.
- **Authentication:** Proof that the identity is genuine.
- **Authorisation:** The actions an identity is allowed to perform.
- **Realm:** A Keycloak tenant that holds users, roles, and clients.
- **Role:** A named set of permissions.
- **Group:** A collection of users that can share roles.
- **Least privilege:** The minimum access needed.
- **OIDC:** OpenID Connect, a login protocol used by web apps.
- **Client:** An application registered with the identity server.
- **MFA:** Multi-factor authentication.
- **Access review:** A check of who still needs which access.
- **Break-glass account:** An emergency admin account stored offline.

## 6. Essential tools and free download links
- **Docker:** Free container engine. Download or sign up at https://docs.docker.com/get-docker/
- **Keycloak:** Free identity server run as a container. Download or sign up at https://www.keycloak.org/downloads

Create one notes folder before Lab 1. Save screenshots with names such as `iam-lab1-verify.png`.

## 7. Commands and clicks cheat sheet
Copy these examples only inside your own lab:
- `docker ps` — List running containers.
- `docker logs keycloak` — Read Keycloak startup logs.
- `docker stop keycloak` — Stop the lab identity server.

If a command fails, read the error, check spelling, and confirm you are in the correct folder or device.

## 8. Common beginner pitfalls
- Giving every lab user the admin role.
- Leaving the Keycloak console open to the internet.
- Using a temporary password and then being unable to log in.
- Creating a client with a redirect URI that does not match exactly.
- Skipping the access review after adding roles.

## 9. Entry-level interview questions and model answers
**Q: What is the difference between authentication and authorisation?**

A: Authentication proves who you are. Authorisation decides what you may do.

**Q: What is RBAC?**

A: Role-based access control assigns permissions through roles instead of one-off user rights.

**Q: Why review access?**

A: People change jobs, and leftover access becomes risk.

**Q: What is a realm?**

A: A Keycloak container for one set of users, roles, and clients.

**Q: Why use a break-glass account?**

A: It provides emergency admin access if the normal admin path fails.

**Q: What is least privilege?**

A: Give only the access required for the current task.

## 10. Six-week free-resource study roadmap
1. Week 1: Install Docker and start Keycloak.
2. Week 2: Create a realm, users, and a group.
3. Week 3: Assign roles and write an access matrix.
4. Week 4: Register an OIDC client and test login.
5. Week 5: Complete the access-review capstone.
6. Week 6: Repeat the review and explain every role mapping.

Study in short sessions. Finish one lab completely before starting the next.

## 11. Readiness checklist
- I can start Keycloak with Docker.
- I can create a user and group.
- I can assign one role and prove another user does not have it.
- I can read an OIDC discovery document.
- I can write a short access-review report.

If any box is still unclear, repeat the matching lab before the capstone.

## 12. Safe lab rules
- Practise only on systems you own or on isolated lab networks.
- Never scan, exploit, or sign in to systems you do not have written permission to test.
- Keep cloud labs on free-tier or student credits and delete resources when finished.
- Store passwords in a local notes file. Do not commit secrets to GitHub.

## 13. First action
Complete Step 0 of Lab 1 only after you can open the main tool for this path and save a notes file.
## Employer knowledge: identity and access management
IAM analyst work includes access requests, joiner-mover-leaver, access reviews, and audit reporting.

### Core controls
Least privilege, RBAC, separation of duties, MFA, phishing-resistant MFA, Conditional Access signals and controls, SAML, OAuth 2.0 with PKCE, OIDC.

### Privileged access
PIM eligible versus active roles, just-in-time access, break-glass accounts.

### Free labs
Keycloak, FreeIPA, Entra ID free tier.

### SC-300 alignment
SC-300 covers user identities, authentication and access management, workload identities, and identity governance. This path does not claim the certification.

### Interview scenarios
A manager approved admin rights for an intern. How do you find accounts of people who left? A mover kept old access.
