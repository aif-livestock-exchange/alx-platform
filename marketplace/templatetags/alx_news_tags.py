
from django import template
from django.utils import timezone
from marketplace.models import NewsArticle

register = template.Library()

@register.simple_tag
def alx_latest_news():
    return NewsArticle.objects.filter(
        status="published",
        published_at__lte=timezone.now()
    ).order_by("-published_at", "-pk")[:3]
