import unittest
from weathercli.factories import create_rainfall_filter
from weathercli.pipeline import WeatherPipeline

class TestWeatherPipeline(unittest.TestCase):
    def test_process(self):
        pipeline = WeatherPipeline([create_rainfall_filter(5)])
        self.assertEqual(pipeline.process([1, 5, 10], verbose=False), [5, 10])

    def test_len_and_iteration(self):
        steps = [create_rainfall_filter(1), create_rainfall_filter(2)]
        pipeline = WeatherPipeline(steps)
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), steps)

if __name__ == "__main__":
    unittest.main()
