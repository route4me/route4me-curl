"""Check legacy MyQ request syntax without contacting the provider."""

import tempfile
import unittest
from pathlib import Path

import test_example_requests as examples


@unittest.skipUnless(examples.WINDOWS, "cmd.exe examples")
class MyQTokenParameter(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)

    def test_token_has_no_extra_equals_prefix(self):
        for folder in (
            "UseCase/AutonomousVehicleRouteOptimization/garage_door_opener",
            "Windows/Chamberlain Liftmaster MyQ API",
        ):
            with self.subTest(folder=folder):
                args, = self.capture(folder + "/get_device_attribute.bat")
                self.assertEqual(args[args.index("-X") + 1], "GET")
                query = self.query(args)
                self.assertEqual(set(query), {"appId", "securityToken", "devId", "name"})
                self.assertEqual(len(query["securityToken"]), 1)
                self.assertTrue(query["securityToken"][0])
                self.assertFalse(query["securityToken"][0].startswith("="))
                self.assertEqual(query["devId"], ["876543"])
                self.assertEqual(query["name"], ["doorstate"])


if __name__ == "__main__":
    unittest.main()
