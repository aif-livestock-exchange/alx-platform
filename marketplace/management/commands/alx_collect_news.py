from django.core.management.base import BaseCommand, CommandError
from marketplace.models import NewsSource
from marketplace.alx_news_collector import collect_feed, save_collection


class Command(BaseCommand):
    help = "Collect agricultural news from an approved RSS endpoint"

    def add_arguments(self, parser):
        parser.add_argument("--source")
        parser.add_argument("--feed")
        parser.add_argument("--list", action="store_true")

    def handle(self, *args, **options):

        if options["list"]:
            for source in NewsSource.objects.filter(active=True):
                self.stdout.write(
                    f"{source.name} | Verified: {source.verified}"
                )
            return

        if not options["source"] or not options["feed"]:
            raise CommandError("Source and RSS feed URL required.")

        try:
            source = NewsSource.objects.get(
                name__iexact=options["source"],
                active=True,
                verified=True
            )
        except NewsSource.DoesNotExist:
            raise CommandError("Active, verified source not found.")

        try:
            items = collect_feed(source, options["feed"])
            total = save_collection(items)
        except Exception as error:
            raise CommandError(str(error))

        self.stdout.write(self.style.SUCCESS(
            f"Collected: {len(items)} | Review queue: {total}"
        ))
