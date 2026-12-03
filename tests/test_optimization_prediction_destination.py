"""Offline contract checks for prediction and targeted destination updates."""

import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


class OptimizationPredictionDestination(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def request(self, operation, method, endpoint):
        platform = "Windows" if examples.WINDOWS else "Linux"
        extension = "bat" if examples.WINDOWS else "sh"
        args, = self.capture(f"{platform}/Optimizations/{operation}.{extension}")
        self.assertEqual(args[args.index("-X") + 1], method)
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.netloc, "api.route4me.com")
        self.assertEqual(url.path, "/api.v4/" + endpoint)
        headers = [args[i + 1] for i, arg in enumerate(args) if arg == "-H"]
        self.assertIn("Content-Type: application/json", headers)
        data = args[args.index("-d") + 1]
        self.assertTrue(data.startswith("@"))
        path = Path(data[1:])
        self.assertTrue(path.is_absolute())
        return self.query(args), json.loads(path.read_text(encoding="utf-8"))

    def test_prediction_parameters_and_addresses(self):
        query, payload = self.request("predict_optimization_time", "POST", "predict-optimization-time.php")
        self.assertEqual(query, {"api_key": ["1" * 32]})
        self.assertEqual(set(payload), {"parameters", "addresses"})
        self.assertEqual(payload["parameters"]["algorithm_type"], 1)
        self.assertIsInstance(payload["parameters"]["route_date"], int)
        self.assertGreaterEqual(len(payload["addresses"]), 2)
        self.assertTrue(payload["addresses"][0]["is_depot"])
        for address in payload["addresses"]:
            self.assertTrue(-90 <= address["lat"] <= 90)
            self.assertTrue(-180 <= address["lng"] <= 180)
            self.assertTrue(address["address"])

    def test_destination_identifiers_are_query_parameters(self):
        query, payload = self.request("update_optimization_destination", "PUT", "optimization_problem.php")
        self.assertEqual(query, {
            "api_key": ["1" * 32], "optimization_problem_id": ["1" * 32],
            "route_destination_id": ["123456789"],
        })
        self.assertEqual(payload, {"first_name": "UpdatedFirstName", "last_name": "UpdatedLastName"})


if __name__ == "__main__":
    unittest.main()
