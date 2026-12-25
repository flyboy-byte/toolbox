# local-artifact

Pages like Claude Artifacts, but on your own computer. One Python file (standard library only) opens your default browser and
shows a Markdown file, an HTML page, or a decision slideshow. Nothing is uploaded, and the page can live in your git repo.

```bash
scripts/page.py                     # this project's status page
scripts/page.py notes.md            # Markdown, styled, reloads as you edit
scripts/page.py mockup.html         # an HTML page with its pictures and scripts
scripts/page.py --ask deck.json     # tap through decisions; the answers come back as JSON
scripts/page.py notes.md --html out.html   # one file to send to someone
```

It works without an AI agent. The slideshow format is in [SKILL.md](SKILL.md). It replaces the older `decision-slideshow` skill,
which needed hosted artifacts.

**Safety:** it listens on 127.0.0.1 only, shows only pages and pictures inside the project (never hidden files), refuses requests
made in another site's name, and stops ten minutes after the last tab closes. An HTML page's own scripts do run, as in any browser.

## Install
`python3 skills/install.py local-artifact` links it for Claude Code, Codex and Gemini and adds the hooks: a one-line pointer when a
message sounds like a page, and when an agent is about to publish a hosted artifact. They never block anything.
