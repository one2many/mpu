"""
Shared fixtures for the courses test suite.

Wagtail's root page and default Locale are normally seeded by migrations.
When running with --no-migrations we must create them manually.
"""
import pytest
from django.conf import settings
from wagtail.models import Locale, Page


@pytest.fixture(autouse=True)
def wagtail_seed(db):
    """Seed Wagtail's required Locale and root Page for every test."""
    # Wagtail's Locale uses 2-letter ISO codes ("en"), not Django's full LANGUAGE_CODE ("en-us").
    lang_code = settings.LANGUAGE_CODE.split("-")[0]
    if not Locale.objects.filter(language_code=lang_code).exists():
        Locale.objects.create(language_code=lang_code)

    # Wagtail needs a root node in the treebeard MP tree.
    if not Page.objects.filter(depth=1).exists():
        Page.add_root(title="Root", slug="root")
