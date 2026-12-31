#!/usr/bin/env python3
"""Redraw the profile cards from live GitHub data.

Only public pull requests merged into repositories the profile owner does not
own are counted. Writes, for English and Chinese, light and dark:
  assets/activity-*.svg   merged PRs per month, plus totals
  assets/projects-*.svg   where they were merged
  assets/storage-*.svg    the OmniRoute storage series, one square per PR
and assets/stats.json. Everything is fetched before anything is written, so a
failed request leaves the previous cards in place.
Runs in GitHub Actions with GITHUB_TOKEN, or locally with `gh auth token`.
Standard library only.
"""
import datetime
import json
import os
import pathlib
import re
import subprocess
import urllib.parse
import urllib.request
from xml.sax.saxutils import escape

USER = "xiaoyaner0201"
OWN = (USER, "xiaoyaner-home")
OMNI = "cheaper-inference/OmniRoute"
STORAGE = re.compile(r"^(\[[^\]]*\] )?(docs\(db\)|refactor\((db|cloud-agent)\))")
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
W = 390
FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,Noto Sans CJK SC,sans-serif"
THEMES = {
    "light": dict(bg="#fdf9fc", line="#ead9ee", ink="#3b2f45", soft="#75647f", accent="#8f5fa9", bar="#cfb0de", hot="#e59ac0"),
    "dark": dict(bg="#1d1823", line="#3a2f44", ink="#f1e8f6", soft="#b6a6c3", accent="#cfa8e6", bar="#6d5280", hot="#d982ae"),
}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
TEXT = {
    "en": dict(merged="merged PRs", repos="projects", open="in review", month="Merged per month, last 12 months",
               where="Where they were merged", rest="{} more projects", storage="OmniRoute storage series",
               design="design document", code="repository PR"),
    "zh": dict(merged="已合并 PR", repos="个项目", open="个在审", month="近 12 个月每月合并数",
               where="合并到了哪些项目", rest="其余 {} 个项目", storage="OmniRoute 存储层改造",
               design="设计文档", code="repository PR"),
}


def token():
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    return t or subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def get(token_, path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": f"Bearer {token_}", "Accept": "application/vnd.github+json", "User-Agent": f"{USER}-profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def search(token_, q, page=1, per_page=100):
    d = get(token_, "search/issues?" + urllib.parse.urlencode({"q": q, "per_page": per_page, "page": page}))
    if d.get("incomplete_results"):
        raise SystemExit("GitHub search returned incomplete results; keeping the previous cards")
    return d


def collect():
    t = token()
    base = f"author:{USER} is:pr is:public " + " ".join(f"-user:{o}" for o in OWN)
    items, page = [], 1
    while True:
        d = search(t, base + " is:merged", page)
        items += d["items"]
        if len(items) >= d["total_count"] or not d["items"] or page >= 10:
            break
        page += 1
    if not items:
        raise SystemExit("no merged pull requests returned; keeping the previous cards")
    repos, months, storage = {}, {}, []
    for p in items:
        repo, merged = p["repository_url"].split("/repos/")[1], p["pull_request"]["merged_at"]
        repos[repo] = repos.get(repo, 0) + 1
        months[merged[:7]] = months.get(merged[:7], 0) + 1
        if repo == OMNI and STORAGE.match(p["title"]):
            storage.append({"number": p["number"], "merged_at": merged, "design": "docs(db)" in p["title"]})
    stars = {repo: get(t, f"repos/{repo}")["stargazers_count"] for repo in repos}
    today = datetime.datetime.now(datetime.timezone.utc)
    last = [divmod(today.year * 12 + today.month - 1 - i, 12) for i in range(11, -1, -1)]
    return {
        "merged_upstream": d["total_count"],
        "repos": len(repos),
        "open_upstream": search(t, base + " is:open", per_page=1)["total_count"],
        "months": {f"{y}-{m + 1:02d}": months.get(f"{y}-{m + 1:02d}", 0) for y, m in last},
        "projects": {repo: {"merged": n, "stars": stars[repo]}
                     for repo, n in sorted(repos.items(), key=lambda r: (-r[1], -stars[r[0]]))},
        "storage": sorted(storage, key=lambda s: s["merged_at"]),
    }


def short(n):
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>')


def rect(x, y, w, h, fill, r=4):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}"/>'


