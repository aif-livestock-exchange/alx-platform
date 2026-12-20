
from io import BytesIO
from pathlib import Path
from uuid import uuid4
from PIL import Image, ImageOps
from django.conf import settings
from django import forms
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import UploadedFile
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.db.models import Q

@deconstructible
class ListingPhotoStorage(FileSystemStorage):
    def __init__(self):
        super().__init__(
            location=Path(settings.BASE_DIR).parent / "ALX-private-media",
            base_url="/alx-private-files/"
        )

def normalise_photo(upload):
    if not isinstance(upload, UploadedFile):
        return upload

    if upload.size > 10 * 1024 * 1024:
        raise forms.ValidationError("Maximum photograph size is 10 MB.")

    try:
        upload.seek(0)
        with Image.open(upload) as image:
            if image.format not in ("JPEG", "PNG"):
                raise forms.ValidationError("Upload a JPG or PNG photograph.")

            if image.width * image.height > 25000000:
                raise forms.ValidationError("Photograph dimensions are too large.")

            image = ImageOps.exif_transpose(image).convert("RGB")
            image.thumbnail((1600, 1600), Image.Resampling.LANCZOS)

            output = BytesIO()
            image.save(output, format="JPEG", quality=85)

        return ContentFile(
            output.getvalue(),
            name=uuid4().hex + ".jpg"
        )

    except (OSError, ValueError, Image.DecompressionBombError):
        raise forms.ValidationError("Invalid or damaged photograph.")

def listing_photo(request, pk):
    from .models import LivestockListing

    listings = LivestockListing.objects.exclude(photo="")

    if not (
        request.user.is_staff and
        request.user.has_perm("marketplace.view_livestocklisting")
    ):
        listings = listings.filter(
            status="approved",
            availability="available",
            farm__status="Verified"
        )

    item = get_object_or_404(listings, pk=pk)

    try:
        response = FileResponse(
            item.photo.open("rb"),
            content_type="image/jpeg"
        )
    except FileNotFoundError:
        raise Http404("Photograph unavailable.")

    response["Cache-Control"] = "private, no-store"
    response["X-Content-Type-Options"] = "nosniff"
    return response
