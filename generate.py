#!/usr/bin/env python3
"""Builds dark_mode.svg and light_mode.svg for the profile README."""
import json, os, time, urllib.request
from html import escape

# ---------- EDIT THIS ----------
CONTACT = {"Email": "", "LinkedIn": "", "Discord": "", "Website": ""}  # empty = hidden
SECTIONS = [
  ("", [("Status", "Building things that don't exist yet"), ("Role", "Solo Systems Engineer"),
        ("Lab", "Founder, Xylvanthrex Labs"), ("Age", "19"), ("Location", "Karachi, PK (UTC+05:00)"),
        ("OS", "Arch Linux (X11)")]),
  ("Stack", [("Languages", "Rust, JavaScript, SQL"), ("Frontend", "React, Vite, Tailwind"),
             ("Desktop", "Tauri 2"), ("Backend", "Node.js, Express"),
             ("Data", "PostgreSQL, Supabase, Drizzle"), ("Ops", "Git, Docker, Railway")]),
  ("Domains", [("Systems", "Architecture, OS internals, Compilers"), ("Scale", "Distributed systems, Databases, Cloud"),
               ("Frontier", "AI, Cybersecurity")]),
  ("Building", [("Ply", "Personal AI engineering cockpit"), ("SENTINEL", "Local-first cyber defense OS"),
                ("Simon", "Agentic OS-level cognitive layer"), ("NeuralOS", "Memory/brain for Simon"),
                ("Memact", "Compounding identity protocol"), ("Truvornex", "Neighborhood OS")]),
  ("Human", [("Speaks", "English, Urdu")]),
]
def person():
    """Original illustration: developer with hoodie, headphones and glasses. Returns (brightness, mask)."""
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
    W, H = 726, 1136
    img, mask = Image.new("L", (W, H), 0), Image.new("L", (W, H), 0)
    d, m = ImageDraw.Draw(img), ImageDraw.Draw(mask)
    def shape(kind, xy, tone, **kw):
        getattr(d, kind)(xy, fill=tone, **kw); getattr(m, kind)(xy, fill=255, **kw)
    def soft(xy, tone, blur):
        layer = Image.new("L", (W, H), 0); ImageDraw.Draw(layer).ellipse(xy, fill=255)
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
        img.paste(Image.composite(Image.new("L", (W, H), tone), img, layer))
    # hood and shoulders
    shape("ellipse", (150, 520, 576, 860), 85)
    shape("polygon", [(0,1136),(20,930),(100,820),(250,730),(363,800),(476,730),(626,820),(706,930),(726,1136)], 112)
    soft((60, 860, 330, 1200), 165, 45)
    # neck
    shape("polygon", [(288,590),(438,590),(448,770),(363,830),(278,770)], 160)
    soft((270, 610, 456, 710), 75, 22)
    # collar and drawstrings
    d.line([(230,742),(300,840),(363,875),(426,840),(496,742)], fill=235, width=24, joint="curve")
    for x, e in ((318, 300), (408, 428)):
        d.line([(x,862),(e,1040)], fill=250, width=13); d.ellipse((e-13,1030,e+13,1070), fill=250)
    d.line([(150,1136),(195,975)], fill=45, width=12); d.line([(576,1136),(531,975)], fill=45, width=12)
    # ears, face
    shape("ellipse", (170,385,235,500), 170); shape("ellipse", (491,385,556,500), 140)
    shape("polygon", [(205,300),(225,520),(285,625),(363,665),(441,625),(501,520),(521,300),(450,190),(276,190)], 215)
    soft((230,270,370,560), 240, 35); soft((440,300,560,660), 120, 38)
    d, m = ImageDraw.Draw(img), ImageDraw.Draw(mask)
    # hair
    shape("polygon", [(195,400),(180,270),(205,170),(280,105),(350,120),(420,85),(510,135),(550,220),(545,330),(528,400),(505,300),(470,245),(400,285),(300,300),(235,290),(215,340)], 62)
    for i in range(14):
        x = 215 + i*22
        d.arc((x-90, 120+(i%3)*14, x+90, 330+(i%3)*10), 205, 320, fill=120 if i%2 else 90, width=9)
    # brows, eyes, glasses
    for x in (292, 434):
        d.line([(x-48,370),(x-8,354),(x+44,366)], fill=0, width=24)
        d.ellipse((x-30,402,x+30,430), fill=250); d.ellipse((x-13,400,x+13,430), fill=20); d.ellipse((x-6,406,x+2,414), fill=255)
        d.rounded_rectangle((x-62,378,x+62,462), radius=30, outline=30, width=17)
    d.line([(354,405),(372,405)], fill=30, width=17)
    # nose, mouth, jaw
    d.line([(366,430),(350,515),(382,522)], fill=60, width=18, joint="curve")
    d.arc((305,520,421,592), 30, 150, fill=0, width=20); d.arc((330,575,396,620), 40, 140, fill=130, width=8)
    # headphones
    for box, t in (((150,75,576,520), 215),):
        d.arc(box, 180, 360, fill=t, width=34); m.arc(box, 180, 360, fill=255, width=34)
    for x0 in (132, 512):
        shape("rounded_rectangle", (x0,340,x0+82,540), 190, radius=38)
        d.rounded_rectangle((x0+20,370,x0+62,510), radius=20, fill=60)
        d.line([(x0+41,400),(x0+41,480)], fill=255, width=10)
    return img, mask

