"""Builds the profile SVGs in assets/ from live GitHub data. Needs GITHUB_TOKEN. Stdlib only."""
import datetime as dt
import hashlib
import json
import math
import os
import random
import urllib.parse
import urllib.request
from collections import defaultdict
from html import escape
from pathlib import Path

USER = "longtmb2003"
HERE = Path(__file__).parent
OUT = HERE.parent / "assets"
W = 840
LOOP = 16  # seconds per build / hold / clear cycle
BUCKETS = 24
MARKUP = {"HTML", "CSS"}
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,'DejaVu Sans Mono',monospace"

THEMES = {
    "dark": dict(
        bg="#0d0808", line="#2c1515", fg="#f3eaea", dim="#a08c8c", red="#ff3b30", empty="#1d1111",
        ramp=["#3d0505", "#560606", "#720808", "#910b0b", "#b01212", "#cc1c1a", "#e53430", "#f55a52", "#ff8a80"],
        langs=["#e5231f", "#efe6e0", "#f08a7c", "#8a0f0f", "#b98a2f", "#6b5a5a"]),
    "light": dict(
        bg="#fffafa", line="#f0d6d6", fg="#2a1010", dim="#806060", red="#c8140e", empty="#f7e6e6",
        ramp=["#5c0606", "#7a0909", "#991010", "#b51a18", "#cc2c28", "#dc4a44", "#e86d66", "#f0938c", "#f6b8b2"],
        langs=["#d01c17", "#3a1c1c", "#ee8b80", "#7d0d0d", "#c08a1e", "#b9a3a3"]),
}

# IMPACT and LOG mirror https://leontran.longtmb.workers.dev/: change both together
IMPACT = [
    ("2+ yrs", "Java & Spring Boot", "in production"),
    ("120s -> 0.4s", "Oracle plan tuning,", "~300x faster"),
    ("1M+ rows", ".NET to Spring Boot", "live cutover"),
    ("~2,000", "AI edge cameras served", "via Kafka/gRPC"),
]

LOG = [
    ("building Spring Boot microservices at GTEL OTS (now a part of FTEL)", "now"),
    ("cut org-tree user loading from ~120s to ~0.4s, zero new infra", "oracle"),
    ("migrated 1M+ records from .NET to Spring Boot with live sync", "migration"),
    ("put 3 systems on one incident-event stream, gRPC to Kafka", "kafka"),
    ("shipped AES-GCM encrypted OTP login with brute-force lockout", "security"),
    ("joined GTEL OTS as Backend Java Developer", "Sep 2024"),
    ("init: Desktop App Developer at IO STREAM, C# and WinUI 3", "Oct 2023"),
]

PROJECTS = [
    ("GoCaro-Backend", "Go", ["WebSocket", "PostgreSQL"],
     ["Real-time multiplayer Gomoku server.", "One goroutine owns each live match."]),
    ("GoCaro-Frontend", "Vue", ["TypeScript", "WebSocket"],
     ["Web client for GoCaro.", "Play it live at gocaro.cyou."]),
    ("spring-boot-otp-auth-service", "Java", ["Spring Boot", "Redis"],
     ["OTP login with atomic Redis checks,", "rate limiting and JWT sessions."]),
    ("desktop-pet", "Python", ["Windows", "macOS", "Linux"],
     ["Mochi, a vector-drawn desktop pet with", "Pomodoro sessions and reminders."]),
]

FONT = {
    "L": ["1....", "1....", "1....", "1....", "1....", "1....", "11111"],
    "O": [".111.", "1...1", "1...1", "1...1", "1...1", "1...1", ".111."],
    "N": ["1...1", "11..1", "11..1", "1.1.1", "1..11", "1..11", "1...1"],
    "G": [".1111", "1....", "1....", "1..11", "1...1", "1...1", ".1111"],
}

QUERY = """query($u:String!){user(login:$u){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{
  stargazerCount languages(first:20){edges{size node{name}}}}}}}"""


