# Manta Institute for Mathematics — website

Source for https://www.mantainstitute.org, hosted on AWS. A push to `main` publishes it in a few minutes (`.github/workflows/aws.yml`). GitHub Pages still builds a copy as a fallback.

- Plain static HTML/CSS — no build step needed to serve.
- `build.py` regenerates the pages from one template (shared header/footer).
- `CNAME` belongs to the GitHub Pages fallback; don't delete it.
- Old Squarespace URLs redirect via small stub pages (e.g. `about-the-founder.html`).
- `mantaai.json` holds everything that changes on `/mantaai` (news, application status and course counts). Edit it, run `python3 build.py`, and commit.
- `content.json` is the approved public wording shared with the chatbot, application and emails. It is a copy of `marketing/content.json` in the private repository `mantaai-apps`. Change the master there and copy it here unchanged; never edit it here.
