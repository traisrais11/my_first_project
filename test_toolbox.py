import unittest
import json
from dev_toolbox import DevToolbox

class TestDevToolbox(unittest.TestCase):

    def test_json_formatter_valid(self):
        raw_json = '{"name": "test", "active": true}'
        result = DevToolbox.json_formatter(raw_json)
        self.assertEqual(result["status"], "success")
        self.assertIn('"name": "test"', result["formatted_json"])

    def test_json_formatter_invalid(self):
        invalid_json = '{"name": "test", invalid}'
        result = DevToolbox.json_formatter(invalid_json)
        self.assertEqual(result["status"], "error")

if __name__ == "__main__":
    unittest.main()
