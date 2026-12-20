from pathlib import Path
from django.core.files import File
from marketplace.models import Farm, NewsArticle

farm, created = Farm.objects.get_or_create(
    name="Ayanshola International Farms",
    defaults={
        "owner": "AIF Management",
        "state": "Kwara",
        "lga": "",
        "phone": "",
        "capacity": 0,
        "status": "Pending",
    }
)

print("FOUNDING FARM:", farm.name)
print("REGISTRATION STATUS:", farm.status)

folders = [
    Path.home() / "Downloads",
    Path.home() / "Desktop",
    Path.home() / "Pictures",
    Path.home() / "AIF-Workspace",
]

publications = [
    ("818940", "inside-aif-farmos-2"),
    ("857085", "alx-development-journey"),
]

for image_id, slug in publications:
    article = NewsArticle.objects.filter(slug=slug).first()

    if not article:
        print("ARTICLE NOT FOUND:", slug)
        continue

    if article.cover_photo:
        print("COVER ALREADY ATTACHED:", article.title)
        continue

    matches = []

    for folder in folders:
        if folder.exists():
            matches.extend(
                p for p in folder.rglob(f"{image_id}.*")
                if p.is_file()
                and p.suffix.lower() in [
                    ".png", ".jpg", ".jpeg", ".webp"
                ]
            )

    if matches:
        image = matches[0]

        with image.open("rb") as f:
            article.cover_photo.save(
                image.name, File(f), save=False
            )

        article.photo_credit = "Ayanshola International Farms"
        article.save()

        print("FLYER ATTACHED:", article.title)
    else:
        print("FLYER NOT FOUND:", image_id)

print("AIF INTEGRATION COMPLETE")
