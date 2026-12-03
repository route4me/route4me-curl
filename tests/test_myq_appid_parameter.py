"""Check legacy MyQ authentication argument names without provider calls."""

import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import test_example_requests as examples


@unittest.skipUnless(examples.WINDOWS, "cmd.exe examples")
class MyQAppIdParameter(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_authentication_uses_appid_key_once(self):
        for folder in (
            "UseCase/AutonomousVehicleRouteOptimization/garage_door_opener",
            "Windows/Chamberlain Liftmaster MyQ API",
        ):
            with self.subTest(folder=folder):
                args, = self.capture(folder + "/myq_authentication.bat")
                self.assertEqual(args[args.index("-X") + 1], "GET")
                query = self.query(args)
                self.assertEqual(set(query), {
                    "appId", "username", "password", "securityToken", "culture",
                })
                self.assertEqual(len(query["appId"]), 1)
                self.assertTrue(query["appId"][0])
                self.assertEqual(query["culture"], ["en"])
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                self.assertEqual(urlsplit(urls[0]).path, "/Membership/ValidateUserWithCulture")


if __name__ == "__main__":
    unittest.main()
