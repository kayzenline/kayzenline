#!/usr/bin/env python3
"""Sync latest posts from eddielindev.com RSS into README.md and README.zh-CN.md."""

from __future__ import annotations

import html
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

RSS_URL = "https://eddielindev.com/rss.xml"
ZH_BLOG_URL = "https://eddielindev.com/zh/blog"
MAX_POSTS = 3
START_MARKER = "<!-- BLOG-POST-LIST:START -->"
END_MARKER = "<!-- BLOG-POST-LIST:END -->"
USER_AGENT = "kayzenline-profile-sync/1.0"


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def parse_rss_posts(xml_text: str, limit: int = MAX_POSTS) -> list[dict[str, str]]:
    root = ET.fromstring(xml_text)
    posts: list[dict[str, str]] = []
    for item in root.findall("./channel/item")[:limit]:
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_raw = (item.findtext("pubDate") or "").strip()
        date_str = ""
        if pub_raw:
            try:
                date_str = parsedate_to_datetime(pub_raw).strftime("%Y-%m-%d")
            except (TypeError, ValueError):
                date_str = ""
        slug_match = re.search(r"/blog/([^/]+)/?$", link)
        slug = slug_match.group(1) if slug_match else ""
        if title and link:
            posts.append({"title": title, "link": link, "date": date_str, "slug": slug})
    return posts


def fetch_zh_titles() -> dict[str, str]:
    try:
        page = fetch_text(ZH_BLOG_URL)
    except Exception:
        return {}
    mapping: dict[str, str] = {}
    for m in re.finditer(r'href="/zh/blog/([^"/#?]+)/?"[^>]*>(.*?)</a>', page, re.S):
        slug = m.group(1).strip()
        raw_text = re.sub(r"<[^>]+>", "", m.group(2))
        title = re.sub(r"\s+", " ", html.unescape(raw_text)).strip()
        if slug and title and slug not in mapping:
            mapping[slug] = title
    return mapping


def replace_section(path: Path, lines: list[str]) -> bool:
    original = path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)}).*?({re.escape(END_MARKER)})",
        re.S,
    )
    block = "\n".join(lines)
    updated, count = pattern.subn(rf"\1\n{block}\n\2", original, count=1)
    if count != 1:
        raise RuntimeError(f"Markers not found in {path}")
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    posts = parse_rss_posts(fetch_text(RSS_URL))
    if not posts:
        raise RuntimeError("No posts found in RSS feed")

    zh_titles = fetch_zh_titles()

    en_lines = []
    zh_lines = []
    for post in posts:
        suffix = f" ({post['date']})" if post["date"] else ""
        en_lines.append(f"- [{post['title']}]({post['link']}){suffix}")

        slug = post["slug"]
        if slug and slug in zh_titles:
            zh_link = f"https://eddielindev.com/zh/blog/{slug}/"
            zh_lines.append(f"- [{zh_titles[slug]}]({zh_link}){suffix}")
        else:
            zh_lines.append(f"- [{post['title']}]({post['link']}){suffix}")

    en_changed = replace_section(repo_root / "README.md", en_lines)
    zh_changed = replace_section(repo_root / "README.zh-CN.md", zh_lines)
    print(f"Synced {len(posts)} posts (README.md changed={en_changed}, README.zh-CN.md changed={zh_changed})")


if __name__ == "__main__":
    main()
