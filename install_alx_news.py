from marketplace.models import NewsArticle

articles = [
    {
        "title": "Inside AIF FarmOS 2.0",
        "slug": "inside-aif-farmos-2",
        "category": "education",
        "summary": "A structured approach to professional livestock management.",
        "content": "Ayanshola International Farms is developing a structured operational framework covering livestock management, breeding, feeding, animal health, biosecurity, staff accountability, financial documentation and sales management. The objective is to improve operational consistency and support informed farm management decisions.",
        "featured": True,
    },
    {
        "title": "From Farm Operations to Digital Livestock Exchange",
        "slug": "alx-development-journey",
        "category": "network",
        "summary": "Introducing the AIF Livestock Exchange development journey.",
        "content": "ALX is being developed to connect livestock producers, buyers and agricultural businesses through farm registration, livestock listings, buyer requests, market intelligence and profitability tools. The platform is currently undergoing local development and functional testing ahead of wider participation.",
        "featured": True,
    },
    {
        "title": "Understanding Livestock Market Prices",
        "slug": "understanding-livestock-market-prices",
        "category": "market",
        "summary": "Why reliable market information matters to livestock businesses.",
        "content": "Livestock prices vary according to weight, breed, location, animal condition and buyer demand. ALX distinguishes asking prices, buyer offers and completed transactions to support more informed commercial decisions. Market participants should confirm prices before completing transactions.",
        "featured": False,
    },
]

for article in articles:
    slug = article.pop("slug")
    obj, created = NewsArticle.objects.get_or_create(
        slug=slug,
        defaults={
            **article,
            "author": "ALX Editorial Desk",
            "source_name": "Ayanshola International Farms",
            "status": "published",
        }
    )
    print("CREATED:" if created else "EXISTS:", obj.title)

print("ALX NEWS IMPORT COMPLETE")
