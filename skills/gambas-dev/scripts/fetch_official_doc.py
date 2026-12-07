#!/usr/bin/env python3
"""Fetch a page from the official Gambas wiki as plain text / Markdown.

Usage:
    python fetch_official_doc.py <path> [--lang zh] [--out FILE]

Examples:
    python fetch_official_doc.py lang/type --lang zh
    python fetch_official_doc.py doc/diffvb --lang zh --out diffvb.txt
    python fetch_official_doc.py https://gambaswiki.org/wiki/lang/each

The wiki has a complete Chinese translation for most pages (append ?l=zh).
Use this only for topics the bundled references do not cover; always verify
conclusions with a real gbc3 compile, since the wiki may describe a newer
version than the one installed locally.
"""

import argparse
import re
import sys
import urllib.parse
import urllib.request

BASE = "https://gambaswiki.org/wiki/"


def build_url(path, lang=None):
    if path.startswith("http://") or path.startswith("https://"):
        url = path
    else:
        url = BASE + path.lstrip("/")
    parts = urllib.parse.urlsplit(url)
    query = urllib.parse.parse_qsl(parts.query)
    if lang:
        query = [(k, v) for k, v in query if k != "l"]
        query.append(("l", lang))
    # nh= suppresses the navigation header for cleaner output
    if not any(k == "nh" for k, _ in query):
        query.append(("nh", ""))
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path, urllib.parse.urlencode(query), parts.fragment)
    )


def html_to_text(html):
    # Strip scripts/styles first so their contents do not leak into output.
    html = re.sub(r"<script\b[^>]*>.*?</script>", "", html, flags=re.S | re.I)
    html = re.sub(r"<style\b[^>]*>.*?</style>", "", html, flags=re.S | re.I)
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)

    # Prefer the main content div when present.
    m = re.search(r'<div[^>]*id="page-content"[^>]*>(.*?)</div>\s*(?:<div|<!--|$)', html, re.S | re.I)
    if not m:
        m = re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S | re.I)
    if m:
        html = m.group(1)

    html = re.sub(r"<(br|/p|/div|/h\d|/li|/tr|/pre)\b[^>]*>", "\n", html, flags=re.I)
    html = re.sub(r"<[^>]+>", "", html)
    html = html.replace("&nbsp;", " ").replace("&lt;", "<").replace("&gt;", ">")
    html = html.replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in html.splitlines()]
    out = []
    blank = False
    for line in lines:
        if not line:
            if not blank:
                out.append("")
            blank = True
        else:
            out.append(line)
            blank = False
    return "\n".join(out).strip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", help="wiki path like 'lang/type' or a full URL")
    ap.add_argument("--lang", choices=["zh", "en"], default=None, help="prefer Chinese or English")
    ap.add_argument("--out", help="write to file instead of stdout")
    args = ap.parse_args()

    url = build_url(args.path, args.lang)
    req = urllib.request.Request(url, headers={"User-Agent": "gambas-dev-skill/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            charset = resp.headers.get_content_charset() or "utf-8"
            html = resp.read().decode(charset, errors="replace")
    except Exception as e:
        print(f"Failed to fetch {url}: {e}", file=sys.stderr)
        return 1

    text = html_to_text(html)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(f"# Source: {url}\n\n{text}")
        print(f"Saved {args.out} ({len(text)} chars)", file=sys.stderr)
    else:
        print(f"# Source: {url}\n")
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
