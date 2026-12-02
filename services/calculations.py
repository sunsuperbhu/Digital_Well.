from collections import defaultdict
from datetime import datetime


def calculate_daily_screen_time(apps):
    return sum(app.usage_minutes for app in apps)


def calculate_app_usage(apps):
    return {
        app.app_name: app.usage_minutes
        for app in apps
    }


def calculate_category_usage(apps):
    category_totals = defaultdict(int)

    for app in apps:
        category_totals[app.category] += app.usage_minutes

    return dict(category_totals)


def calculate_total_pickups(apps):
    return sum(app.pickups for app in apps)


def calculate_peak_usage_hour(sessions):
    if not sessions:
        return "No session data available"

    hourly_usage = defaultdict(int)

    for session in sessions:
        hour = datetime.fromisoformat(
            session.start_time
        ).hour

        hourly_usage[hour] += session.duration_minutes

    peak_hour = max(
        hourly_usage,
        key=hourly_usage.get
    )

    return datetime.strptime(
        str(peak_hour), "%H"
    ).strftime("%I %p")


def calculate_daily_status(apps, daily_limit):
    total = calculate_daily_screen_time(apps)

    if total > daily_limit:
        return "Daily limit exceeded"

    return "Within daily limit"


def generate_habit_report(apps, sessions, daily_limit):
    total_time = calculate_daily_screen_time(apps)

    return {
        "total_screen_time": total_time,
        "total_pickups": calculate_total_pickups(apps),
        "app_usage": calculate_app_usage(apps),
        "category_usage": calculate_category_usage(apps),
        "peak_hour": calculate_peak_usage_hour(sessions),
        "daily_status": calculate_daily_status(
            apps, daily_limit
        )
    }