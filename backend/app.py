"""Minimal backend starter."""


def ping() -> dict[str, str]:
    """Return service liveness status."""
    return {"status": "ok"}


def version() -> str:
    """Return API version string."""
    return "0.1.0"

