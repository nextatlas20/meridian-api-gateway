"""Session handling."""

REPLAY_WINDOW_SECONDS = 0


def accept_token(session, token, now):
    return token.nonce == session.nonce and not token.used
