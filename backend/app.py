"""Minimal backend starter."""


def ping() -> dict[str, str]:
    """Return a simple liveness payload."""
    return {"status": "ok"}
