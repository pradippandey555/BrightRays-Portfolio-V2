#!/usr/bin/env python3
"""Add unique advanced challenges, portfolio artefacts, and practice links to every lab."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "role_paths"

PRACTICE = {
    "grc": [
        ("ASD / ACSC", "https://www.cyber.gov.au/"),
        ("NIST CSF 2.0", "https://www.nist.gov/cyberframework"),
        ("CIS Controls", "https://www.cisecurity.org/"),
        ("Cloud Security Alliance", "https://cloudsecurityalliance.org/"),
        ("OAIC", "https://www.oaic.gov.au/"),
        ("freeCodeCamp cybersecurity", "https://www.freecodecamp.org/news/tag/cybersecurity/"),
        ("NIST CSF 2.0", "https://www.nist.gov/cyberframework"),
        ("CIS Controls", "https://www.cisecurity.org/"),
    ],
    "ccna": [
        ("Cisco Packet Tracer", "https://www.netacad.com/cisco-packet-tracer"),
        ("Jeremy's IT Lab", "https://www.youtube.com/@JeremysITLab"),
        ("SubnettingPractice", "https://subnettingpractice.com/"),
        ("Wireshark Sample Captures", "https://wiki.wireshark.org/SampleCaptures"),
        ("freeCodeCamp networking", "https://www.freecodecamp.org/news/tag/networking/"),
    ],
    "cybersecurity": [
        ("TryHackMe", "https://tryhackme.com/"),
        ("freeCodeCamp cybersecurity", "https://www.freecodecamp.org/news/tag/cybersecurity/"),
        ("Wireshark Sample Captures", "https://wiki.wireshark.org/SampleCaptures"),
        ("LetsDefend", "https://letsdefend.io/"),
        ("Blue Team Labs Online", "https://blueteamlabs.online/"),
    ],
    "cloud": [
        ("Microsoft Learn Azure", "https://learn.microsoft.com/en-us/training/azure/"),
        ("Microsoft Learn Azure", "https://learn.microsoft.com/en-us/training/azure/"),
        ("AWS Skill Builder", "https://skillbuilder.aws/"),
        ("Microsoft Learn", "https://learn.microsoft.com/en-us/training/"),
        ("Prowler docs", "https://docs.prowler.com/"),
    ],
    "administration": [
        ("Microsoft Learn", "https://learn.microsoft.com/en-us/training/"),
        ("SadServers", "https://sadservers.com/"),
        ("freeCodeCamp Linux", "https://www.freecodecamp.org/news/tag/linux/"),
        ("SadServers", "https://sadservers.com/"),
        ("PowerShell docs", "https://learn.microsoft.com/en-us/powershell/"),
    ],
    "iam": [
        ("Keycloak guides", "https://www.keycloak.org/guides"),
        ("Keycloak guides", "https://www.keycloak.org/guides"),
        ("Microsoft Learn", "https://learn.microsoft.com/en-us/training/"),
        ("OAuth 2.0", "https://oauth.net/2/"),
        ("freeCodeCamp authentication", "https://www.freecodecamp.org/news/tag/authentication/"),
    ],
    "devops": [
        ("GitHub Skills", "https://skills.github.com/"),
        ("Play with Docker", "https://labs.play-with-docker.com/"),
        ("GitHub Skills", "https://skills.github.com/"),
        ("Killercoda", "https://killercoda.com/"),
        ("OWASP DevSecOps Guideline", "https://owasp.org/www-project-devsecops-guideline/"),
    ],
    "linux": [
        ("OverTheWire Bandit", "https://overthewire.org/wargames/bandit/"),
        ("Linux Journey", "https://linuxjourney.com/"),
        ("Killercoda", "https://killercoda.com/"),
        ("SadServers", "https://sadservers.com/"),
        ("freeCodeCamp Linux", "https://www.freecodecamp.org/news/tag/linux/"),
    ],
    "ict-analyst": [
        ("freeCodeCamp Learn", "https://www.freecodecamp.org/learn"),
        ("roadmap.sh", "https://roadmap.sh/"),
        ("SQLBolt", "https://sqlbolt.com/"),
        ("freeCodeCamp Learn", "https://www.freecodecamp.org/learn"),
        ("Microsoft Learn Power BI", "https://learn.microsoft.com/en-us/training/powerplatform/power-bi"),
    ],
}

CHALLENGES = {
    ("grc", 1): (
        "A reviewer finds the Acceptable Use Policy has no owner and the MFA standard is labelled as a guideline. Restore the policy hierarchy so policy, standard, procedure, and guideline are distinct, and every document has ID, owner, version, and review date.",
        "Start with the document control table. A guideline cannot carry a mandatory MFA rule.",
        "Every document has the four control fields, and MFA is a standard under the access control policy.",
        ["policy-suite/", "document-control.csv", "raci.csv", "README.md"],
    ),
    ("grc", 2): (
        "Three Annex A controls are marked Implemented with no evidence, and one excluded control has no justification. Repair the SoA so every row has inclusion or exclusion reasoning and an evidence pointer or a gap.",
        "Filter the SoA for blank justification or blank evidence.",
        "No Implemented row has blank evidence, and every exclusion has a reason.",
        ["soa-workbook.csv", "gap-backlog.csv", "README.md"],
    ),
    ("grc", 3): (
        "Residual scores were lowered with no named control, and one risk above appetite has treatment Accept and no owner. Recalculate inherent and residual scores and write a one-page exception or treatment note.",
        "Compare residual score with inherent score. If residual is lower, a control must be named.",
        "No residual reduction lacks a control, and every above-appetite risk has an owner and treatment.",
        ["risk-register.csv", "heatmap.png", "executive-risk-memo.md"],
    ),
    ("grc", 4): (
        "Two Essential Eight strategies are scored ML2 because a tool was installed, and ASD Essentials is marked fully effective with no evidence. Rescore both frameworks from the fictional evidence pack.",
        "Deployment is not effectiveness. Use the four ASD Essentials ratings only.",
        "Every ML2 claim cites evidence, and every ASD Essentials rating uses an allowed value.",
        ["e8-assessment.csv", "asd-essentials-ratings.csv", "90-day-roadmap.md"],
    ),
    ("grc", 5): (
        "The vendor pack contains a SOC 2 Type I report, no CUEC list, MFA optional, and a 10-day breach notice. Write a conditional approval or reject memo that a procurement manager can use.",
        "Type I is design at a point in time. Missing CUECs means the customer does not know what it must operate.",
        "The memo names report type, CUECs, MFA, data location, breach SLA, and the decision.",
        ["vendor-review.md", "caiq-notes.csv", "decision-memo.md"],
    ),
    ("grc", 6): (
        "The PBC tracker marks MFA as operating-effective from a policy screenshot only. Collect or simulate a user listing, MFA status export, and one failed sample, then rewrite the finding as Criteria, Condition, Cause, Effect, Recommendation.",
        "A policy screenshot is design evidence at best. Operating effectiveness needs a sample.",
        "The finding uses all five fields, and the CAPA tracker has owner and due date.",
        ["pbc-tracker.csv", "evidence/", "audit-finding.md", "capa-tracker.csv"],
    ),
    ("grc", 7): (
        "A fictional mailbox export of payroll data was sent to the wrong recipient. Run the NDB eligibility test, start the 30-day assessment clock, and complete the notification matrix for OAIC, SOCI, and APRA where in scope.",
        "Serious harm is the eligibility test. Record awareness date first.",
        "The assessment states eligible or not eligible, and the matrix has clocks and owners.",
        ["pia.md", "ndb-assessment.md", "notification-matrix.csv"],
    ),
    ("grc", 8): (
        "The board pack claims Essential Eight ML2 from a Lynis install, and the BIA has RTO but no RPO or MTPD. Repair the pack so technical findings map to ISO 27001, Essential Eight, and NIST CSF 2.0, and the BIA is complete.",
        "A tool install is not maturity. RTO without RPO is an incomplete BIA.",
        "The pack has mapped findings, RTO, RPO, MTPD, and a decision the board can take.",
        ["posture-findings.csv", "bia.md", "board-pack.md", "README.md"],
    ),
    ("ccna", 1): (
        "PC1 can ping the switch SVI but not PC2. One host has the wrong mask. Diagnose with `ipconfig` or the PC IP settings and ping only. Fix the mask, then prove both local ping and gateway ping.",
        "If the mask is /25 on one host and /24 on the other, they may not share a subnet.",
        "Both PCs ping each other and the gateway with 0 percent loss.",
        ["ccna-lab1.pkt", "address-table.csv", "ping-success.png"],
    ),
    ("ccna", 2): (
        "VLAN 20 hosts cannot talk to each other. One access port is still in VLAN 1, and the other is in VLAN 20. Use `show vlan brief` only, then fix the port.",
        "Do not start with the router. Read the VLAN table first.",
        "`show vlan brief` shows both ports in VLAN 20, and the hosts ping.",
        ["ccna-lab2.pkt", "show-vlan-brief.png", "README.md"],
    ),
    ("ccna", 3): (
        "Inter-VLAN ping fails. The subinterface is up, but the PC gateway points at the physical router IP instead of the VLAN gateway. Diagnose with `show ip interface brief` and the PC gateway setting.",
        "The PC must use the subinterface IP for its own VLAN.",
        "Cross-VLAN ping succeeds after the gateway is corrected.",
        ["ccna-lab3.pkt", "show-ip-int-brief.png", "gateway-fix.md"],
    ),
    ("ccna", 4): (
        "OSPF neighbours stay in ExStart, and later an extended ACL blocks legitimate DNS. Fix MTU or hello mismatch first, then repair ACL order so DNS works and the denied test still fails.",
        "ExStart often means MTU mismatch. An ACL with deny before permit can black-hole allowed traffic.",
        "`show ip ospf neighbor` shows FULL, DNS succeeds, and the denied flow still fails.",
        ["ccna-lab4.pkt", "ospf-neighbor.png", "show-access-lists.png"],
    ),
    ("ccna", 5): (
        "GUEST can reach the server SSH port, STAFF cannot browse, and NAT translations are empty. Find the ACL, DHCP, or NAT inside/outside fault with show commands, then restore least privilege.",
        "Check `show ip nat translations`, `show access-lists`, and the GUEST ACL order.",
        "STAFF reaches the server, GUEST is limited to DNS and HTTP, and NAT translations appear.",
        ["ccna-lab5-capstone.pkt", "nat-translations.png", "acl-test-results.md"],
    ),
    ("cybersecurity", 1): (
        "The Ubuntu VM can ping the internet because the adapter is bridged. Isolate both VMs on LabNet only, prove they can ping each other, and prove they cannot reach a public IP.",
        "Check adapter 1 in VirtualBox. Bridged mode is the fault.",
        "LabNet ping works. Public ping fails.",
        ["labnet-diagram.png", "ip-a-ubuntu.png", "isolation-test.md"],
    ),
    ("cybersecurity", 2): (
        "The scan output lists a host outside LabNet because the range was too wide. Repeat an authorised scan of the lab range only, and write the open ports with service names.",
        "Confirm the target CIDR before you scan. Never scan public ranges.",
        "The report lists only lab hosts and their open ports.",
        ["nmap-lab-scan.txt", "authorised-scope.md", "README.md"],
    ),
    ("cybersecurity", 3): (
        "The capture looks noisy. A DNS query to an odd domain is hidden in the traffic. Apply `dns`, follow the stream if needed, and write source, query, and why it is suspicious or benign.",
        "Start with `dns` and `http.request`, not the full packet list.",
        "The note names the DNS query, source host, and verdict.",
        ["pcap-triage.md", "dns-filter.png", "README.md"],
    ),
    ("cybersecurity", 4): (
        "The Wazuh rule fires on a planned admin SSH login as well as the attack burst. Tune the rule or add a documented exception, then retest malicious and benign cases.",
        "A detection is unfinished until the benign look-alike is tested.",
        "The malicious case alerts. The benign admin case does not, or the exception is written down.",
        ["wazuh-rule.xml", "true-positive.png", "benign-test.md"],
    ),
    ("cybersecurity", 5): (
        "The incident note says 'possible brute force' with no Event ID, logon type, or timeline. Rebuild the case with evidence, competing explanations, and a Tier 2 handover.",
        "Use the handover template: alert ID, time, user, host, IP, evidence, verdict, next action.",
        "A reviewer can accept or reject the verdict from the handover alone.",
        ["timeline.csv", "evidence/", "handover.md"],
    ),
    ("cloud", 1): (
        "The resource group was created in the wrong region and has no owner tag. Move or recreate it in `australiaeast`, add the tag, then delete it and prove cleanup.",
        "Azure resource groups cannot change region in place. Recreate, then delete.",
        "`az group exists` is false after cleanup, and the screenshot shows the tag before delete.",
        ["az-group-create.txt", "cleanup-proof.txt", "README.md"],
    ),
    ("cloud", 2): (
        "SSH is allowed from `0.0.0.0/0`. Restrict the NSG to your public IP, prove SSH from your IP, and prove a wrong source would be denied.",
        "Read the NSG rule source before you test SSH.",
        "The rule source is your IP, and the open-to-world rule is gone.",
        ["nsg-rule.png", "ssh-success.png", "README.md"],
    ),
    ("cloud", 3): (
        "The VM is running but SSH times out. The NSG or public IP association is wrong. Diagnose with Azure CLI or portal, fix one setting, and stop the VM after the test.",
        "Check public IP, NSG, and `az vm get-instance-view` before rebuilding the VM.",
        "SSH works, then the VM is stopped or deleted.",
        ["vm-diagnose.txt", "ssh-session.png", "cleanup.md"],
    ),
    ("cloud", 4): (
        "A lab user has Contributor on the subscription. Reduce the assignment to the smallest scope that still allows the required storage read, then prove a denied write.",
        "List role assignments first. Scope is as important as the role name.",
        "The allowed read works, the write fails, and the assignment is not subscription-wide Contributor.",
        ["role-assignment.txt", "denied-write.png", "least-privilege.md"],
    ),
    ("cloud", 5): (
        "Activity Log shows a public storage change, and a leftover disk still exists after the VM delete. Close the finding, delete leftovers, and write the cost and exposure note.",
        "List disks, public IPs, and storage accounts after the VM is gone.",
        "No lab resource remains, and the note cites the Activity Log entry.",
        ["activity-log.txt", "leftover-check.txt", "cleanup-proof.md"],
    ),
    ("administration", 1): (
        "The helpdesk user can run every sudo command. Remove full sudo, keep only the intended rights, and prove `id` and `sudo -l` match the checklist.",
        "Read `sudo -l` as the helpdesk user, not as root.",
        "The user exists, group membership is correct, and sudo is least privilege.",
        ["id-helpdesk.txt", "sudo-l.txt", "admin-checklist.md"],
    ),
    ("administration", 2): (
        "nginx is installed but the health check fails. The service is stopped or the port is wrong. Read `systemctl status` and `journalctl` before restarting, then restore the service.",
        "Do not reinstall first. Read status and the last 20 log lines.",
        "Status is active and the local HTTP check succeeds.",
        ["systemctl-status.txt", "journalctl-nginx.txt", "health-check.md"],
    ),
    ("administration", 3): (
        "`intranet.lab.local` resolves to the wrong address after a hosts-file edit. Fix the entry, prove `getent hosts`, and write the backout line.",
        "Check `/etc/hosts` for a duplicate or stale line.",
        "The name resolves to the intended address, and the backout is documented.",
        ["hosts-snippet.txt", "getent-hosts.txt", "change-note.md"],
    ),
    ("administration", 4): (
        "The backup archive exists, but restore fails because the archive was created from the wrong folder. Recreate the backup, restore to a second path, and compare hashes.",
        "List the archive with `tar -tzf` before you trust it.",
        "Restored file hashes match the originals.",
        ["backup.tgz.listing.txt", "sha256-compare.txt", "restore-note.md"],
    ),
    ("administration", 5): (
        "The departmental share is mode 777, a non-member can write, and there is no restore test. Harden to 770, prove the denied write, and restore one file from backup.",
        "Test as the non-member. Do not test only as the owner.",
        "Non-member write fails, member write works, and restore hashes match.",
        ["ls-ld-share.txt", "denied-write.txt", "restore-hash.txt"],
    ),
    ("iam", 1): (
        "Keycloak is published on all interfaces. Bind it to localhost, prove the console still opens locally, and prove the container logs show a clean start.",
        "Read `docker ps` port mapping. `0.0.0.0:8080` is the fault.",
        "The console opens on localhost, and the port is not published to the LAN.",
        ["docker-ps.txt", "keycloak-login.png", "localhost-only.md"],
    ),
    ("iam", 2): (
        "User `analyst1` can sign in but is missing from `soc-team`, and a leftover test user remains enabled. Repair group membership and disable the leftover user.",
        "Open the group members list and the user list. Do not assume the create click worked.",
        "The group shows `analyst1`, and the leftover user cannot sign in.",
        ["realm-users.png", "group-members.png", "leaver-test.md"],
    ),
    ("iam", 3): (
        "`analyst1` received realm-admin during testing. Remove admin, leave only `soc-analyst`, and prove the denied admin action.",
        "Check effective roles, not only the last role you clicked.",
        "Admin action is denied, and the intended role remains.",
        ["effective-roles.png", "denied-admin.png", "least-privilege.md"],
    ),
    ("iam", 4): (
        "OIDC login fails because the redirect URI does not match exactly. Fix the client redirect URI, complete one login, and save the discovery document fields.",
        "Compare the app redirect URI with the client setting character by character.",
        "Login succeeds, and the discovery document lists authorization and token endpoints.",
        ["oidc-discovery.json", "login-success.png", "redirect-uri.md"],
    ),
    ("iam", 5): (
        "The access review missed a break-glass account that was used for daily admin. Remove daily use, document offline storage and review, and re-export the review.",
        "Search for admin roles first. Break-glass must be unused and reviewed.",
        "The second export shows no daily break-glass use, and the emergency note is complete.",
        ["access-review-before.csv", "access-review-after.csv", "break-glass-note.md"],
    ),
    ("devops", 1): (
        "A `.env` file with a fake token was committed. Remove it from the latest tree, add `.gitignore`, rotate the fake token, and prove `git log` no longer needs the secret to build.",
        "Deleting the file now does not remove it from history. For this lab, remove it from the tree and document that a real incident would need history rewrite and rotation.",
        "`.env` is ignored, the fake token is rotated in the note, and the repo builds.",
        ["gitignore.png", "git-log.txt", "secret-incident-note.md"],
    ),
    ("devops", 2): (
        "The container exits immediately. `docker logs` shows the app bound to localhost inside the container. Fix the bind address or port publish, rebuild, and prove the page loads.",
        "Read `docker logs` and `docker ps -a` before rewriting the app.",
        "The container stays up and the published port returns the app text.",
        ["Dockerfile", "docker-logs.txt", "curl-success.txt"],
    ),
    ("devops", 3): (
        "CI is red because the workflow runs from the wrong path and the test command is misspelled. Read the Actions log, fix the workflow, and get a green run.",
        "Open the failed job log. The first error is usually the path or command.",
        "The next Actions run is green.",
        ["ci.yml", "red-run.png", "green-run.png"],
    ),
    ("devops", 4): (
        "`terraform apply` was run with no plan review, and the container name now clashes. Destroy the lab resource, run `plan`, then `apply`, and save both outputs.",
        "Never apply a surprise plan. Read the plan for replace or destroy actions.",
        "`terraform plan` is clean after apply, and the container is running.",
        ["terraform-plan.txt", "terraform-apply.txt", "docker-ps.txt"],
    ),
    ("devops", 5): (
        "The pipeline is green but the image scan was skipped, and a high finding is ignored. Add the scan step, fail on the lab finding or record a waiver with owner, and keep the rollback tag.",
        "A green build without the scan step is not a DevSecOps pipeline.",
        "The scan output is saved, the finding has an owner, and the previous image tag is recorded.",
        ["pipeline.yml", "scan-output.txt", "rollback-note.md"],
    ),
    ("linux", 1): (
        "You are in the wrong directory and the lab folder was created under `/tmp`. Move or recreate `~/labs/linux-lab1`, prove `pwd` and `ls -la`, and write the path in the journal.",
        "Run `pwd` before `mkdir`. Relative paths follow the current directory.",
        "`ls -ld ~/labs/linux-lab1` shows the folder in the home tree.",
        ["pwd-ls.txt", "lab-folder.png", "README.md"],
    ),
    ("linux", 2): (
        "A shared folder is mode 777 and `helpdesk` has full sudo. Set least privilege, prove the denied write, and save `ls -ld` plus `sudo -l`.",
        "Test as the unprivileged user. Root can write to 777 and 750 alike.",
        "Mode is no longer 777, and helpdesk cannot write where it should not.",
        ["ls-ld.txt", "sudo-l.txt", "denied-write.txt"],
    ),
    ("linux", 3): (
        "SSH is installed but key login fails and password login still works. Fix permissions on `~/.ssh` and `authorized_keys`, then prove key login.",
        "OpenSSH ignores keys if the home or `.ssh` directory is group-writable.",
        "Key login works. Record `ss -tln | grep 22` as well.",
        ["ssh-key-login.txt", "ssh-dir-perms.txt", "ss-listen.txt"],
    ),
    ("linux", 4): (
        "The cron job never writes the snapshot because the script path is wrong, and ssh.service was stopped during testing. Repair the cron line, start ssh, and prove `crontab -l` plus the snapshot file.",
        "Use absolute paths in cron. Then check `systemctl status ssh`.",
        "The snapshot file updates, and ssh is active.",
        ["crontab-l.txt", "ssh-snapshot.txt", "systemctl-ssh.txt"],
    ),
    ("linux", 5): (
        "Password authentication was disabled before key login was proven, and UFW was enabled before OpenSSH was allowed. Recover access from the console, restore a safe order, and prove key login plus UFW status.",
        "Use the VM console if SSH is locked out. Allow OpenSSH before enabling UFW.",
        "Key login works, password login fails, and `ufw status` shows OpenSSH allowed.",
        ["sshd-config-snippet.txt", "ufw-status.txt", "key-login-proof.txt"],
    ),
    ("ict-analyst", 1): (
        "The requirements brief says 'improve the dashboard' with no acceptance test. Rewrite three requirements as pass/fail statements and add one out-of-scope item.",
        "If a reviewer cannot test it, it is not a requirement.",
        "Each requirement has a pass/fail check, and scope is explicit.",
        ["requirements-brief.md", "acceptance-criteria.csv", "README.md"],
    ),
    ("ict-analyst", 2): (
        "The process map has two steps with no owner and a hidden rework loop. Repair the map so every step has an owner, and mark the current-state delay.",
        "Walk the map as a ticket. Any step you cannot assign is the fault.",
        "No step has a blank owner, and the delay is named.",
        ["current-state-map.md", "owners.csv", "delay-note.md"],
    ),
    ("ict-analyst", 3): (
        "The open-ticket count is inflated by duplicate IDs and a missing status filter. Fix the SQL, show the before and after totals, and export the corrected result.",
        "Run `SELECT COUNT(*)` and `SELECT id, COUNT(*) ... GROUP BY id HAVING COUNT(*) > 1`.",
        "The corrected total matches the unique open tickets.",
        ["tickets.db.sql", "before-after-counts.txt", "open-tickets.csv"],
    ),
    ("ict-analyst", 4): (
        "The Python report total does not match SQL because it counts closed tickets. Fix the script, rerun it, and save both outputs.",
        "Print the SQL count and the script count in the same note.",
        "Python totals match SQL totals.",
        ["report.py", "sql-count.txt", "python-count.txt"],
    ),
    ("ict-analyst", 5): (
        "The dashboard chart total does not match the SQL total, and the recommendation cites no number. Repair the data source, match the totals, and rewrite the memo with evidence.",
        "Check filters on the chart and the query. Then cite the matched total in the memo.",
        "Chart total equals SQL total, and the memo cites that number.",
        ["dashboard.png", "sql-total.txt", "recommendation-memo.md"],
    ),
}

GENERIC_OUTPUT = "The screen or command output matches this step, and no error message appears."
GENERIC_WHY = "this action creates or checks one piece of the lab. Finish it before the next step."


def expected_for(action):
    text = action.lower()
    rules = [
        ("ping", "Ping replies appear, or the lab records the expected failure."),
        ("nmap", "The scan lists only authorised lab hosts or ports."),
        ("show vlan", "The VLAN table lists the intended VLANs and ports."),
        ("show ip interface brief", "Each interface shows the intended IP and up/up or the documented fault."),
        ("show ip ospf neighbor", "The neighbour state is visible, ideally FULL after the fix."),
        ("show access-lists", "The ACL and hit counts are visible."),
        ("show ip nat", "NAT translations appear after inside traffic."),
        ("chmod", "ls -ld shows the intended mode."),
        ("chown", "ls -l shows the intended owner and group."),
        ("systemctl status", "The service state is visible, including active or the failure reason."),
        ("journalctl", "Recent service log lines appear."),
        ("crontab", "The scheduled job is listed."),
        ("ufw", "The firewall status shows the intended rules."),
        ("ss -", "The listening sockets include the expected port."),
        ("docker ps", "The expected container is listed, or the lab records that it exited."),
        ("docker logs", "The container log shows the app output or the error."),
        ("docker build", "The image builds without error."),
        ("terraform plan", "The plan lists the intended create, change, or destroy actions."),
        ("terraform apply", "Apply completes and the resource exists."),
        ("git ", "Git reports the commit, status, or remote result for this step."),
        ("az group", "Azure CLI reports the group create, list, exists, or delete result."),
        ("az ", "Azure CLI returns the resource, rule, or log output for this step."),
        ("select ", "SQLite returns the expected rows or count."),
        ("python3", "The script prints the expected totals or version."),
        ("mkdir", "The new folder exists."),
        ("pwd", "The terminal prints the current directory path."),
        ("ls ", "The listing shows the expected files or mode."),
        ("whoami", "The current username prints."),
        ("sha256", "The hashes are listed and can be compared."),
        ("tar ", "The archive is created or listed without error."),
        ("adduser", "The new user exists."),
        ("id ", "The user and group IDs print."),
    ]
    for needle, output in rules:
        if needle in text:
            return output
    if "screenshot" in text or "save" in text:
        return "The file or screenshot is saved in the lab folder."
    if "create" in text or "write" in text:
        return "The named file or object exists and contains the fields from this step."
    return "The command or click completes, and the lab journal records the actual output."


def improve_lab_text(text):
    lines = text.splitlines()
    last_action = ""
    improved = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("Do this now:"):
            last_action = stripped.split(":", 1)[1].strip()
        elif stripped.startswith("What you are doing:"):
            last_action = stripped.split(":", 1)[1].strip()
        if stripped == f"Expected output: {GENERIC_OUTPUT}" or stripped == "Expected output: Each mapped or scored item has a value and a short reason.":
            line = f"Expected output: {expected_for(last_action)}"
        if stripped == f"Why this step matters: {GENERIC_WHY}":
            line = "Why this step matters: complete this action and check the expected output before the next step."
        improved.append(line)
    return "\n".join(improved) + "\n"


def strip_old_upgrade(text):
    markers = [
        "\n## Practice resource\n",
        "\n## Advanced Challenge\n",
        "\n## GitHub Portfolio Proof Artefact\n",
    ]
    cut = len(text)
    for marker in markers:
        idx = text.find(marker)
        if idx != -1:
            cut = min(cut, idx)
    return text[:cut].rstrip() + "\n"


def upgrade_lab(slug, path):
    index = int(path.stem.split("-")[1])
    text = strip_old_upgrade(path.read_text(encoding="utf-8"))
    text = improve_lab_text(text)
    challenge, hint, verify, artefacts = CHALLENGES[(slug, index)]
    resource_name, resource_url = PRACTICE[slug][index - 1]
    artefact_lines = "\n".join(f"- `{item}`" for item in artefacts)
    text = text.rstrip() + f"""

## Practice resource
Use [{resource_name}]({resource_url}) for extra hands-on practice that matches this lab.

## Advanced Challenge (Break-Fix / Automation / Hardening Drill)
{challenge}

Hint: {hint}

Verification check: {verify}

## GitHub Portfolio Proof Artefact
Publish a folder a hiring manager can check in 30 seconds:
{artefact_lines}
- One screenshot or export of the successful verification.
- One note showing the advanced challenge failure and the fix.
- A README summary: goal, commands or worksheet steps, result, and cleanup.
Do not publish secrets, real personal data, street addresses, or student IDs.
"""
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main():
    count = 0
    missing = []
    for slug in PRACTICE:
        for lab in sorted((ROOT / slug).glob("lab-*.md")):
            index = int(lab.stem.split("-")[1])
            if (slug, index) not in CHALLENGES:
                missing.append(f"{slug}/lab-{index}")
                continue
            upgrade_lab(slug, lab)
            count += 1
    if missing:
        raise SystemExit(f"Missing challenges: {missing}")
    print(f"Upgraded {count} labs")


if __name__ == "__main__":
    main()
