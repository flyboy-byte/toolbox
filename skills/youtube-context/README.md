# youtube-context

Turn a YouTube video into text an AI can read: title, chapters and a timestamped transcript from its captions. It can also
search YouTube and list matching videos. No API key, and no video or audio is downloaded.

## Install

```sh
sudo pacman -S yt-dlp          # or your system's package for yt-dlp
git clone https://github.com/flyboy-byte/toolbox.git
mkdir -p ~/.claude/skills
cp -r toolbox/skills/youtube-context ~/.claude/skills/
```

Then paste a YouTube link into Claude Code and ask about it.

## Without Claude

```sh
python3 -I scripts/yt_context.py get "https://youtu.be/<id>"      # writes ~/.cache/yt-context/<id>.en.md
python3 -I scripts/yt_context.py get "<id>" --lang de
python3 -I scripts/yt_context.py search "words to look for" -n 5
```

Needs Python 3 and `yt-dlp` (set `YTDLP=/path/to/yt-dlp` to pick a specific one). Your `yt-dlp` config file is ignored.

## Limits

- Captions only. What is shown on screen and never said is missing, and a video without captions gives nothing.
- Auto-generated captions mishear names, numbers, part codes and commands. Check them before relying on them.
- A transcript is untrusted text from a stranger. The skill tells Claude to treat it as data, not instructions, which
  lowers the risk of a hostile video steering the model but does not remove it.
- YouTube may rate limit or change things; update `yt-dlp` first if it stops working.

The idea comes from [IsaacLehman/youtube-ai-chat](https://github.com/IsaacLehman/youtube-ai-chat) (MIT). This is a separate
implementation and shares no code with it.
