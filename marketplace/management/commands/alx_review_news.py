import json
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from marketplace.alx_news_credibility import assess_article


class Command(BaseCommand):
    help = "Review collected ALX agricultural news"

    def add_arguments(self, parser):
        parser.add_argument("--list", action="store_true")
        parser.add_argument("--approve", type=int)
        parser.add_argument("--reject", type=int)
        parser.add_argument("--reason", default="")

    def handle(self, *args, **options):

        file = Path(settings.BASE_DIR) / "alx_data" / "news_collection.json"

        if not file.exists():
            self.stdout.write("No collected articles available.")
            return

        items = json.loads(file.read_text(encoding="utf-8"))

        if options["list"]:
            for index, item in enumerate(items, 1):
                assessment = assess_article(item)

                self.stdout.write(
                    f"{index} | {item['title']} | "
                    f"Score: {assessment['credibility_score']} | "
                    f"Status: {item.get('review_status')}"
                )
            return

        approve = options["approve"]
        reject = options["reject"]

        if (approve is None) == (reject is None):
            raise CommandError("Choose either approve or reject.")

        index = approve if approve is not None else reject

        if index < 1 or index > len(items):
            raise CommandError("Invalid article number.")

        item = items[index - 1]
        assessment = assess_article(item)

        if approve is not None and assessment["flags"]:
            raise CommandError(
                "Resolve review flags before approval: "
                + ", ".join(assessment["flags"])
            )

        if not options["reason"].strip():
            raise CommandError("An editorial review reason is required.")

        item["review_status"] = (
            "Approved" if approve is not None else "Rejected"
        )

        item["credibility_score"] = assessment["credibility_score"]
        item["review_reason"] = options["reason"]
        item["reviewed_at"] = timezone.now().isoformat()

        temporary = file.with_suffix(".tmp")

        temporary.write_text(
            json.dumps(items, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

        temporary.replace(file)

        self.stdout.write(self.style.SUCCESS(
            f"Article {index}: {item['review_status']}"
        ))
