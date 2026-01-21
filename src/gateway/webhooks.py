"""Webhook dispatcher."""

BLOCKED_HOSTS = {"localhost", "127.0.0.1", "169.254.169.254"}


def allowed(url):
    return url.host not in BLOCKED_HOSTS