def api(path, body=None):
    req = urllib.request.Request(
        "https://api.github.com/" + path,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as res:
        data = json.load(res)
    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data


def search_count(kind, query):
    return api(f"search/{kind}?per_page=1&q=" + urllib.parse.quote(query))["total_count"]


def streaks(days):
    """days: [(date, count)] oldest first. An empty last day does not break the current streak."""
    longest = run = 0
    for _, count in days:
        run = run + 1 if count else 0
        longest = max(longest, run)
    if days and not days[-1][1]:
        run = 0
        for _, count in reversed(days[:-1]):
            if not count:
                break
            run += 1
    return run, longest


def shares(sizes, top=6):
    """Top languages as whole percentages that add up to 100."""
    ranked = sorted(sizes.items(), key=lambda kv: -kv[1])
    if len(ranked) > top:
        ranked = ranked[:top - 1] + [("Other", sum(v for _, v in ranked[top - 1:]))]
    total = sum(v for _, v in ranked) or 1
    exact = [(n, v * 100 / total) for n, v in ranked]
    cells = [int(p) for _, p in exact]
    for i in sorted(range(len(exact)), key=lambda i: cells[i] - exact[i][1])[:100 - sum(cells)]:
        cells[i] += 1
    return [(n, p, c) for (n, p), c in zip(exact, cells)]


def fetch():
    user = api("graphql", {"query": QUERY, "variables": {"u": USER}})["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    repos = user["repositories"]
    sizes = defaultdict(int)
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            if edge["node"]["name"] not in MARKUP:
                sizes[edge["node"]["name"]] += edge["size"]
    weeks = [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]
    return dict(
        total=cal["totalContributions"], weeks=weeks, langs=shares(sizes),
        stats=[("commits", search_count("commits", f"author:{USER} is:public")),
               ("PRs", search_count("issues", f"author:{USER} type:pr is:public")),
               ("issues", search_count("issues", f"author:{USER} type:issue is:public")),
               ("stars", sum(r["stargazerCount"] for r in repos["nodes"])),
               ("repos", repos["totalCount"])])


class Svg:
    def __init__(self, theme, h, label, w=W, card=True):
        self.t, self.w, self.h, self.label = theme, w, h, label
        self.body, self.css, self.cells = [], [], defaultdict(list)
        if card:
            self.add(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" '
                     f'fill="{theme["bg"]}" stroke="{theme["line"]}"/>')

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, size=13, fill="fg", weight=400, anchor="start", cls="", delay=None):
        style = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ""
        cls = (cls + " in").strip() if delay is not None else cls
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
                 f'fill="{self.t[fill]}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{style}>{escape(s)}</text>')

    def title(self, name, cmd="", x=24, y=32):
        self.add(f'<rect x="{x}" y="{y - 10}" width="10" height="10" rx="2" fill="{self.t["red"]}"/>')
        self.text(x + 18, y, name, 14, weight=700)
        if cmd:
            self.text(x + 30 + len(name) * 8.5, y, cmd, 12, "dim")

    def cell(self, x, y, size, fill, step, kind="b"):
        """step 0..1 is when the square appears; squares sharing step and fill become one path."""
        bucket = min(BUCKETS - 1, int(step * BUCKETS))
        self.cells[kind, bucket, fill].append(f"M{x:g} {y:g}h{size:g}v{size:g}h-{size:g}z")

    def flush(self):
        for (kind, bucket, fill), paths in sorted(self.cells.items()):
            self.add(f'<path class="{kind} d{bucket}" fill="{fill}" d="{"".join(paths)}"/>')
        self.cells.clear()

    def render(self):
        self.flush()
        delays = "".join(f".d{i}{{animation-delay:{i * .09:.2f}s}}" for i in range(BUCKETS))
        css = (f"text{{font-family:{MONO}}}"
               f".b{{opacity:0;animation:b {LOOP}s linear infinite}}"
               f".n{{opacity:0;animation:n {LOOP}s linear infinite}}"
               "@keyframes b{0%{opacity:0}1.5%{opacity:1}84%{opacity:1}86%,100%{opacity:0}}"
               "@keyframes n{0%{opacity:0}1.5%{opacity:1}5%{opacity:.35}8%{opacity:.9}13%,100%{opacity:0}}"
               ".in{opacity:0;animation:in .5s ease-out forwards}@keyframes in{to{opacity:1}}"
               + delays +
               "@media(prefers-reduced-motion:reduce){.b,.in{animation:none;opacity:1}.n{animation:none;opacity:0}}")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{escape(self.label)}"><style>{css}</style>'
                + "".join(self.body) + "</svg>\n")


