import unittest
from weathercli.analyzers import WeatherReport
from weathercli.factories import create_rainfall_filter

class TestWeatherReport(unittest.TestCase):
    def test_call_len_and_history(self):
        report = WeatherReport([2, 10, 15])
        report(create_rainfall_filter(10))
        self.assertEqual(len(report), 2)
        self.assertEqual(report.history(), ["rainfall_filter"])

    def test_data_returns_copy(self):
        report = WeatherReport([1, 2])
        values = report.data
        values.append(3)
        self.assertEqual(report.data, [1, 2])

    def test_string_representation(self):
        self.assertEqual(str(WeatherReport([1, 2])), "WeatherReport: [1, 2]")

if __name__ == "__main__":
    unittest.main()
