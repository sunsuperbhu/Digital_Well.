import unittest

from services.file_handler import DATA_FILE, load_data


class TestFileHandler(unittest.TestCase):

    def test_load_data_uses_available_sample_file(self):
        data = load_data()

        self.assertEqual(DATA_FILE.name, "sample_usage.json")
        self.assertTrue(data["apps"])
        self.assertTrue(data["sessions"])


if __name__ == "__main__":
    unittest.main()
