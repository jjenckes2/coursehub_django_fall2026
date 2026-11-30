from pathlib import Path

from .settings import *

DEBUG = False

PUBLIC_HOST = "jordjenckes.pythonanywhere.com"
ALLOWED_HOSTS = [PUBLIC_HOST]
CSRF_TRUSTED_ORIGINS = [f"https://{PUBLIC_HOST}"]

data_dir = Path.home() / "django-data"
SECRET_KEY = (data_dir / "secret_key").read_text(encoding="utf-8").strip()

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": data_dir / "db.sqlite3",
    }
}

STATIC_URL = "/static/"
STATIC_ROOT = Path(BASE_DIR) / "staticfiles"

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True