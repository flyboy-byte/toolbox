#!/usr/bin/env python3
"""Show a page on this computer, in the default browser. One file, standard library only, nothing leaves the machine.

    page.py                     the project's status page (docs/STATUS.md, STATUS.md, PLAN.md or README.md)
    page.py FILE.md             a Markdown file, styled; its links to other Markdown files work
    page.py FILE.html           an HTML page, with the pictures, styles and scripts beside it
    page.py --ask DECK.json     a decision slideshow; prints the answers as JSON when Finish is pressed
    page.py FILE --html OUT     write one self-contained HTML file and exit (to send to another device)

The page reloads itself when a file changes. The server listens on 127.0.0.1 only and stops by itself
ten minutes after the last tab is closed. A Markdown table whose first header cell is empty, with two or more
columns after it, becomes one card per column, and "3 of 8" in a row named Goal or Progress becomes a bar.
"""
import argparse, base64, html, http.server, json, mimetypes, pathlib, re, subprocess, sys, threading, time, urllib.parse, urllib.request, webbrowser

ASSETS = {".html", ".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".woff2", ".mp4", ".webm", ".md"}
ROOT = FRONT = None          # the folder being shown, and the file at "/"

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#0b1726);--ink:light-dark(#10223a,#e9f2fa);--sky:light-dark(#4fb3e8,#134a6b);--line:light-dark(#bcd9ea,#2a4560);--hot:#ff7a1a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--sky);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;padding:clamp(20px,4vw,48px) max(4vw,16px)}
main{max-width:1200px;margin:auto}main.doc{max-width:900px}
h1,h2{font-family:Outfit,system-ui,sans-serif;font-weight:600;line-height:1.1;margin:0}
h1{font-size:clamp(32px,5vw,46px)}h2{font-size:28px}
.tracks{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:16px;margin:24px 0}
section,article{background:var(--bg);border-radius:6px;padding:22px}
section h3{font-size:16px;margin:18px 0 2px;padding-top:14px;border-top:1px solid var(--line)}
p{margin:0}a{color:inherit}main>p{margin:10px 0}
.m{display:flex;gap:4px;margin-top:10px}.m i{flex:1;height:22px;border-radius:3px;background:var(--line)}.m .y{background:var(--hot)}
article{margin-top:20px}article>*{margin:0 0 14px}article h2{font-size:24px;margin-top:28px}article h3{margin-top:22px}
.w{overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
img{max-width:100%;height:auto}blockquote{margin:0;padding-left:14px;border-left:3px solid var(--line)}hr{border:0;border-top:1px solid var(--line)}
code{font:.9em ui-monospace,monospace;overflow-wrap:anywhere}pre{overflow-x:auto;padding:12px;border:1px solid var(--line);border-radius:4px}pre code{overflow-wrap:normal}
"""
DECK_CSS = """
main.deck{max-width:820px}.bar{height:8px;border-radius:4px;background:var(--line);margin:0 0 20px}.bar i{display:block;height:100%;border-radius:4px;background:var(--hot)}
.deck h1{font-size:clamp(26px,4.5vw,36px)}.deck article>p{margin:8px 0 16px}.pic{margin:0 0 16px}.pic img,.pic svg{max-width:100%;max-height:46vh;display:block;margin:auto}
.o{display:block;width:100%;text-align:left;font:inherit;color:inherit;background:none;border:2px solid var(--line);border-radius:6px;padding:14px 16px;margin:0 0 10px;cursor:pointer}
.o:hover,.o:focus-visible{border-color:var(--hot)}.o[aria-pressed=true]{border-color:var(--hot);background:color-mix(in srgb,var(--hot) 14%,transparent)}.o small{display:block}
textarea{width:100%;min-height:76px;font:inherit;color:inherit;background:none;border:1px solid var(--line);border-radius:6px;padding:10px}
.nav{display:flex;gap:10px;margin-top:16px;align-items:center}.nav span{margin-left:auto}.nav button{font:600 16px Inter,system-ui,sans-serif;padding:12px 20px;border-radius:6px;border:0;background:var(--line);color:var(--ink);cursor:pointer}
.nav button.go{background:var(--hot);color:#10223a}.nav button:disabled{opacity:.4;cursor:default}
"""

RELOAD = """<script>{let v;setInterval(async()=>{try{const n=await(await fetch('/_version')).text();if(v&&n!==v)location.reload();v=n}catch{}},2000)}</script>"""


def allowed(path):
    """A page or picture inside the shown folder; no hidden files, and nothing a link leads to elsewhere."""
    try:
        rel = path.resolve().relative_to(ROOT)
    except (ValueError, OSError):
        return False
    return path.suffix.lower() in ASSETS and path.is_file() and not any(p.startswith(".") for p in rel.parts)


def inline(text, base):
    """Links, bold and code of one line. `base` is the folder its links start from; None leaves local links as text."""
    kept = []

    def keep(s):
        kept.append(s)
        return f"\0{len(kept) - 1}\0"

    def link(m):
        label, target = m.group(1), html.unescape(m.group(2))
        if not re.match(r"https?://", target):
            if base is None:
                return label
            if target.startswith("#") or re.match(r"[a-z]+:", target):
                return label
            path, _, frag = target.partition("#")
            full = (base / path).resolve()
            if not allowed(full):
                return label
            target = "/" + urllib.parse.quote(str(full.relative_to(ROOT))) + (f"#{frag}" if frag else "")
        return keep(f'<a href="{html.escape(target)}">') + label + "</a>"

    text = html.escape(text.replace("\0", ""))
    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{m.group(1)}</code>"), text)
    def image(m):
        src = html.unescape(m.group(2))
        full = None if re.match(r"[a-z]+:", src) or base is None else (base / urllib.parse.unquote(src)).resolve()
        if not full or not allowed(full):
            return m.group(1)
        return keep(f'<img alt="{m.group(1)}" src="/{urllib.parse.quote(str(full.relative_to(ROOT)))}">')

    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", image, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"~~(.+?)~~", r"<s>\1</s>", text)
    return re.sub(r"\0(\d+)\0", lambda m: kept[int(m.group(1))], text)


def cells(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def tracks(rows, base):
    """The status table turned on its side: one card per track. "1 of 4" in the Goal row becomes the bar."""
    out = []
    for col, name in enumerate(rows[0][1:], 1):
        out.append(f"<section><h2>{inline(name, base)}</h2>")
        for row in rows[1:]:
            text = row[col] if col < len(row) else ""
            out.append(f"<h3>{inline(row[0].strip('*'), base)}</h3><p>{inline(text, base)}</p>")
            n = re.search(r"\b(\d+) of (\d+)\b", text) if re.search("goal|progress", row[0], re.I) else None
            if n and 0 < int(n[2]) <= 50:
                done, total = int(n[1]), int(n[2])
                out.append('<div class="m">' + "".join(f'<i{" class=y" if i < done else ""}></i>' for i in range(total)) + "</div>")
        out.append("</section>")
    return '<div class="tracks">' + "".join(out) + "</div>"


def render(text, base):
    out, lines, i = [], text.splitlines(), 0
    if lines and lines[0] == "---" and "---" in lines[1:]:
        i = lines.index("---", 1) + 1
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            body = []
            i += 1
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                body.append(lines[i])
                i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(body))}</code></pre>")
        elif m := re.match(r"(#{1,6}) +(.*)", line):
            n = len(m[1])
            slug = re.sub(r"[^\w\- ]", "", m[2].lower()).replace(" ", "-")
            out.append(f'<h{n} id="{html.escape(slug)}">{inline(m[2], base)}</h{n}>')
        elif line.lstrip().startswith("|") and i + 1 < len(lines) and re.fullmatch(r"[\s|:\-]+", lines[i + 1]):
            rows = [cells(line)]
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            if not rows[0][0] and len(rows[0]) > 2 and all(rows[0][1:]):
                out.append(tracks(rows, base))
            else:
                body = ["<tr>" + "".join(f"<{t}>{inline(c, base)}</{t}>" for c in r) + "</tr>"
                        for r, t in [(rows[0], "th")] + [(r, "td") for r in rows[1:]] if any(r)]
                out.append('<div class="w"><table>' + "".join(body) + "</table></div>")
            continue
        elif m := re.match(r"\s*([-*]|\d+\.) +(.*)", line):
            tag, items = ("ul" if m[1] in "-*" else "ol"), [m[2]]
            while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r"#|\||```", lines[i + 1].lstrip()):
                i += 1
                n = re.match(r"\s*([-*]|\d+\.) +(.*)", lines[i])
                if n:
                    items.append(n[2])
                else:
                    items[-1] += " " + lines[i].strip()
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, base)}</li>" for x in items) + f"</{tag}>")
        elif re.fullmatch(r"\s*(-{3,}|\*{3,})\s*", line):
            out.append("<hr>")
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip("> "))
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(quote), base)}</p></blockquote>")
            continue
        elif line.strip():
            para = [line.strip()]
            while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r"#|\||```|[-*] |\d+\. ", lines[i + 1].lstrip()):
                i += 1
                para.append(lines[i].strip())
            out.append(f"<p>{inline(' '.join(para), base)}</p>")
        i += 1
    return "\n".join(out)


def markdown_page(path, live=True):
    text = path.read_text(encoding="utf-8", errors="replace")
    title = re.search(r"^# +(.+)$", text, re.M)
    body = render(text, path.parent if live else None)
    cards = 'class="tracks"' in body
    if not cards:
        body = f"<article>{body}</article>"
    if live and path != FRONT:
        body = '<p><a href="/">Back</a></p>' + body
    return shell(title[1] if title else path.name, f'<main{"" if cards else " class=doc"}>{body}</main>', RELOAD if live else "")


def shell(title, body, script="", css=""):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(re.sub(r'[*`]', '', title))}</title><style>{CSS}{css}</style></head><body>{body}{script}</body></html>")


DECK_JS = r"""
const D=JSON.parse(document.getElementById('d').textContent),A=JSON.parse(document.getElementById('a').textContent),m=document.querySelector('main');
let at=0,t;const E=s=>String(s??'').replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
// A slide with `when` shows only if an earlier pick matches: {"when":{"colour":[0,2]}}
const shown=()=>D.slides.filter(s=>Object.entries(s.when||{}).every(([k,v])=>[].concat(v).includes(A[k]?.choice)));
const send=async(p='/_answers')=>{const r=await fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(A)});if(!r.ok)throw r.status};
const save=()=>{clearTimeout(t);t=setTimeout(()=>send().catch(()=>{document.querySelector('.nav span').textContent='Not saved: is the page still running?'}),300)};
function draw(){const L=shown(),end=at>=L.length;at=Math.min(at,L.length);
 let h=`<div class="bar"><i style="width:${100*at/L.length}%"></i></div><article>`;
 if(end){h+=`<h1>Your picks</h1>`+L.map((s,i)=>{const a=A[s.id]||{},o=s.options[a.choice];return `<button class="o" data-go="${i}"><small>${E(s.q)}</small><b>${o?E(o.label??o):'Not answered'}</b>${a.note?`<small>${E(a.note)}</small>`:''}</button>`}).join('')}
 else{const s=L[at],a=A[s.id]||{};h+=`<h1>${E(s.q)}</h1><p>${E(s.context)}</p>`+(s.image?`<div class="pic"><img alt="" src="${E(s.image)}"></div>`:s.svg?`<div class="pic"><img alt="" src="data:image/svg+xml,${encodeURIComponent(s.svg)}"></div>`:'')
  +s.options.map((o,i)=>`<button class="o" data-pick="${i}" aria-pressed="${a.choice===i}"><b>${E(o.label??o)}</b>${s.recommended===i?' (recommended)':''}${o.note?`<small>${E(o.note)}</small>`:''}</button>`).join('')
  +`<textarea aria-label="Note" placeholder="Anything to add or change">${E(a.note)}</textarea>`}
 h+=`</article><div class="nav"><button data-go="${at-1}" ${at?'':'disabled'}>Back</button>`+(end?`<button class="go" data-done>Finish</button>`:`<button class="go" data-go="${at+1}">Next</button>`)+`<span>${end?'':`${at+1} of ${L.length}`}</span></div>`;m.innerHTML=h}
m.onclick=async e=>{const b=e.target.closest('button');if(!b)return;const s=shown()[at];
 if(b.dataset.pick){A[s.id]={...A[s.id],choice:+b.dataset.pick};save();draw()}else if(b.dataset.go)at=+b.dataset.go,draw();
 else if('done'in b.dataset){clearTimeout(t);try{await send('/_finish');m.innerHTML='<article><h1>Sent</h1><p>You can close this tab.</p></article>'}catch{document.querySelector('.nav span').textContent='Could not send: is the page still running?'}}};
m.oninput=e=>{const s=shown()[at];A[s.id]={...A[s.id],note:e.target.value};save()};
onkeydown=e=>{if(e.target.tagName==='TEXTAREA')return;const n=shown().length;if(e.key==='ArrowRight'&&at<n)at++,draw();if(e.key==='ArrowLeft'&&at)at--,draw()};
setInterval(()=>fetch('/_version').catch(()=>{}),5000);draw()
"""


def load_deck(path):
    deck = json.loads(path.read_text(encoding="utf-8"))
    ids = [s["id"] for s in deck["slides"]]
    for s in deck["slides"]:
        if not s.get("q") or len(s.get("options", [])) < 2 or ids.count(s["id"]) > 1 or not set(s.get("when", {})) <= set(ids):
            raise ValueError(f'slide "{s["id"]}": needs its own id, a "q", two or more "options", and "when" may only name other slides')
    return deck


def deck_page(deck, answers):
    data = [json.dumps(x).replace("<", "\\u003c") for x in (deck, answers)]
    return shell(deck.get("title", "Decisions"), '<main class="deck"></main>',
                 f'<script type="application/json" id="d">{data[0]}</script><script type="application/json" id="a">{data[1]}</script><script>{DECK_JS}</script>', DECK_CSS)


def readable(deck, answers):
    """The slides that were shown, with the answers in words; None means not answered."""
    out = []
    for s in deck["slides"]:
        a = answers.get(s["id"]) or {}
        if all((answers.get(k) or {}).get("choice") in (v if isinstance(v, list) else [v]) for k, v in s.get("when", {}).items()):
            c = a.get("choice")
            o = s["options"][c] if isinstance(c, int) and 0 <= c < len(s["options"]) else None
            out.append({"id": s["id"], "question": s["q"], "answer": o.get("label") if isinstance(o, dict) else o, "note": a.get("note", "")})
    return out


class Handler(http.server.BaseHTTPRequestHandler):
    deck = answers_file = None
    seen = time.monotonic()

    def ours(self):
        """Only answer to our own address, so another website can't reach the page through a DNS trick."""
        return self.headers.get("Host") in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")

    def do_GET(self):
        if not self.ours():
            return self.send_error(403)
        Handler.seen = time.monotonic()
        rel = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path).lstrip("/")
        if rel == "_file":
            return self.reply(str(FRONT))
        if rel == "_version":
            return self.reply(version())
        if not rel and self.deck:
            return self.reply(deck_page(self.deck, saved(self.answers_file)), "text/html")
        path = ROOT / rel if rel else FRONT
        if "\0" in rel or not allowed(path):
            return self.send_error(404)
        if path.suffix.lower() == ".md":
            return self.reply(markdown_page(path.resolve()), "text/html")
        data = path.read_bytes()
        if path.suffix.lower() == ".html":
            data += RELOAD.encode()
        self.reply(data, mimetypes.guess_type(path.name)[0] or "application/octet-stream")

    def do_POST(self):
        size = int(self.headers.get("Content-Length") or 0)
        if not self.ours() or self.headers.get("Origin") != "http://" + self.headers["Host"] or not self.deck or size > 1_000_000:
            return self.send_error(403)
        try:
            answers = json.loads(self.rfile.read(size))
            assert isinstance(answers, dict)
        except (ValueError, AssertionError):
            return self.send_error(400)
        self.answers_file.write_text(json.dumps(answers, indent=1), encoding="utf-8")
        self.reply("ok")
        if self.path == "/_finish":
            print(json.dumps(readable(self.deck, answers), indent=1, ensure_ascii=False), flush=True)
            threading.Thread(target=self.server.shutdown).start()

    def reply(self, data, kind="text/plain"):
        data = data.encode() if isinstance(data, str) else data
        self.send_response(200)
        self.send_header("Content-Type", kind + ("; charset=utf-8" if kind.startswith("text/") else ""))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def saved(path):
    try:
        got = json.loads(path.read_text(encoding="utf-8"))
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError):
        return {}


