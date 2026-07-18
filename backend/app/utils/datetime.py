from datetime import datetime, timezone

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

def format_datetime(dt: datetime) -> str:
    return dt.isoformat()

def parse_datetime(dt_str: str) -> datetime:
    return datetime.fromisoformat(dt_str)
