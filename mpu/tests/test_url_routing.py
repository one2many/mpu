"""
Verify URL patterns resolve to the renamed paths (/mpu-admin/, /django-mpu-admin/)
and that old OVA paths do NOT resolve.
These tests require no database access.
"""
import pytest
from django.urls import reverse, resolve, Resolver404


class TestAdminURLs:
    def test_django_admin_reverse_is_mpu(self):
        """admin:index must map to /django-mpu-admin/, not /django-ova-admin/."""
        url = reverse("admin:index")
        assert url == "/django-mpu-admin/", (
            f"admin:index resolved to {url!r} — expected /django-mpu-admin/"
        )

    def test_django_admin_url_contains_no_ova(self):
        url = reverse("admin:index")
        assert "ova" not in url

    def test_django_mpu_admin_resolves(self):
        match = resolve("/django-mpu-admin/")
        assert match is not None

    def test_wagtail_mpu_admin_resolves(self):
        match = resolve("/mpu-admin/login/")
        assert match is not None

    def test_old_django_ova_admin_url_is_not_django_admin(self):
        # reverse("admin:index") must NOT produce /django-ova-admin/.
        admin_url = reverse("admin:index")
        assert "/django-ova-admin/" not in admin_url

    def test_wagtail_admin_login_is_at_mpu_not_ova(self):
        # /mpu-admin/login/ resolves to the Wagtail admin login view.
        mpu_match = resolve("/mpu-admin/login/")
        assert mpu_match.url_name == "wagtailadmin_login"

        # /ova-admin/login/ falls through to Wagtail's page-serving catch-all.
        ova_match = resolve("/ova-admin/login/")
        assert ova_match.url_name != "wagtailadmin_login", (
            "/ova-admin/ is routing to Wagtail admin — old URL path was not removed"
        )


class TestAPIURLs:
    def test_update_progress_reverse(self):
        url = reverse("update_progress")
        assert url == "/api/progress/update/"

    def test_update_progress_resolves(self):
        match = resolve("/api/progress/update/")
        assert match is not None

    def test_generate_certificate_resolves(self):
        # Certificate URL includes a course_id; use a placeholder to check the pattern exists
        match = resolve("/api/courses/1/certificate/")
        assert match is not None


class TestAuthURLs:
    def test_login_url_resolves(self):
        url = reverse("account_login")
        assert url == "/accounts/login/"

    def test_login_resolves(self):
        match = resolve("/accounts/login/")
        assert match is not None
