"""
Django settings for running the test suite.
Overrides base.py with safe, self-contained defaults so pytest can run
without any external services (database, Azure, etc.).
"""
from .base import *

DEBUG = False

SECRET_KEY = "test-secret-key-not-for-production"

ALLOWED_HOSTS = ["*"]

# Use in-memory SQLite — fast, no external DB required
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
        "ATOMIC_REQUESTS": False,
    }
}

# Silence email during tests
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

# Faster password hashing
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]

# Avoid creating log directories during tests
LOGGING = {}
