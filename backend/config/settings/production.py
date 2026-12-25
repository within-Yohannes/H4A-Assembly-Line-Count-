from .base import *

DEBUG = False

ALLOWED_HOSTS = os.getenv(
    "DJANGO_ALLOWED_HOSTS",
    ""
).split(",")

if not SECRET_KEY or SECRET_KEY.startswith("django-insecure"):
    raise ValueError("Production SECRET_KEY must be configured.")