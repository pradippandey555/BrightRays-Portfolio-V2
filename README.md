# Pradip Pandey Portfolio

Recruiter-ready Flask portfolio targeting SOC Analyst, Cloud Security, and Cybersecurity/IT Analyst roles.

## Local run

```bash
python3 -m pip install -r requirements.txt
python3 app.py
```

The site listens on `http://127.0.0.1:5000`. Azure App Service uses Python 3.11 and:

```bash
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

## Optional environment variables

- `SECRET_KEY`
- `MAIL_USERNAME` / `MAIL_PASSWORD` for the community support form
- `SHODAN_API_KEY` for optional terminal lookups

The Cyber Agent Terminal still works when these values are unset.

## Job Role Paths

`/paths` contains eight tracks: CCNA, Cybersecurity, Cloud, Administration, IAM, DevOps, Linux, and ICT Analyst. Each track has a fundamentals guide and five hands-on labs. Every document is readable at `/paths/<slug>/<doc>` and downloadable at `/paths/<slug>/<doc>/pdf`.
