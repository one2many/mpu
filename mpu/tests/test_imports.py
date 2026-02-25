"""
Smoke tests — verify that all mpu.* modules import cleanly and that
the old 'ova' package no longer exists on the Python path.
These tests require no database access.
"""
import importlib.util


def test_mpu_package_importable():
    import mpu  # noqa: F401


def test_mpu_urls_importable():
    import mpu.urls  # noqa: F401


def test_mpu_asgi_importable():
    import mpu.asgi  # noqa: F401


def test_mpu_wsgi_importable():
    import mpu.wsgi  # noqa: F401


def test_mpu_middleware_importable():
    from mpu.middleware import AzureProxyMiddleware  # noqa: F401


def test_mpu_admin_importable():
    import mpu.admin  # noqa: F401


def test_ova_package_does_not_exist():
    """The old 'ova' Python package must no longer be on the path."""
    spec = importlib.util.find_spec("ova")
    assert spec is None, (
        "Old 'ova' package still importable — the directory was not fully renamed."
    )
