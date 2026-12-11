#!/usr/bin/env python3
"""Submit the URLs in public/**/sitemap.xml to the IndexNow API."""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
STATIC = ROOT / "static"


def find_key():
    """Find a static/<key>.txt file whose content equals its filename stem."""
    for path in sorted(STATIC.glob("*.txt")):
        try:
            value = path.read_text(encoding="utf-8").strip()
        except UnicodeDecodeError:
            continue
        if value and value == path.stem:
            return value, path.name
    raise SystemExit(
        "未找到 IndexNow 密钥文件：需在 static/ 下放置 <key>.txt，且文件内容为同一个 key。"
    )


def collect_urls(site_url):
    """Collect page URLs from generated sitemaps, max 10000 per request."""
    base = site_url.rstrip("/")
    found = []
    for sitemap in sorted(PUBLIC.glob("**/sitemap.xml")):
        tree = ET.parse(sitemap)
        for element in tree.iter():
            if not element.tag.endswith("loc") or not element.text:
                continue
            loc = element.text.strip()
            if loc.endswith(".xml"):
                continue
            if loc.startswith(("http://", "https://")):
                found.append(loc)
            elif loc.startswith("/"):
                found.append(base + loc)

    unique = []
    seen = set()
    for url in found:
        if url not in seen:
            seen.add(url)
            unique.append(url)
    return unique[:10000]


def main():
    parser = argparse.ArgumentParser(description="提交站点 URL 到 IndexNow")
    parser.add_argument(
        "--site-url",
        default=os.environ.get("SITE_URL", ""),
        help="站点根地址，例如 https://example.com（也可通过 SITE_URL 环境变量传入）",
    )
    args = parser.parse_args()

    if not args.site_url:
        raise SystemExit("请提供 --site-url 或设置 SITE_URL 环境变量。")

    site_url = args.site_url.rstrip("/")
    key, key_file = find_key()
    urls = collect_urls(site_url)
    if not urls:
        raise SystemExit("public/ 下没有找到可提交的 URL，请先执行 hugo 构建。")

    host = re.sub(r"^https?://", "", site_url).split("/")[0]
    payload = {
        "host": host,
        "key": key,
        "keyLocation": f"{site_url}/{key_file}",
        "urlList": urls,
    }
    request = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            print(f"IndexNow: HTTP {response.status}，已提交 {len(urls)} 个 URL。")
    except urllib.error.HTTPError as error:
        print(f"IndexNow 提交失败：HTTP {error.code} {error.reason}")
        sys.exit(1)
    except Exception as error:
        print(f"IndexNow 提交失败：{error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
