---
name: "decision-slideshow"
description: "Use whenever you need two or more decisions from the user: build an adaptive visual decision slideshow artifact instead of listing questions in text."
---

# Decision slideshow

Looking is faster than reading when deciding. When you need more than one decision, build a slideshow Artifact instead of writing questions in chat. For one quick question, a normal multiple-choice card is fine.

## Each slide
- One decision per slide, nothing else. Short question as the title, one or two plain sentences of context.
- A visual: real screenshot, mockup of each option side by side, logo, or a drawn SVG diagram or flow. Make the mockups if they don't exist.
- 2 to 4 big tap choices: short label (under 40 characters) plus an optional one-line description. Mark one "Recommended".
- A notes box ("Anything to add or change. Claude reads these and adjusts the slides ahead.").

## The page
- Back / Next buttons, arrow keys, progress bar, "x of N", hash links per slide (#slide-id, #summary).
- Summary slide at the end: each question, the pick (or "Not answered"), the note, a button to jump back, and a list of skipped slides with why.
- A big "✓ Finish and send to Claude" button on the summary, so the user never has to type "done". Declare the full `comments` capability (`comments: {}`). On click: flush pending notes, write db `status/finish` ({at, answered, total}), then `const c=await claude.use('comments')`; if `await c.canSendToClaude()` allows it, call `c.sendToClaude({anchor: await c.anchorFor(button), text: 'Finished the decision slideshow (N of M answered). Please read my saved answers and notes and act on them.'})`. That comment wakes the chat that published the artifact (publishing arms it; use the `watch` tool if another chat published it). Show "Sent to Claude"; if it fails, tell the user to type "done" in the thread instead.
- Save as the user taps: declare the `db` capability; collection `answers`, doc id = slide id, fields `choice` (index), `note`, `at`, plus `label`, `q` and `v` (the exact question/context/options shown) once answered. Debounce notes about 700 ms. Fall back to localStorage if db is null after 10 s, and say so in the top bar.
- Escape every string that came from answers or Claude before it goes into HTML.

## Adaptive (required)
Answers change the slides the user hasn't reached yet.
1. Built-in RULES per slide, keyed on earlier picks: rewrite the question, change options or the recommendation, or skip. Apply instantly on tap. Show a short green "Changed because..." line on the slide.
2. Live Claude: declare the `sample` capability. After a tap (about 6 s debounce) or a note of 6+ characters (about 3 s), call `sample.json(prompt,{modelTier:'default'})` with the answers so far (question, pick, note) and the unanswered slides ahead (id, question, context, options, recommended, a text description of the picture). Ask for JSON `{changes:[{id,action:'rewrite'|'skip'|'unskip',q,ctx,opts,rec,why}],add:[{after,area,q,ctx,opts,rec,why}]}`: change only what the answers make wrong or pointless, keep rewrites consistent with the slide's picture, at most 2 added follow-ups, never invent facts. Validate everything (2-4 options, rec in range), apply only to slides ahead, save the result to db collection `adapt`, doc `latest` (field `json`) and localStorage, then re-render. One call in flight at a time; on `not_granted` hide the feature, on `rate_limited` back off 90 s, never loop.
3. Answered slides freeze: render them from their saved `v` snapshot. Never re-render the slide the user is on; keep textarea focus when re-rendering.

## Publishing
Read the artifacts guide first. Publish with publish_files (images in img/), declare capabilities `{db:{rules:[{path:'',read:'view',write:'admin'}]}, sample:{}, comments:{}}` (declare before publishing code that uses a new one), test locally with Playwright (mock `window.claude.use` for sample and comments), then post the link with one line.

## When the user taps Finish (or says "done")
A Finish tap arrives as an artifact comment sent to Claude: read it with read_comments and answer it in one line with reply_comment, then do the work in the thread. Read `answers` (and `adapt`) with db_list. Act on each answer, follow the project's rules for what needs the user's OK, record settled decisions where the project keeps them (for example AGENTS.md), and reply with what you did plus anything the notes raised that still needs a decision (that can be the next slideshow).