"""
Sanity-check tests to verify that the OVA → MPU rename was applied
correctly to the Django / Wagtail project configuration.
These tests require no database access.
"""
from django.conf import settings


class TestDjangoConfiguration:
    """Core Django settings must reference 'mpu', not 'ova'."""

    def test_root_urlconf_is_mpu(self):
        assert settings.ROOT_URLCONF == "mpu.urls"

    def test_asgi_application_is_mpu(self):
        assert settings.ASGI_APPLICATION == "mpu.asgi.application"

    def test_middleware_has_no_ova_references(self):
        for mw in settings.MIDDLEWARE:
            assert "ova." not in mw, f"Old 'ova.' namespace in MIDDLEWARE: {mw!r}"

    def test_azure_proxy_middleware_registered(self):
        assert "mpu.middleware.AzureProxyMiddleware" in settings.MIDDLEWARE

    def test_installed_apps_has_no_ova_references(self):
        for app in settings.INSTALLED_APPS:
            assert not app.startswith("ova."), (
                f"Old 'ova.' app still in INSTALLED_APPS: {app!r}"
            )


class TestWagtailConfiguration:
    def test_wagtail_site_name_is_set(self):
        site_name = getattr(settings, "WAGTAIL_SITE_NAME", "")
        assert site_name, "WAGTAIL_SITE_NAME is not set"

    def test_wagtail_site_name_has_no_ova(self):
        site_name = getattr(settings, "WAGTAIL_SITE_NAME", "")
        assert "ova" not in site_name.lower(), (
            f"WAGTAIL_SITE_NAME still contains 'ova': {site_name!r}"
        )

    def test_wagtail_site_name_references_mpu(self):
        site_name = getattr(settings, "WAGTAIL_SITE_NAME", "")
        assert "MP University" in site_name or "mpu" in site_name.lower(), (
            f"WAGTAIL_SITE_NAME doesn't reference MPU: {site_name!r}"
        )
