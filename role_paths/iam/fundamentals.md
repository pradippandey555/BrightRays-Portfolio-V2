# Identity and Access Management: Learning by Doing

Role path: Identity and Access Management
Method: hands-on practice from Beginner to Advanced
Cost: free tools only
Author: Pradip Pandey

## Why this matters on the job
An IAM analyst proves who signed in and what they can do. Create the user, assign one role, then test the denied action. SC-300 is a common study target. This path does not claim that certification.

## Setup before Tier 1
1. Install Docker and run `docker run --rm hello-world`.
2. Start Keycloak on localhost only. Follow https://www.keycloak.org/guides.
3. Open the admin console on localhost.
Expected output: hello-world prints, and the Keycloak login page loads on localhost.

## Tier 1: Beginner (Do It First)

### Exercise 1: Create a realm
Why it matters: a realm is the tenant boundary.
Do this: create realm `adelaide-lab`.
Expected output: the realm appears in the console.

### Exercise 2: Create a user
Why it matters: a user with no password test is unfinished.
Do this: create user `analyst1`, set a password, sign in.
Expected output: the user can sign in.

### Exercise 3: Create a group
Why it matters: access is usually granted to groups, not one-off users.
Do this: create group `soc-team` and add `analyst1`.
Expected output: group membership shows the user.

### Exercise 4: Separate authentication and authorisation
Why it matters: a successful login is not permission to administer.
Do this: sign in as `analyst1` and try to open realm admin settings.
Expected output: login works and admin settings are denied.

## Tier 2: Intermediate (Job-Ready Workflows)

### Exercise 1: Assign one role
Why it matters: least privilege is a denied test, not a slogan.
Do this: give `analyst1` role `soc-analyst` only.
Expected output: the user does not have admin roles.

### Exercise 2: Access review
Why it matters: auditors ask for the current list, not the intended list.
Do this: export or screenshot every user, group, and role.
Expected output: the review lists every account, including disabled ones.

### Exercise 3: Disable a leaver
Why it matters: joiner-mover-leaver fails when leavers can still sign in.
Do this: disable a test user and try to sign in.
Expected output: sign-in fails.

### Exercise 4: Mover keeps old access
Why it matters: movers often collect roles.
Do this: add a second role, then remove the old role after a fictional team change.
Expected output: only the new role remains.

## Tier 3: Advanced (Senior and Production-Grade Skills)

### Exercise 1: OIDC discovery
Why it matters: apps break when the issuer or redirect URI is wrong.
Do this: open `http://localhost:8080/realms/adelaide-lab/.well-known/openid-configuration`.
Expected output: JSON lists `authorization_endpoint` and `token_endpoint`.

### Exercise 2: Break-glass note
Why it matters: emergency admin must exist and must not be used for daily work.
Do this: create a disabled or offline-documented emergency admin. Write storage, approval, and review steps.
Expected output: the note says it is not used for daily work.

### Exercise 3: Separation of duties
Why it matters: the person who requests access should not be the only approver.
Do this: write a request, approve, and review path for intern admin rights. Reject standing admin for the intern.
Expected output: the decision denies standing admin and names a time-bound alternative.

### Exercise 4: OAuth and OIDC playground
Why it matters: PKCE and redirect URI mismatches are common app faults.
Do this: read https://oauth.net/2/ and complete one authorization-code walkthrough on paper or in a public playground linked from that site.
Expected output: the note names client, redirect URI, code, and token, with no real secret published.

### Exercise 5: Access review finding
Why it matters: a review with no finding and no close-out is incomplete.
Do this: plant one leftover admin role, find it in the review, remove it, and re-export.
Expected output: the second export no longer shows the leftover role.

## Job tables you use while doing the work
| Control | Hands-on test |
|---|---|
| Least privilege | Denied action fails |
| MFA | Second factor is required for admin |
| Joiner-mover-leaver | Leaver cannot sign in |
| Break-glass | Emergency account is unused and reviewed |
| OIDC | Discovery document matches the client config |

## Best Free Hands-On Learning Resources (Beginner -> Advanced)
- [Microsoft Learn Entra ID / SC-300](https://learn.microsoft.com/en-us/training/): identity modules. This path does not claim SC-300.
- [AWS Skill Builder](https://skillbuilder.aws/): AWS IAM learning.
- [Keycloak guides](https://www.keycloak.org/guides): getting started and server guides.
- [OAuth 2.0](https://oauth.net/2/): OAuth and OpenID Connect reference.
- [freeCodeCamp authentication](https://www.freecodecamp.org/news/tag/authentication/): free auth lessons.
- [freeCodeCamp Learn](https://www.freecodecamp.org/learn): free structured practice.
- [roadmap.sh](https://roadmap.sh/): role roadmaps.

## Lab ramp
Labs 1-2 Beginner, Labs 3-4 Intermediate, Lab 5 Advanced.

## Portfolio rule
Publish realm screenshots with secrets blurred, the denied test, and the access review export. Bind Keycloak to localhost. Do not publish passwords or client secrets.
