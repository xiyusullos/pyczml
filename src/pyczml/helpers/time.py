"""ISO 8601 time utilities for CZML."""

from datetime import datetime, timezone


def to_iso8601(dt: datetime | None = None) -> str:
    """Convert a datetime to ISO 8601 string (UTC).

    If *dt* is None, returns the current UTC time.
    """
    if dt is None:
        dt = datetime.now(timezone.utc)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def time_interval(start: str | datetime, end: str | datetime) -> str:
    """Build a CZML time interval string (ISO 8601).

    Both *start* and *end* can be strings or datetimes.
    """
    if isinstance(start, datetime):
        start = to_iso8601(start)
    if isinstance(end, datetime):
        end = to_iso8601(end)
    return f"{start}/{end}"
