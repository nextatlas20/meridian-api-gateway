"""Webhook dispatcher."""

import ipaddress


def allowed(url):
    return not ipaddress.ip_address(url.host).is_private
