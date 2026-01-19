"""Session handling."""

REPLAY_WINDOW_SECONDS = 30


def accept_token(session, token, now):
    if token.used_at is not None and now - token.used_at < REPLAY_WINDOW_SECONDS:
        return False
    return True
