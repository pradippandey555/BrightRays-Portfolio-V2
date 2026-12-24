# Lab 4 Intermediate: OIDC client and login flow

Level: Intermediate
Estimated time: 90 minutes
Cost: free resources only
Author: Pradip Pandey

## 1. Objectives
- Create an OIDC client
- Start a tiny local app
- Observe the login redirect

## 2. Free tools and prerequisites
- Keycloak
- Python 3

## 3. Setup
1. Install Python 3.
2. Keep Keycloak running.

## 4. Scenario and architecture
Create client soc-portal and use a local redirect URI to understand the login flow. A full app is optional; the required outcome is a working client configuration and a documented authorization request.

## 5. Step-by-step procedure
1. Create client soc-portal with OpenID Connect.
2. Set valid redirect URI to http://localhost:8000/*
3. Save the client.
4. Copy the realm issuer URL: http://localhost:8080/realms/adelaide-lab
5. Open the OpenID configuration: http://localhost:8080/realms/adelaide-lab/.well-known/openid-configuration
6. Record authorization_endpoint and token_endpoint.
7. Build the authorization URL with client_id=soc-portal and redirect_uri=http://localhost:8000/callback
8. Open the URL, log in as pradip.analyst, and observe the redirect.

## 6. Expected results
- OIDC discovery document loads.
- Login redirects back to the local callback URI.

## 7. Verification
1. Confirm the client is confidential or public as documented.
2. Save the discovery JSON screenshot.

## 8. Troubleshooting
- **Invalid redirect:** Match the redirect URI exactly.
- **Discovery 404:** Check the realm name.

## 9. Cleanup
1. Keep the client for the capstone.

## 10. Portfolio evidence
Save screenshots of the verification commands, a short architecture note, and the cleanup confirmation. These artefacts are what a recruiter or assessor can review.

## Appendix A. Free tool installation
1. Install Ubuntu or use WSL2.
2. Install Docker: sudo apt update && sudo apt install -y docker.io
3. Start Docker: sudo systemctl enable --now docker
4. Add your user to the docker group and sign out and back in.
5. Confirm Docker with: docker run --rm hello-world
6. Pull Keycloak only when Lab 1 asks for it. No paid identity tenant is required.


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
