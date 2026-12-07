# INCLUDE ME 4US CBO website

Static multi-page site (HTML/CSS/JS, no build on the server) for INCLUDE ME 4US CBO, a Kenyan community-based organisation helping children understand governance, know their rights and take part in decisions that affect them.

- Pages: `index.html`, `about.html`, `what-we-do.html`, `get-involved.html`, `contact.html`, `404.html`
- Edit contact, donation and social details in the CONFIG block of `tools/build.py`, then run `python3 tools/build.py` and commit.
- `PUBLIC = False` keeps search engines away (noindex + robots.txt) until guardian consent for the children's photos and video is confirmed.
- Vercel: import the repo, Framework "Other", no build command, output = root.
- cPanel: upload the zip to `public_html` and Extract (`.htaccess` forces https).

Powered by [Ivula Technologies](https://ivulatechnologies.com).