def tone(colour, gamma, low, high):
    """Fits a photo colour to the card background: low lifts dark hair, high holds back the white shirt."""
    return "#" + "".join(f"{round(low + (high - low) * (int(colour[i:i + 2], 16) / 255) ** gamma):02x}" for i in (1, 3, 5))


def hero(t, data, rnd):
    s = Svg(t, 316, "Long Tran, Backend Java & Software Engineer in Ho Chi Minh City")
    portrait = json.loads((HERE / "portrait.json").read_text())
    fit = (.85, 20, 252) if t is THEMES["dark"] else (.9, 0, 236)
    palette = [tone(c, *fit) for c in portrait["palette"]]
    for y, row in enumerate(portrait["rows"]):
        for x, ch in enumerate(row):
            if ch != ".":
                s.cell(23 + x * 3.75, 45 + y * 3.75, 3.4, palette[ord(ch) - ord("a")], rnd.random())
    word, pitch, ox, oy = "LONG", 21, 326, 64
    for y in range(7):
        for x in range(len(word) * 6 - 1):
            px, py = ox + x * pitch, oy + y * pitch
            letter, col = divmod(x, 6)
            if col < 5 and FONT[word[letter]][y][col] == "1":
                s.cell(px, py, 18, t["red"], .3 + .7 * x / 23 * rnd.uniform(.85, 1))
            if rnd.random() < .75:
                s.cell(px, py, 18, rnd.choice(t["ramp"][1:8]), rnd.random() * .6, "n")
    s.flush()
    s.text(ox, 242, "Backend Java & Software Engineer", 17, weight=700, delay=1.2)
    s.text(ox, 266, "Java / Spring Boot / Kafka / Oracle / React", 13, "dim", delay=1.5)
    s.add(f'<rect x="{ox}" y="279" width="8" height="8" rx="1.5" fill="{t["red"]}"/>')
    s.text(ox + 15, 287, "Ho Chi Minh City / Remote", 12, "dim", delay=1.8)
    return s


def impact(t, data, rnd):
    s = Svg(t, 142, "Impact: " + "; ".join(" ".join(row) for row in IMPACT))
    s.title("impact", "open portfolio")
    for i, (value, *label) in enumerate(IMPACT):
        x = 24 + i * 202
        s.text(x, 78, value, 23, "red", 700, delay=.2 + i * .2)
        for k, line in enumerate(label):
            s.text(x, 102 + k * 17, line, 12, "dim", delay=.3 + i * .2)
    return s


def about(t, data, rnd):
    s = Svg(t, 66 + len(LOG) * 32, "Work history as a git log: " + "; ".join(m for m, _ in LOG))
    s.title("about", "git log --graph")
    top, gap = 64, 32
    s.add(f'<path d="M33 {top}V{top + gap * (len(LOG) - 1)}" stroke="{t["red"]}" stroke-width="2"/>')
    for i, (msg, tag) in enumerate(LOG):
        y, delay = top + i * gap, .3 + i * .25
        fill = t["bg"] if i == 0 else t["red"]
        s.add(f'<rect x="27.5" y="{y - 5.5}" width="11" height="11" rx="2" fill="{fill}" '
              f'stroke="{t["red"]}" stroke-width="2"/>')
        s.text(56, y + 4, hashlib.sha1(msg.encode()).hexdigest()[:7], 12.5, "dim", delay=delay)
        x = 118
        if i == 0:
            s.text(x, y + 4, "(HEAD -> main)", 12.5, "red", 700, delay=delay)
            x += 114
        s.text(x, y + 4, msg, 12.5, weight=600, delay=delay)
        s.text(W - 24, y + 4, tag, 11, "dim", anchor="end", delay=delay)
    return s


