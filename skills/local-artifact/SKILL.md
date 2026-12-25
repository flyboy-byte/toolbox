---
name: local-artifact
description: Show anything visual as a page on this computer instead of a hosted artifact - a status board, dashboard, report, plan, comparison, diagram, mockup, explainer, or a decision slideshow that collects the user's picks. One Python file opens the default browser; nothing is uploaded and the page can be committed to git. Use whenever you would make an artifact or web page, when the user says artifact, page, dashboard, board, slideshow, slides, visual, chart, diagram, mockup, "show me", "lay it out", "side by side", "open it in my browser" or "where are we" and wants to look rather than read, and whenever you need two or more decisions from them.
---

# Local artifact

`scripts/page.py` (in this skill's folder) shows a file in the default browser. Standard library only, 127.0.0.1 only. The page
reloads when the file changes, so edit the file and the user sees it. Run it in the background; it stops by itself when the tab is closed.

| You have | Run |
|---|---|
| A project's status | `page.py` in the project: shows `docs/STATUS.md`, `STATUS.md`, `PLAN.md` or `README.md` |
| Something to read | `page.py FILE.md` |
| Something to look at or use | `page.py FILE.html` |
| Two or more decisions to get | `page.py --ask DECK.json` |
| A user who is not at this computer | `page.py FILE --html OUT.html`, then send that file |

Publish a hosted artifact only when the user asks for one, or for a link to share.

## Pick the smallest thing that works
- **Markdown first.** The project's own page is then also the web page, and there is no copy to keep true.
- A table whose first header cell is empty becomes one card per column. "3 of 8" in a row named Goal or Progress draws a bar.
- Write HTML when looking beats reading: layouts, diagrams, before and after, anything interactive. Keep it in the project if it will
  be used again (it can be committed), otherwise in the scratch folder. Pictures and scripts beside it load by relative path.
- Check private details before committing a page: a local page becomes public the moment it's pushed.

## Making a good page
- One screen, one idea. The answer is the biggest thing on it. Cut until it hurts.
- Plain words. No status codes, internal names or file paths unless the reader uses them.
- Three to five things side by side at most, same shape each, so the eye can compare.
- Readable on a phone and in dark mode; colour carries meaning, not decoration.
- Look at it yourself before saying it's done: open it, or take a headless screenshot.

## Decision slideshow
For one question, just ask. For several, make a deck: one decision per slide, a picture when it helps, a recommendation.

```json
{"title": "Enclosure", "slides": [
  {"id": "lid", "q": "How should the lid close?", "context": "Both print without supports.",
   "image": "lids.png", "recommended": 0,
   "options": [{"label": "Screws", "note": "Four M3, opens often"}, {"label": "Snap fit", "note": "No parts, wears out"}]},
  {"id": "screws", "q": "Which screws?", "when": {"lid": [0]}, "options": ["M3", "M2.5"]}
]}
```

- `when` shows a slide only after a matching earlier pick (option numbers count from 0). `svg` takes a drawn picture instead of `image`.
- Two to four options, short labels, and a real difference between them. Make the mockups if they don't exist.
- Only ask what is really theirs to decide. Choose the rest yourself and mention it.
- Run it in the background. Finish prints the answers as JSON and ends the program, which is your signal. Picks are also saved as they
  tap, in `DECK.answers.json`. Then act on every answer and note, and say what you did.
