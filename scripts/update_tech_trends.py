"""Twice-weekly updater for knowledge/general-tech/trends-playbook.md.

Fetches fresh AI agent, LLM, and messaging/automation headlines from public
Hacker News Algolia + Google Developers / HuggingFace feeds (no API key
required), optionally refines Indian SMB angles with Gemini Flash when
GEMINI_API_KEY is present, and updates the AUTO-TRENDS section cleanly.
"""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

START_MARKER = "<!-- AUTO-TRENDS:START -->"
END_MARKER = "<!-- AUTO-TRENDS:END -->"

HN_QUERIES = [
    "AI agent workflow automation",
    "WhatsApp Business API LLM chatbot",
    "Gemini OpenAI Anthropic release",
]

RSS_FEEDS = [
    ("Hugging Face Blog", "https://huggingface.co/blog/feed.xml"),
    ("GitHub Blog Engineering", "https://github.blog/engineering/feed/"),
]


def fetch_json(url: str, timeout: int = 20):
    req = urllib.request.Request(url, headers={"User-Agent": "StarlightReelsKit/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="ignore"))


def fetch_rss_items(source_name: str, url: str, limit: int = 4):
    items = []
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "StarlightReelsKit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            xml_bytes = resp.read()
        root = ET.fromstring(xml_bytes)
        for entry in root.findall(".//{http://www.w3.org/2005/Atom}entry")[:limit]:
            title = (entry.findtext("{http://www.w3.org/2005/Atom}title") or "").strip()
            link_el = entry.find("{http://www.w3.org/2005/Atom}link")
            link = link_el.attrib.get("href", "") if link_el is not None else ""
            if title and link:
                items.append({"title": title, "url": link, "source": source_name, "points": 0})
        if not items:
            for item in root.findall(".//item")[:limit]:
                title = (item.findtext("title") or "").strip()
                link = (item.findtext("link") or "").strip()
                if title and link:
                    items.append({"title": title, "url": link, "source": source_name, "points": 0})
    except Exception:
        pass
    return items


def fetch_hn_recent(limit_per_q: int = 5):
    seen_urls = set()
    hits = []
    for q in HN_QUERIES:
        params = urllib.parse.urlencode({
            "query": q,
            "tags": "story",
            "numericFilters": "points>25",
            "hitsPerPage": str(limit_per_q),
        })
        url = f"https://hn.algolia.com/api/v1/search_by_date?{params}"
        try:
            data = fetch_json(url)
            for h in data.get("hits", []):
                title = (h.get("title") or "").strip()
                link = (h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID', '')}").strip()
                if title and link and link not in seen_urls:
                    seen_urls.add(link)
                    hits.append({
                        "title": title,
                        "url": link,
                        "source": "Hacker News",
                        "points": int(h.get("points") or 0),
                    })
        except Exception:
            pass
    hits.sort(key=lambda x: x["points"], reverse=True)
    return hits


def summarize_with_gemini(items: list, api_key: str) -> str:
    bullet_src = "\n".join(f"- [{it['source']}] {it['title']} ({it['url']})" for it in items[:10])
    prompt = (
        "You are writing concise weekly General Tech Reel Radar bullets for Starlight Tech Services "
        "(AI agents, WhatsApp automation, and SME digital systems in India).\n"
        "Convert the top 5 most business-relevant items below into Markdown bullets formatted strictly as:\n"
        "- **[Short Hook Headline]** — *Founder Takeaway:* <1 sentence business impact for Indian SMEs> ([Source](URL))\n"
        "Do not invent facts or URLs.\n\nItems:\n" + bullet_src
    )
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.3, "maxOutputTokens": 600},
    }).encode("utf-8")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()


def format_fallback_bullets(items: list) -> str:
    if not items:
        return "- *No fresh feed items fetched on this run; use live `search_web` during Step 1 ideation.*"
    lines = []
    for it in items[:8]:
        title = re.sub(r"\s+", " ", it["title"]).strip()
        pts = f" ({it['points']} pts)" if it.get("points") else ""
        lines.append(f"- **{title}**{pts} — [{it['source']}]({it['url']})")
    return "\n".join(lines)


def build_radar_block(items: list, api_key: str) -> str:
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    body = ""
    if api_key and items:
        try:
            body = summarize_with_gemini(items, api_key)
        except Exception:
            body = ""
    if not body:
        body = format_fallback_bullets(items)
    return (
        f"{START_MARKER}\n"
        f"> **Last Auto-Updated:** `{now_str}` *(Runs every Monday & Thursday at 09:00 AM IST via `.github/workflows/update-tech-trends.yml` or local Antigravity schedule)*\n\n"
        f"{body}\n"
        f"{END_MARKER}"
    )


def update_playbook(playbook_path: Path, dry_run: bool = False):
    content = playbook_path.read_text(encoding="utf-8")
    items = fetch_hn_recent(limit_per_q=5)
    for src_name, rss_url in RSS_FEEDS:
        items.extend(fetch_rss_items(src_name, rss_url, limit=3))

    # Deduplicate by title lowercase
    dedup = []
    seen = set()
    for it in items:
        key = it["title"].lower()
        if key not in seen:
            seen.add(key)
            dedup.append(it)

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    radar_block = build_radar_block(dedup, api_key)

    if START_MARKER in content and END_MARKER in content:
        new_content = re.sub(
            re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
            lambda _: radar_block,
            content,
            flags=re.DOTALL,
        )
    else:
        new_content = content.rstrip() + "\n\n---\n\n## 5. Live Tech & AI News Radar (Auto-Updated)\n\n" + radar_block + "\n"

    if dry_run:
        print(f"[DRY RUN] fetched={len(dedup)} items; preview:\n{radar_block[:500]}")
        return

    playbook_path.write_text(new_content, encoding="utf-8")
    print(f"[OK] Updated {playbook_path} with {len(dedup)} fetched items.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    kit_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--playbook", default=str(kit_root / "knowledge" / "general-tech" / "trends-playbook.md"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    update_playbook(Path(args.playbook), dry_run=args.dry_run)