def draw_art(fg, dark, H):
    from PIL import Image, ImageOps
    cols, rows = 74, 62
    if os.path.exists("avatar.jpg"):
        img = ImageOps.autocontrast(ImageOps.exif_transpose(Image.open("avatar.jpg")).convert("L"))
        img = ImageOps.fit(img, (726, 1066))
        mask = Image.new("L", img.size, 255)
    else:
        img, mask = person()
        img, mask = img.crop((0, 40, 726, 1136)), mask.crop((0, 40, 726, 1136))
    img, mask = img.resize((cols, rows), Image.LANCZOS), mask.resize((cols, rows))
    ramp = "  .:-=+*oxO#%@"
    stops = [(255,120,185),(180,135,255),(95,180,255),(80,225,210)] if dark else [(185,25,105),(105,45,195),(20,85,195),(0,125,115)]
    top = (H - 34 - rows*8.6) / 2
    out = ['<g font-size="9.4" font-weight="bold" text-anchor="middle">']
    for r in range(rows):
        t = r / rows * (len(stops) - 1)
        i, f = int(t), t - int(t)
        col = "#%02x%02x%02x" % tuple(int(a + (b - a)*f) for a, b in zip(stops[i], stops[i+1]))
        for c in range(cols):
            if mask.getpixel((c, r)) < 110:
                continue
            lum = img.getpixel((c, r)) / 255
            ch = ramp[int((lum if dark else 1 - lum) * (len(ramp) - 1))]
            out.append(f'<text x="{14 + (c+.5)*4.9:.1f}" y="{top + (r+.8)*8.6:.1f}" fill="{col}">{ch}</text>')
    out.append("</g>")
    out.append(f'<text x="195" y="{H-22}" text-anchor="middle" fill="{fg}" letter-spacing="6">XYLVANTHREX LABS</text>')
    return out
# -------------------------------

def api(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, json.loads(r.read() or "null")

def stats(user):
    q = """query($u:String!,$c:String){user(login:$u){followers{totalCount}
      contributionsCollection{totalCommitContributions}
      repositories(first:100,after:$c,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){
        totalCount pageInfo{hasNextPage endCursor} nodes{name stargazerCount}}}}"""
    repos, cursor = [], None
    while True:
        _, res = api("https://api.github.com/graphql", {"query": q, "variables": {"u": user, "c": cursor}})
        if res.get("errors"):
            raise RuntimeError(res["errors"])
        u = res["data"]["user"]
        page = u["repositories"]
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    add = rem = skipped = 0
    for repo in repos:
        for _ in range(5):
            code, data = api(f"https://api.github.com/repos/{user}/{repo['name']}/stats/contributors")
            if code != 202:
                break
            time.sleep(3)
        if code == 202:
            skipped += 1
            continue
        for c in data or []:
            if (c.get("author") or {}).get("login", "").lower() == user.lower():
                add += sum(w["a"] for w in c["weeks"])
                rem += sum(w["d"] for w in c["weeks"])
    loc = f"+{add:,} / -{rem:,}" + (" (partial)" if skipped else "")
    return [("Repos", f"{page['totalCount']:,}"), ("Stars", f"{sum(r['stargazerCount'] for r in repos):,}"),
            ("Followers", f"{u['followers']['totalCount']:,}"),
            ("Commits (1y)", f"{u['contributionsCollection']['totalCommitContributions']:,}"),
            ("Lines", loc)]

DARK = ("#161b22", "#c9d1d9", "#d2a8ff", "#a5d6ff", "#484f58")

def render(user, sections, theme):
    bg, fg, key, val, dim = theme
    W, RX, COLS, LH = 1000, 390, 62, 20
    rows = [("head", f"{user}@github")]
    for title, items in sections:
        if title:
            rows += [("gap", ""), ("head", "- " + title)]
        rows += [("kv", kv) for kv in items]
    H = len(rows) * LH + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="Consolas,Menlo,DejaVu Sans Mono,monospace" font-size="15">',
           f'<rect width="{W}" height="{H}" rx="14" fill="{bg}"/>']
    out += draw_art(fg, theme == DARK, H)
    for i, (kind, data) in enumerate(rows):
        y = 30 + i * LH
        if kind == "head":
            text = escape(data + " " + "─" * (COLS - len(data) - 1))
            out.append(f'<text x="{RX}" y="{y}" fill="{fg}" textLength="588" lengthAdjust="spacingAndGlyphs">{text}</text>')
        elif kind == "kv":
            k, v = data
            dots = "." * max(2, COLS - len(k) - len(v) - 5)
            out.append(f'<text x="{RX}" y="{y}" textLength="588" lengthAdjust="spacingAndGlyphs" xml:space="preserve">'
                       f'<tspan fill="{key}">. {escape(k)}:</tspan><tspan fill="{dim}"> {dots} </tspan>'
                       f'<tspan fill="{val}">{escape(v)}</tspan></text>')
    return "\n".join(out + ["</svg>"])

def main():
    user = os.environ.get("GITHUB_REPOSITORY_OWNER", "dedsd")
    sections = list(SECTIONS)
    contact = [(k, v) for k, v in CONTACT.items() if v]
    if contact:
        sections.append(("Contact", contact))
    if os.environ.get("GITHUB_TOKEN"):
        sections.append(("GitHub Stats", stats(user)))
    themes = {"dark_mode.svg": DARK,
              "light_mode.svg": ("#f6f8fa", "#24292f", "#8250df", "#0a3069", "#afb8c1")}
    for name, theme in themes.items():
        with open(name, "w", encoding="utf-8") as f:
            f.write(render(user, sections, theme))

if __name__ == "__main__":
    main()
