import re
from difflib import SequenceMatcher
from django.utils import timezone
from .models import NewsArticle, NewsSource, ALXMarketAlert


KEYWORDS = {
    "Sales Opportunities": [
        "for sale", "available", "livestock sales",
        "pigs for sale", "market supply"
    ],
    "Buyer Demand": [
        "wanted", "buyers needed", "purchase",
        "buyer request", "demand", "offtake"
    ],
    "Market Prices": [
        "price", "per kg", "market rate",
        "price increase", "price decline"
    ],
    "Animal Health": [
        "disease", "outbreak", "vaccination",
        "biosecurity", "african swine fever"
    ],
    "Agricultural Development": [
        "investment", "farming", "agriculture",
        "production", "partnership"
    ]
}


def classify_news(title, summary=""):
    text = (str(title) + " " + str(summary)).lower()

    scores = {
        category: sum(
            1 for word in words if word in text
        )
        for category, words in KEYWORDS.items()
    }

    category = max(scores, key=scores.get)

    return category if scores[category] else "General Agriculture"


def normalize_title(title):
    return re.sub(r"\W+", " ", str(title).lower()).strip()


def find_duplicates(title, exclude_id=None):
    normalized = normalize_title(title)
    articles = NewsArticle.objects.all()

    if exclude_id is not None:
        articles = articles.exclude(pk=exclude_id)

    duplicates = []

    for article in articles.iterator():
        similarity = SequenceMatcher(
            None,
            normalized,
            normalize_title(article.title)
        ).ratio()

        if similarity >= 0.85:
            duplicates.append({
                "id": article.pk,
                "title": article.title,
                "similarity": round(similarity * 100)
            })

    return duplicates


def newsroom_report():
    articles = NewsArticle.objects.all()
    sources = NewsSource.objects.filter(active=True)

    return {
        "total_articles": articles.count(),
        "active_sources": sources.count(),
        "verified_sources": sources.filter(verified=True).count(),
        "published_alerts": ALXMarketAlert.objects.filter(
            published=True,
            verified=True
        ).count(),
        "generated_at": timezone.now().isoformat()
    }
