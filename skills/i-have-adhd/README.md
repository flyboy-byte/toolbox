# i-have-adhd

Replies shaped for a reader with ADHD: the answer first, short, one next step. The rules are
[ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) v0.4.1 by Ayoub Ghriss (MIT, see [LICENSE](LICENSE)), unchanged.

**What's different here**
- The description covers more ways of asking ("too long", "just tell me", "where are we"), and an agent may use it by itself.
- A reminder of one line goes with every message. The original loads its rules at the start only, and they fade in a long session.
- Saying it is too long or too complicated makes the next reply shorter.
- "stop adhd mode" really turns it off for that session, also after the conversation is compacted.

## Install
`python3 skills/install.py i-have-adhd`, and in Claude Code turn off the original plugin so the rules don't load twice.
It is on while `~/.claude/.i-have-adhd-always` exists.
