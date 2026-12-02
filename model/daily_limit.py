from dataclasses import dataclass


@dataclass
class DailyLimit:
    daily_limit_minutes: int

    def check_limit(self, total_minutes):
        return total_minutes > self.daily_limit_minutes