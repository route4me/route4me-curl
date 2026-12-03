"""Check the optimization example's demo request without contacting the API."""

from pathlib import Path
import tempfile
import unittest

import test_example_requests as requests


@unittest.skipUnless(requests.WINDOWS, "cmd.exe example")
class AlgorithmExample(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        requests.install_stubs(cls.stubs)

    capture = requests.ExampleRequests.capture
    query = requests.ExampleRequests.query

    def test_demo_key_and_optimization_request(self):
        args, = self.capture("Customer_Related/AlgorithmTypeExamples/generate_optimization.bat")
        self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
        self.assertIn("https://api.route4me.com/api.v4/optimization_problem.php?api_key=" +
                      "1" * 32, args)
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(args[args.index("-d") + 1], "@input_data.json")


if __name__ == "__main__":
    unittest.main()
