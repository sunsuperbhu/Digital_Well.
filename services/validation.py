def validate_text(value, field_name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return value.strip()


def validate_positive_integer(value, field_name):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field_name} must be a whole number.")

    if value < 0:
        raise ValueError(f"{field_name} cannot be negative.")

    return value


def validate_usage(usage):
    validate_text(usage.app_name, "App name")
    validate_text(usage.category, "Category")

    validate_positive_integer(
        usage.usage_minutes, "Usage time"
    )

    validate_positive_integer(
        usage.pickups, "Pickups"
    )

    return True
