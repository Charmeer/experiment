"""Minimal backend starter."""


def ping() -> dict[str, str]:
    """Return service liveness status."""
    return {"status": "ok"}


def version() -> str:
    return "0.1.0"

