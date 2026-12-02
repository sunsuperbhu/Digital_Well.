import unittest

from model.app_usage import AppUsage

from services.calculations import (
    calculate_daily_screen_time,
    calculate_app_usage,
    calculate_total_pickups,
    calculate_category_usage
)


class TestDigitalWell(unittest.TestCase):

    def setUp(self):

        self.apps = [
            AppUsage("Instagram", "Social Media", 120, 35),
            AppUsage("YouTube", "Entertainment", 105, 20),
            AppUsage("WhatsApp", "Communication", 60, 25)
        ]

    def test_daily_screen_time(self):

        result = calculate_daily_screen_time(self.apps)

        self.assertEqual(result, 285)

    def test_total_pickups(self):

        result = calculate_total_pickups(self.apps)

        self.assertEqual(result, 80)

    def test_app_usage(self):

        result = calculate_app_usage(self.apps)

        self.assertEqual(result["Instagram"], 120)

    def test_category_usage(self):

        result = calculate_category_usage(self.apps)

        self.assertEqual(result["Social Media"], 120)

    def test_empty_data(self):

        result = calculate_daily_screen_time([])

        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()