def stack(t, data, rnd):
    icons = json.loads((HERE / "icons.json").read_text())
    s = Svg(t, 226, "Tech stack: " + ", ".join(i["name"] for i in icons))
    s.title("stack", f"ls ~/stack | wc -l  {len(icons)}")
    for i, icon in enumerate(icons):
        cx, y = 24 + 99 * (i % 8) + 49.5, 58 + 82 * (i // 8)
        fill = "#" + icon["color"] if icon["color"] else t["fg"]
        s.add(f'<g class="in" style="animation-delay:{.2 + i * .1:.1f}s"><path fill="{fill}" '
              f'transform="translate({cx - 16} {y}) scale(1.333)" d="{icon["path"]}"/></g>')
        s.text(cx, y + 52, icon["name"], 11.5, weight=600, anchor="middle", delay=.2 + i * .1)
    return s


def stats(t, data, rnd):
    s = Svg(t, 254, "GitHub stats: " + ", ".join(f"{v} {k}" for k, v in data["stats"]) + ". Languages: "
            + ", ".join(f"{n} {p:.1f}%" for n, p, _ in data["langs"]))
    s.title("stats", "public repos")
    peak = max(v for _, v in data["stats"]) or 1
    for i, (name, value) in enumerate(data["stats"]):
        x = 34 + i * 84
        # log scale: one large value would flatten every other bar
        blocks = max(1, round(12 * math.log1p(value) / math.log1p(peak))) if value else 0
        for b in range(blocks):
            colour = t["ramp"][min(7, 3 + b * 5 // 12)]
            for dx in range(0, 52, 13):
                s.cell(x + dx, 208 - b * 11, 11, colour, b / 14 + i * .04)
        s.text(x + 25, 200 - max(blocks - 1, 0) * 11, f"{value:,}", 14, weight=700, anchor="middle")
        s.text(x + 25, 238, name, 12, "dim", anchor="middle")
    s.add(f'<path d="M468 22V232" stroke="{t["line"]}"/>')
    s.title("languages", x=492)
    fills = [c for (_, _, n), c in zip(data["langs"], t["langs"]) for _ in range(n)]
    for i, colour in enumerate(fills):
        s.cell(492 + i % 10 * 17, 56 + i // 10 * 17, 15, colour, i / 110)
    for i, (name, pct, _) in enumerate(data["langs"]):
        y = 70 + i * 30
        s.add(f'<rect x="682" y="{y - 9}" width="10" height="10" rx="2" fill="{t["langs"][i]}"/>')
        s.text(700, y, name, 12, weight=600)
        s.text(W - 24, y, f"{pct:.1f}%", 11.5, "dim", anchor="end")
    return s


def streak(t, data, rnd):
    days = [d for w in data["weeks"] for d in w]
    current, longest = streaks(days)
    s = Svg(t, 174, f"{data['total']} contributions in the last year, current streak {current} days, "
            f"longest streak {longest} days")
    s.title("streak", "last 12 months")
    ox, oy, pitch, month = 58, 66, 11.6, None
    ranked = sorted(c for _, c in days if c)
    for x, week in enumerate(data["weeks"]):
        first = dt.date.fromisoformat(week[0][0])
        if first.month != month:
            if month is not None and x < len(data["weeks"]) - 2:
                s.text(round(ox + x * pitch, 1), 58, first.strftime("%b"), 10, "dim")
            month = first.month
        for date, count in week:
            y = (dt.date.fromisoformat(date).weekday() + 1) % 7
            px, py = ox + x * pitch, oy + y * pitch
            s.add(f'<rect x="{px:.1f}" y="{py:.1f}" width="10" height="10" fill="{t["empty"]}"/>')
            if count:
                level = sum(c <= count for c in ranked) / len(ranked)
                tone = 2 + round(level * 6)
                colour = t["ramp"][tone if t is THEMES["dark"] else 8 - tone]
                s.cell(round(px, 1), round(py, 1), 10, colour, x / 56 + rnd.random() * .05)
    for y, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        s.text(24, round(oy + y * pitch + 9, 1), name, 10, "dim")
    plural = lambda n: f"{n} day" + "s" * (n != 1)
    for i, (value, name) in enumerate(((f"{data['total']:,}", "contributions"), (plural(current), "current streak"),
                                       (plural(longest), "longest streak"))):
        s.text(706, 66 + i * 38, value, 16, "red" if i == 0 else "fg", 700)
        s.text(706, 81 + i * 38, name, 10.5, "dim")
    return s


def project(name, lang, tags, lines):
    def build(t, data, rnd):
        s = Svg(t, 142, f"{name}: {' '.join(lines)} {lang}, {', '.join(tags)}", w=414)
        s.add(f'<rect x="20" y="21" width="11" height="13" rx="2" fill="none" stroke="{t["dim"]}" stroke-width="1.5"/>'
              f'<path d="M20 30.5h11" stroke="{t["dim"]}" stroke-width="1.5"/>')
        s.text(42, 33, name, 15, "red", 700)
        for i in range(4):
            s.cell(346 + i * 12, 23, 10, t["ramp"][rnd.randrange(2, 8)], i / 5)
        for i, line in enumerate(lines):
            s.text(20, 64 + i * 19, line, 12.5, delay=.3 + i * .2)
        s.add(f'<rect x="20" y="109" width="10" height="10" rx="2" fill="{t["red"]}"/>')
        s.text(37, 118, lang, 12, weight=700)
        x = 37 + len(lang) * 7.4 + 18
        for tag in tags:
            s.text(round(x, 1), 118, tag, 11.5, "dim")
            x += len(tag) * 7 + 16
        return s
    return build


def push(t, data, rnd):
    total = f"{data['total']:,}"
    s = Svg(t, 96, f"git push origin main: {total} contributions written, everything up to date")
    s.text(24, 32, "$", 13, "red", 700)
    s.text(40, 32, "git push origin main", 13, weight=700)
    s.text(24, 52, f"Writing objects: 100% ({total}/{total}), done.", 12, "dim", delay=.4)
    for i in range(48):
        s.cell(24 + i * 13, 66, 11, t["ramp"][3 + i * 5 // 48], i / 49)
    s.text(W - 24, 76, "Everything up-to-date", 11, "red", anchor="end", delay=2.4)
    return s


def main():
    data = fetch()
    OUT.mkdir(exist_ok=True)
    cards = dict(hero=hero, impact=impact, about=about, stack=stack, stats=stats, streak=streak, push=push)
    cards.update({"project-" + p[0].lower(): project(*p) for p in PROJECTS})
    for name, build in cards.items():
        for mode, theme in THEMES.items():
            # fixed seed: a daily run only rewrites cards whose data changed
            svg = build(theme, data, random.Random(name)).render()
            (OUT / f"{name}-{mode}.svg").write_text(svg, encoding="utf-8")


def self_check():
    d = lambda *counts: [("", c) for c in counts]
    assert streaks(d(1, 1, 1, 0, 1, 1)) == (2, 3)
    assert streaks(d(1, 0, 1, 1, 0)) == (2, 2)
    assert streaks(d(1, 0, 0)) == (0, 1)
    assert streaks([]) == (0, 0)
    got = shares(dict(a=50, b=30, c=10, d=5, e=3, f=1, g=1))
    assert sum(c for *_, c in got) == 100 and got[-1][0] == "Other"


if __name__ == "__main__":
    self_check()
    main()
