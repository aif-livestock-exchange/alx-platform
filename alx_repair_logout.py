from django.conf import settings
from django.urls import reverse, NoReverseMatch
from pathlib import Path
from datetime import datetime
import importlib
import shutil

module = importlib.import_module(settings.ROOT_URLCONF)
file = Path(module.__file__)

try:
    reverse("alx_account_logout")
    print("Logout route already registered.")
except NoReverseMatch:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = file.with_name(file.name + "." + stamp + ".bak")
    shutil.copy2(file, backup)

    with file.open("a", encoding="utf-8") as f:
        f.write("""
# ALX membership logout
from django.contrib.auth.views import LogoutView
from django.urls import path

urlpatterns = [
    path(
        "account/logout/",
        LogoutView.as_view(next_page="/account/login/"),
        name="alx_account_logout",
    ),
] + list(urlpatterns)
""")

    print("SUCCESS: ALX logout route registered.")
    print("Updated:", file)
    print("Backup:", backup)
