# AI Meeting Delegate Documentation

[Open the documentation hub](https://lindawa.github.io/ai-meeting-delegate-docs/).

- [Quickstart](docs/user/quickstart.md): sign in, configure keywords and
  subscribers, enable Webex DM delivery, and delegate a test meeting.
- [User Guide](docs/user/user-guide.md): settings, meeting workflows,
  summary delivery, AI providers, and troubleshooting.
- [Privacy & Trust](docs/user/privacy.md): data processing, recipient boundaries,
  retention, deletion, and responsible use.
- [Support](docs/user/support.md): feedback steps, the product contact, private
  security reporting, and deployment responsibilities.
- [Release Notes](docs/user/release-notes.md): documentation updates kept separate
  from verified application releases.

**Configure and save keywords, subscribers, and DM delivery before delegating.**
Select and review the intended subscribers for each meeting. Summary delivery
and in-app nudges do not replace live keyword alert subscriptions.

Ask your administrator for the application URL. This repository hosts public
documentation, not the application. Screenshots use fictitious example data.

The website follows your device's light/dark appearance automatically, including
changes made while a page is open. No script, cookie, or saved theme preference
is needed. Screenshots retain their original appearance; printed pages use a
light background.

## Maintain the Guides

Requirements: Python 3.11 or later.

```bash
python -m pip install -r docs/user/requirements.txt
python -m unittest discover -s scripts -p "test_user_docs.py"
python scripts/build-user-docs.py
```

Open `_site/index.html` locally. Markdown files are the source for both GitHub
reading and the website. Only the five pages and four allowlisted assets are
published. The builder rejects unapproved links, missing images, and common
private-data patterns. Review all text and screenshots before publication;
automated checks cannot prove an image contains no private information.

The sole authorized real contact is Linda Wang, Product owner and builder,
`lindawa@cisco.com`, with the exact link `mailto:lindawa@cisco.com`. All other real
email addresses and mailto variants, including query strings and fragments,
remain denied. `user@example.com` remains a fictitious example; do not broaden
the contact exception to a domain allowlist.

Release notes must distinguish documentation updates from application releases.
Only verified, released application changes belong in application entries, with
an application version, release date, and New/Fixed sections. Do not fabricate
application history. A documentation build is not evidence of an application
release. The approved verified publisher can update `docs/user/release-notes.md`
and `docs/user/release-history.json` after the corresponding application release
has been independently verified. Keep the reviewed Markdown and JSON history
when present in sync, and run the existing builder and tests before publication.
This does not automatically import release history from other documentation sites.

Pull requests validate the site but cannot deploy it. A push to `main` or a
manual workflow run on `main` publishes the validated artifact through GitHub
Pages. The repository must use **Settings > Pages > Source: GitHub Actions**.

Do not add application code, deployment configuration, credentials, real
meeting content, participant information, or private access instructions here.
