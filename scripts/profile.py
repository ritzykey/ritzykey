"""Refresh ritzykey's public profile from GitHub using the authenticated gh CLI."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode
from xml.etree import ElementTree

QUERY = "is:pr is:merged is:public author:ritzykey -user:ritzykey"
COLORS = ["#73d9ff", "#f19b66", "#80adff", "#ffe475", "#cfb7ff"]


def api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


def collect():
    prs = {}
    page = 1
    while True:
        result = api("search/issues?" + urlencode(dict(q=QUERY, per_page=100, page=page)))
        if result["incomplete_results"] or result["total_count"] > 1000:
            raise RuntimeError("Incomplete search. Keep the last good card.")
        for item in result["items"]:
            prs[item["id"]] = item["repository_url"]
        if len(prs) == result["total_count"]:
            break
        if len(result["items"]) < 100:
            raise RuntimeError("Search changed during pagination.")
        page += 1

    langs = Counter()
    page = 1
    while True:
        repos = api(f"users/ritzykey/repos?type=owner&per_page=100&page={page}")
        langs.update(r["language"] for r in repos
                     if not r["fork"] and not r["private"] and r["language"])
        if len(repos) < 100:
            break
        page += 1
    if not langs or not prs:
        raise RuntimeError("Unexpected empty results. Keep the last good card.")
    return len(prs), len(set(prs.values())), langs


def render(merged, external, langs):
    total = sum(langs.values())
    entries = sorted(langs.items(), key=lambda pair: (-pair[1], pair[0]))
    if len(entries) > 5:
        entries = entries[:4] + [("Other", sum(n for _, n in entries[4:]))]
    labels = [f"{name} {n}" for name, n in entries]
    alt = (f"{merged} merged pull requests across {external} external repositories. "
           f"Primary languages across {total} public non-fork repositories with a detected language — "
           + ", ".join(labels) + ".")
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="130" viewBox="0 0 1000 130" font-family="Segoe UI,Arial,sans-serif">
<rect width="1000" height="130" rx="14" fill="#10263b"/>
<g fill="#77ead6" font-size="42" font-weight="700"><text x="32" y="60">{merged}</text><text x="240" y="60">{external}</text></g>
<g fill="#dae7f6" font-size="19"><text x="32" y="97">Merged PRs</text><text x="240" y="97">External repos</text></g>
<path d="M195 26v78M424 26v78" stroke="#385267"/>
<text x="460" y="38" font-size="18" fill="#dae7f6">Primary languages · {total} public, non-fork repos</text>"""]
    x = 460
    cumulative = 0
    widths = [len(s) + 2 for s in labels]
    for i, (_, count) in enumerate(entries):
        cumulative += count
        right = 460 + round(503 * cumulative / total)
        parts.append(f'<path d="M{x} 63H{right}" stroke="{COLORS[i]}" stroke-width="12"/>')
        x = right
    for i, label in enumerate(labels):
        x = 460 + round(503 * sum(widths[:i]) / sum(widths))
        w = round(503 * (widths[i] - 1.6) / sum(widths))
        parts.append(f'<text x="{x}" y="100" font-size="17" font-weight="600" fill="{COLORS[i]}" textLength="{w}" lengthAdjust="spacingAndGlyphs">{escape(label)}</text>')
    svg = "\n".join(parts + ["</svg>", ""])
    ElementTree.fromstring(svg)
    return svg, alt


def main():
    svg, alt = render(*collect())
    print(alt)
    card, readme = Path("assets/activity.svg"), Path("README.md")
    old = readme.read_text(encoding="utf-8")
    updated, matches = re.subn(r"(?m)^\[!\[.*?\]\(assets/activity\.svg\)\]",
                               lambda _: f"[![{alt}](assets/activity.svg)]", old)
    if matches != 1:
        raise RuntimeError("Missing or ambiguous stats link.")
    if card.read_text(encoding="utf-8") == svg and old == updated:
        return
    date = datetime.now(timezone(timedelta(hours=3))).strftime("%d %b %Y")
    updated, matches = re.subn("GitHub snapshot · [^·]+ ·", f"GitHub snapshot · {date} ·", updated)
    if matches != 1:
        raise RuntimeError("Missing or ambiguous date.")
    card.write_text(svg, encoding="utf-8")
    readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
