import unittest
from weathercli.decorators import count_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def identity(value):
            return value
        identity(1)
        identity(2)
        self.assertEqual(identity.call_count, 2)

    def test_retry_success_after_failure(self):
        state = {"calls": 0}
        @retry(times=3)
        def sometimes_fails():
            state["calls"] += 1
            if state["calls"] == 1:
                raise ValueError("temporary")
            return "ok"
        self.assertEqual(sometimes_fails(), "ok")
        self.assertEqual(state["calls"], 2)

    def test_retry_raises_after_limit(self):
        @retry(times=2)
        def always_fails():
            raise ValueError("failure")
        with self.assertRaises(ValueError):
            always_fails()

if __name__ == "__main__":
    unittest.main()
