"""Builds assets/stats-light.svg and assets/stats-dark.svg from the GitHub API.

Runs daily in GitHub Actions (see .github/workflows/stats.yml). Self-hosted,
so the card never breaks because a third-party stats service is rate-limited.
Standard library only.
"""
import json
import os
import urllib.request
from html import escape
from pathlib import Path

USER = os.environ.get("GH_USER", "RamMallela")
TOKEN = os.environ.get("GITHUB_TOKEN")
OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#FFFFFF", rule="#D5DCE4", ink="#14202E", muted="#5B6B7D",
                  ramp=["#B5781A", "#D9A13F", "#EDC277", "#7F93A8", "#A9B8C7", "#CBD5DF"]),
    "dark": dict(bg="#172233", rule="#263447", ink="#E6EBF0", muted="#8A98A8",
                 ramp=["#F0B455", "#C98E35", "#8E6A2C", "#6F8399", "#4D6079", "#36475D"]),
}


def get(url, body=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def collect():
    repos = [r for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner")
             if not r["fork"]]
    stars = sum(r["stargazers_count"] for r in repos)
    langs = {}
    for r in repos:
        if r["name"].lower() == USER.lower():
            continue  # the profile repo's scripts would skew the picture
        for name, size in get(r["languages_url"]).items():
            langs[name] = langs.get(name, 0) + size
    contributions = None
    if TOKEN:  # contribution counts need the GraphQL API, which needs a token
        q = {"query": "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}",
             "variables": {"u": USER}}
        try:
            data = get("https://api.github.com/graphql", q)
            contributions = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        except Exception as e:  # keep the card building even if this one call fails
            print("contributions unavailable:", e)
    return dict(repos=len(repos), stars=stars, langs=langs, contributions=contributions)


def render(s, t):
    W, H = 840, 190
    facts = [
        ("contributions this year", "—" if s["contributions"] is None else f'{s["contributions"]:,}'),
        ("public repositories", str(s["repos"])),
        ("stars", str(s["stars"])),
    ]
    font = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="GitHub activity for {USER}">',
        "<style>.seg{transform-box:fill-box;transform-origin:left;animation:grow 1.2s cubic-bezier(.2,.7,.2,1) both}"
        "@keyframes grow{from{transform:scaleX(0)}}"
        "@media (prefers-reduced-motion:reduce){.seg{animation:none}}</style>",
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t["bg"]}" stroke="{t["rule"]}"/>',
    ]
    for i, (label, value) in enumerate(facts):
        x = 32 + i * 200
        parts.append(f'<text x="{x}" y="62" {font} font-size="34" font-weight="650" fill="{t["ink"]}">{escape(value)}</text>')
        parts.append(f'<text x="{x}" y="86" {font} font-size="14" fill="{t["muted"]}">{escape(label)}</text>')

    total = sum(s["langs"].values())
    bar_x, bar_y, bar_w = 32, 116, W - 64
    if not total:
        parts.append(f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="10" rx="5" fill="{t["rule"]}"/>')
        parts.append(f'<text x="{bar_x}" y="{bar_y+42}" {font} font-size="14" fill="{t["muted"]}">'
                     "Languages show up here as project repos go public.</text>")
    else:
        top = sorted(s["langs"].items(), key=lambda kv: -kv[1])[:5]
        other = total - sum(v for _, v in top)
        if other > 0:
            top.append(("Other", other))
        parts.append(f'<clipPath id="bar"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="10" rx="5"/></clipPath><g clip-path="url(#bar)">')
        x = bar_x
        for i, (name, size) in enumerate(top):
            w = bar_w * size / total
            parts.append(f'<rect class="seg" style="animation-delay:{i*0.12:.2f}s" x="{x:.1f}" y="{bar_y}" '
                         f'width="{w+0.5:.1f}" height="10" fill="{t["ramp"][i]}"/>')
            x += w
        parts.append("</g>")
        lx = bar_x
        for i, (name, size) in enumerate(top):
            label = f"{name} {100*size/total:.0f}%"
            parts.append(f'<circle cx="{lx+5}" cy="{bar_y+37}" r="5" fill="{t["ramp"][i]}"/>')
            parts.append(f'<text x="{lx+16}" y="{bar_y+42}" {font} font-size="14" fill="{t["ink"]}">{escape(label)}</text>')
            lx += 16 + len(label) * 7.1 + 24
    parts.append("</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    stats = collect()
    print(stats)
    OUT.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (OUT / f"stats-{name}.svg").write_text(render(stats, theme), encoding="utf-8")
