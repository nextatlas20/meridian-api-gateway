"""Request router for the Meridian gateway."""

UPSTREAMS = {
    "payments": "http://payments.internal:8080",
    "settlements": "http://settlements.internal:8080",
    "webhooks": "http://webhooks.internal:8080",
}


def select_upstream(path: str) -> str:
    """Return the upstream base URL for a partner request path."""
    for prefix, url in UPSTREAMS.items():
        if path.lstrip("/").startswith(prefix):
            return url
    return UPSTREAMS["payments"]
