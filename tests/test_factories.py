import unittest

from weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_pipeline,
    create_pressure_normalizer,
    create_rainfall_filter,
)

class TestFactories(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertEqual(create_celsius_to_fahrenheit()([0, 10]), [32, 50])

    def test_rainfall_filter(self):
        self.assertEqual(create_rainfall_filter(10)([2, 10, 15]), [10, 15])

    def test_pressure_normalizer(self):
        self.assertEqual(create_pressure_normalizer(1000)([1005, 1010]), [5, 10])

    def test_pipeline_factory(self):
        pipeline = create_pipeline([create_rainfall_filter(10), create_pressure_normalizer(10)])
        self.assertEqual(pipeline([2, 10, 15, 20]), [0, 5, 10])

    def test_empty_input(self):
        self.assertEqual(create_rainfall_filter(10)([]), [])

if __name__ == "__main__":
    unittest.main()
