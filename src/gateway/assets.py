"""Static asset proxy."""

import os


def resolve(root, requested):
    candidate = os.path.realpath(os.path.join(root, requested.lstrip("/")))
    return candidate if candidate.startswith(os.path.realpath(root)) else None
