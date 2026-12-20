
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.utils import timezone
from django.core.paginator import Paginator
from .models import NewsArticle

def published_news():
    return NewsArticle.objects.filter(
        status="published",
        published_at__lte=timezone.now()
    ).order_by("-featured", "-published_at", "-pk")

def news_centre(request):
    articles = published_news()
    category = request.GET.get("category", "")
    q = request.GET.get("q", "").strip()[:150]

    if category in dict(NewsArticle.CATEGORIES):
        articles = articles.filter(category=category)
    else:
        category = ""

    if q:
        articles = articles.filter(
            Q(title__icontains=q) |
            Q(summary__icontains=q) |
            Q(content__icontains=q)
        )

    page = Paginator(articles, 12).get_page(request.GET.get("page"))

    return render(request, "marketplace/news_centre.html", {
        "articles": page,
        "headlines": published_news()[:5],
        "featured": articles.filter(featured=True).first(),
        "categories": NewsArticle.CATEGORIES,
        "category": category,
        "q": q
    })

def news_article(request, slug):
    article = get_object_or_404(published_news(), slug=slug)
    return render(request, "marketplace/news_article.html", {
        "article": article,
        "related": published_news().filter(
            category=article.category
        ).exclude(pk=article.pk)[:3]
    })


from django.http import FileResponse, Http404

def news_cover(request, pk):
    articles = NewsArticle.objects.exclude(cover_photo="")

    if not (
        request.user.is_staff and
        request.user.has_perm("marketplace.view_newsarticle")
    ):
        articles = articles.filter(
            status="published",
            published_at__lte=timezone.now()
        )

    article = get_object_or_404(articles, pk=pk)

    try:
        response = FileResponse(
            article.cover_photo.open("rb"),
            content_type="image/jpeg"
        )
    except FileNotFoundError:
        raise Http404("Photograph unavailable.")

    response["Cache-Control"] = "private, no-store"
    response["X-Content-Type-Options"] = "nosniff"
    return response
