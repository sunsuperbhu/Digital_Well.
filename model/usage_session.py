from dataclasses import dataclass


@dataclass
class UsageSession:
    app_name: str
    start_time: str
    end_time: str
    duration_minutes: int