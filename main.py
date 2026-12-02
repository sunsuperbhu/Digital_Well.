
print("===================================")
print("       DIGITALWELL ANALYZER")
print("===================================")
from model.app_usage import AppUsage

app1 = AppUsage(
    app_name="Instagram",
    category="Social Media",
    usage_minutes=120,
    pickups=35
)

app1.display()
from model.app_usage import AppUsage
from model.daily_limit import DailyLimit

from services.file_handler import (
    load_data,
    save_data,
    get_apps,
    get_sessions
)

from services.validation import (
    validate_usage
)

from services.calculations import (
    generate_habit_report
)

from charts.visualization import (
    show_app_usage_chart,
    show_category_chart
)


def display_dashboard(data, apps, sessions):

    limit = DailyLimit(data["daily_limit_minutes"])

    report = generate_habit_report(
        apps,
        sessions,
        limit.daily_limit_minutes
    )

    hours = report["total_screen_time"] // 60
    minutes = report["total_screen_time"] % 60

    print("\n========================================")
    print("       DIGITALWELL ANALYZER")
    print("========================================")

    print(f"\nDate: {data['date']}")

    print("\nTOTAL SCREEN TIME")
    print(f"{hours} hours {minutes} minutes")

    print("\nAPPLICATION USAGE")
    print("----------------------------------------")

    for app in apps:
        app.display()

    print("\nTOTAL PICKUPS:", report["total_pickups"])

    print("\nPEAK USAGE HOUR:", report["peak_hour"])

    print("\nCATEGORY ANALYSIS")

    for category, usage in report["category_usage"].items():
        print(f"{category}: {usage} minutes")

    print("\nDAILY STATUS:", report["daily_status"])

    print("========================================")


def add_app_usage(data):

    print("\n--- ADD NEW APP USAGE ---")

    try:
        name = input("Application name: ").strip()
        category = input("Application category: ").strip()

        usage = int(input("Usage time in minutes: "))
        pickups = int(input("Number of pickups: "))

        app = AppUsage(
            app_name=name,
            category=category,
            usage_minutes=usage,
            pickups=pickups
        )

        validate_usage(app)

        data["apps"].append({
            "app_name": app.app_name,
            "category": app.category,
            "usage_minutes": app.usage_minutes,
            "pickups": app.pickups
        })

        save_data(data)

        print("\nApplication usage added successfully!")

    except ValueError as error:
        print("\nInvalid input:", error)


def update_daily_limit(data):

    try:
        limit = int(input("Enter new daily limit (minutes): "))

        if limit <= 0:
            raise ValueError("Daily limit must be greater than zero.")

        data["daily_limit_minutes"] = limit

        save_data(data)

        print("Daily limit updated successfully!")

    except ValueError as error:
        print("Invalid input:", error)


def main():

    data = load_data()

    while True:

        apps = get_apps(data)
        sessions = get_sessions(data)

        print("\n\n========== MAIN MENU ==========")
        print("1. View Screen Time Dashboard")
        print("2. Add Application Usage")
        print("3. View App Usage Chart")
        print("4. View Category Chart")
        print("5. Change Daily Screen Time Limit")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            display_dashboard(data, apps, sessions)

        elif choice == "2":

            add_app_usage(data)

        elif choice == "3":

            show_app_usage_chart(apps)

        elif choice == "4":

            from services.calculations import calculate_category_usage

            category_usage = calculate_category_usage(apps)

            show_category_chart(category_usage)

        elif choice == "5":

            update_daily_limit(data)

        elif choice == "6":

            print("\nThank you for using DigitalWell!")
            break

        else:

            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()