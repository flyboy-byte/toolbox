# big-picture

A Claude Code skill for a top-down rundown of where a project stands: the verdict first, then the map, where you are on
it, the one biggest risk and the one next step, in under about 20 short lines. Built for readers who take in text in
short bursts.

It reads the project's state doc and git history. It runs no tests or builds.

It pairs with [i-have-adhd](https://github.com/ayghri/i-have-adhd) (MIT, by ayghri), which shapes every reply; this one
shapes a whole-project rundown. It works without it.

## Install

```bash
cp -r skills/big-picture ~/.claude/skills/
```

Then ask: "big picture", "where do we stand" or "catch me up".
