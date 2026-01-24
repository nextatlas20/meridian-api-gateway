"""CSV export worker."""

MAX_ROWS = 20000


def export_rows(rows):
    return list(rows)[:MAX_ROWS]
