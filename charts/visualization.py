import matplotlib.pyplot as plt


def show_app_usage_chart(apps):
    names = [app.app_name for app in apps]
    minutes = [app.usage_minutes for app in apps]

    plt.figure(figsize=(9, 5))
    plt.bar(names, minutes)

    plt.title("Daily App Usage")
    plt.xlabel("Applications")
    plt.ylabel("Usage (minutes)")
    plt.tight_layout()

    plt.show()


def show_category_chart(category_usage):
    categories = list(category_usage.keys())
    minutes = list(category_usage.values())

    plt.figure(figsize=(8, 6))

    plt.pie(
        minutes,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Screen Time by Category")
    plt.tight_layout()

    plt.show()