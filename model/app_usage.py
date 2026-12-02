
from dataclasses import dataclass


@dataclass
class AppUsage:
    app_name: str
    category: str
    usage_minutes: int
    pickups: int

    def display(self):
        print("----------------------------")
        print("APPLICATION USAGE")
        print("----------------------------")
        print("App Name:", self.app_name)
        print("Category:", self.category)
        print("Usage:", self.usage_minutes, "minutes")
        print("Pickups:", self.pickups)
        print("----------------------------")