def version():
    """Changes when the shown file, or a page or picture beside it, changes."""
    near = [p for p in FRONT.parent.iterdir() if p.suffix.lower() in ASSETS and p.is_file()]
    return str(max((p.stat().st_mtime_ns for p in [FRONT, *near]), default=0))


def pick(name):
    if name:
        path = pathlib.Path(name).resolve()
    else:
        names = ("docs/STATUS.md", "STATUS.md", "PLAN.md", "docs/PLAN.md", "README.md")
        path = next((p for p in (project(pathlib.Path.cwd()) / n for n in names) if p.is_file()), None)
    if not path or not path.is_file():
        sys.exit(f"no such file: {name}" if name else "no status page here; name a file")
    return path


def project(folder):
    got = subprocess.run(["git", "-C", str(folder), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return pathlib.Path(got.stdout.strip()) if got.returncode == 0 else folder


def self_contained(path):
    """One HTML file: Markdown is rendered, pictures named in an HTML page are put inside it."""
    if path.suffix.lower() == ".md":
        return markdown_page(path, live=False)

    def embed(m):
        full = (path.parent / urllib.parse.unquote(m[2])).resolve()
        if re.match(r"[a-z]+:|//|#", m[2]) or not allowed(full):
            return m[0]
        return f"{m[1]}data:{mimetypes.guess_type(full.name)[0]};base64,{base64.b64encode(full.read_bytes()).decode()}{m[3]}"
    return re.sub(r'(<img\b[^>]*?\bsrc=")([^"]+)(")', embed, path.read_text(encoding="utf-8"))


def serve(port):
    for p in range(port, port + 20):
        try:
            return http.server.ThreadingHTTPServer(("127.0.0.1", p), Handler)
        except OSError:
            try:        # the same file is already on show: use that one
                with urllib.request.urlopen(f"http://127.0.0.1:{p}/_file", timeout=1) as r:
                    if r.read().decode() == str(FRONT) and not Handler.deck:
                        return f"http://127.0.0.1:{p}/"
            except (OSError, ValueError):
                pass
    sys.exit(f"no free port from {port} to {port + 19}")


def main():
    global ROOT, FRONT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--ask", metavar="DECK.json")
    ap.add_argument("--html", metavar="OUT")
    ap.add_argument("--port", type=int, default=8737)
    ap.add_argument("--no-open", action="store_true", help="don't open the browser")
    ap.add_argument("--idle", type=float, default=10, help="stop this many minutes after the last tab closed (0 = never)")
    a = ap.parse_args()
    FRONT = pick(a.ask or a.file)
    ROOT = (project(FRONT.parent) if FRONT.suffix.lower() == ".md" else FRONT.parent).resolve()
    if a.ask:
        try:
            Handler.deck = load_deck(FRONT)
        except (ValueError, KeyError, TypeError) as e:
            sys.exit(f"{FRONT}: {e}")
        Handler.answers_file = FRONT.with_suffix(".answers.json")
    elif FRONT.suffix.lower() not in (".md", ".html"):
        sys.exit("give a .md or .html file, or --ask DECK.json")
    if a.html:
        pathlib.Path(a.html).write_text(self_contained(FRONT), encoding="utf-8")
        return
    server = serve(a.port)
    url = server if isinstance(server, str) else f"http://127.0.0.1:{server.server_port}/"
    print(url, file=sys.stderr, flush=True)
    if not a.no_open:
        threading.Thread(target=webbrowser.open, args=(url,), daemon=isinstance(server, http.server.HTTPServer)).start()
    if isinstance(server, str):
        return

    def watch():
        while time.monotonic() - Handler.seen < a.idle * 60:
            time.sleep(5)
        server.shutdown()
    Handler.seen = time.monotonic()
    if a.idle and not a.ask:
        threading.Thread(target=watch, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
