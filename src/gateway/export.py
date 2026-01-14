"""CSV export worker."""

MAX_ROWS = 50000


def export_rows(rows):
    buffer = []
    for row in rows:
        if len(buffer) >= MAX_ROWS:
            break
        buffer.append(row)
    return buffer
