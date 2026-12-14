# decision-slideshow

A Claude Code skill for collecting several decisions at once. Instead of a list of questions in chat, Claude builds a
slideshow page: one decision per slide, a picture of the options, a recommended pick and a notes box. Later slides
change to match earlier answers, and a Finish button sends the result back to the session.

It needs Claude Artifacts with the database, sampling and comments capabilities. It is instructions only: no scripts.

## Install

```bash
cp -r skills/decision-slideshow ~/.claude/skills/
```

Then ask for something that needs two or more decisions from you.
