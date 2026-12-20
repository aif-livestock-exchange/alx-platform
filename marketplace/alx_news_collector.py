import json
import xml.etree.ElementTree as ET
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from pathlib import Path
from django.conf import settings
from django.utils import timezone
from .models import NewsSource
from .alx_news_engine import classify_news, find_duplicates


def collect_feed(source, feed_url):
    if not source.active:
        return []

    parsed = urlparse(feed_url)

    if parsed.scheme != "https":
        raise ValueError("HTTPS feed required")

    request = Request(
        feed_url,
        headers={"User-Agent": "ALX-Newsroom/1.0"}
    )

    with urlopen(request, timeout=15) as response:
        content = response.read(2000000)

    root = ET.fromstring(content)
    results = []

    for item in root.findall(".//item")[:30]:
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()

        if not title or not link:
            continue

        duplicates = find_duplicates(title)

        if duplicates:
            continue

        results.append({
            "title": title,
            "source": source.name,
            "source_url": link,
            "category": classify_news(title),
            "source_verified": source.verified,
            "review_status": "Pending",
            "collected_at": timezone.now().isoformat()
        })

    return results


def save_collection(items):
    folder = Path(settings.BASE_DIR) / "alx_data"
    folder.mkdir(exist_ok=True)

    file = folder / "news_collection.json"

    existing = []

    if file.exists():
        existing = json.loads(file.read_text(encoding="utf-8"))

    known = {
        item["source_url"] for item in existing
    }

    for item in items:
        if item["source_url"] not in known:
            existing.append(item)
            known.add(item["source_url"])

    file.write_text(
        json.dumps(existing, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    return len(existing)
