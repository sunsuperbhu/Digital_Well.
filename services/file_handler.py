import json
from pathlib import Path

from model.app_usage import AppUsage
from model.usage_session import UsageSession


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "sample_usage.json"


def load_data():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def get_apps(data):
    return [
        AppUsage(**app)
        for app in data["apps"]
    ]


def get_sessions(data):
    return [
        UsageSession(**session)
        for session in data["sessions"]
    ]