def card(h, title, c, body):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img">',
        f"<title>{escape(title)}</title>",
        f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="1.5"/>',
        *body, "</svg>\n"])


def activity(s, c, t, lang):
    out = []
    for x, key, label in ((22, "merged_upstream", "merged"), (160, "repos", "repos"), (274, "open_upstream", "open")):
        out += [text(x, 54, s[key], 36, c["accent"], 700), text(x, 77, t[label], 14, c["soft"])]
    out.append(text(22, 116, t["month"], 14, c["ink"], 600))
    peak, base = max(s["months"].values()) or 1, 252
    for i, (month, n) in enumerate(s["months"].items()):
        x, h = 22 + i * 29.2, n / peak * 96
        if n:
            out += [rect(x, base - h, 22, h, c["hot"] if n == peak else c["bar"]), text(x + 11, base - h - 6, n, 13, c["ink"], 600, "middle")]
        else:
            out.append(rect(x, base - 2, 22, 2, c["line"], 1))
        m = int(month[5:])
        out.append(text(x + 11, base + 19, m if lang == "zh" else MONTHS[m - 1][0], 13, c["soft"], 400, "middle"))
    return card(290, f'{s["merged_upstream"]} {t["merged"]}; {t["month"]}', c, out)


def projects(s, c, t, lang):
    rows, items = list(s["projects"].items()), []
    items = [(name.split("/")[1], r["merged"], f'★ {short(r["stars"])}') for name, r in rows[:5]]
    if rows[5:]:
        items.append((t["rest"].format(len(rows) - 5), sum(r["merged"] for _, r in rows[5:]), ""))
    out, peak = [text(22, 36, t["where"], 14, c["ink"], 600)], max(n for _, n, _ in items)
    for i, (name, n, star) in enumerate(items):
        y = 66 + i * 37
        out += [text(22, y, name, 14, c["ink"]), text(W - 22, y, n, 14, c["accent"], 700, "end"),
                text(W - 70, y, star, 13, c["soft"], 400, "end"),
                rect(22, y + 7, W - 44, 7, c["line"], 3), rect(22, y + 7, max(6, n / peak * (W - 44)), 7, c["hot"] if i == 0 else c["bar"], 3)]
    return card(290, t["where"], c, out)


def storage(s, c, t, lang):
    groups = {}
    for p in s["storage"]:
        groups.setdefault(p["merged_at"][:7], []).append(p)
    out, y, per = [text(22, 36, t["storage"], 14, c["ink"], 600)], 58, 14
    for month, prs in list(groups.items())[-6:]:
        m = int(month[5:])
        out.append(text(22, y + 13, f"{m} 月" if lang == "zh" else MONTHS[m - 1], 13, c["soft"]))
        for i, p in enumerate(prs):
            out.append(rect(66 + i % per * 21.6, y + i // per * 21.6, 16, 16, c["accent"] if p["design"] else c["hot"], 4))
        y += ((len(prs) - 1) // per + 1) * 21.6 + 9
    y += 8
    out += [rect(22, y, 13, 13, c["accent"], 3), text(41, y + 11.5, t["design"], 13, c["soft"]),
            rect(172, y, 13, 13, c["hot"], 3), text(191, y + 11.5, t["code"], 13, c["soft"])]
    return card(round(y + 34), t["storage"], c, out)


def main():
    s = collect()
    files = {f"{fn.__name__}-{lang}-{theme}.svg": fn(s, c, TEXT[lang], lang)
             for fn in (activity, projects, storage) for lang in TEXT for theme, c in THEMES.items()}
    ASSETS.mkdir(exist_ok=True)
    for name, svg in files.items():
        (ASSETS / name).write_text(svg, encoding="utf-8")
    (ASSETS / "stats.json").write_text(json.dumps(s, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: s[k] for k in ("merged_upstream", "repos", "open_upstream", "months")}), len(s["storage"]))


if __name__ == "__main__":
    main()
