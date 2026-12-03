"""Run Windows examples with offline request and JSON-parser substitutes."""

import base64
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from urllib.parse import urlsplit

import test_example_requests as examples


@unittest.skipUnless(examples.WINDOWS, "cmd.exe examples")
class QuotedRequestURLs(unittest.TestCase):
    capture = examples.ExampleRequests.capture
    query = examples.ExampleRequests.query

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        examples.install_stubs(cls.stubs)
        source = cls.stubs / "JsonFixture.cs"
        source.write_text('''
using System;
class JsonFixture {
    static void Main(string[] args) {
        Console.WriteLine(args[0].Contains("=") ? "{}" : "HYBRID_TEST_ID");
    }
}
''', encoding="utf-8")
        framework = Path(os.environ["SystemRoot"]) / "Microsoft.NET"
        compiler = next(p for arch in ("Framework64", "Framework")
                        if (p := framework / arch / "v4.0.30319/csc.exe").is_file())
        subprocess.run([str(compiler), "/nologo", "/target:exe",
                        "/out:" + str(cls.stubs / "jq-win64.exe"), str(source)], check=True)

    def test_driver_review_settings(self):
        args, = self.capture(
            "API_5/Windows/DriverRating/DriverReviewSettings/upload_driver_review_settings.bat")
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(self.query(args), {"api_key": ["1" * 32]})
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).path,
                         "/modules/api/v5.0/driver-reviews/settings/upload")
        self.assertNotIn('"', urls[0])

    def test_hybrid_depot_request_preserves_both_parameters(self):
        script = examples.ROOT / "Windows/Optimizations/HybridDataOptimization/hybrid_data_optimization.bat"
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "input").mkdir()
            (directory / "output").mkdir()
            (directory / "input/depots.json").write_text("{}", encoding="utf-8")
            (directory / "output/get_hybrid_route_20_12_18_RESPONSE.json").write_text(
                '{"optimization_problem_id":"HYBRID_TEST_ID"}', encoding="utf-8")
            record = directory / "arguments"
            env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(self.stubs)}
            cmd = f'"{os.environ["COMSPEC"]}" /d /c call "{script}"'
            subprocess.run(cmd, cwd=tmp, env=env, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30, check=True)
            calls = [[base64.b64decode(arg).decode("utf-8") for arg in line.split("\t")]
                     for line in record.read_text(encoding="utf-8-sig").splitlines()]
        self.assertEqual(len(calls), 12)
        args, = [args for args in calls if "output/depots_RESPONSE.json" in args]
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(args[args.index("-d") + 1], "@input\\depots2.json")
        self.assertEqual(self.query(args), {
            "api_key": ["1" * 32], "optimization_problem_id": ["HYBRID_TEST_ID"],
        })
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        self.assertEqual(urlsplit(urls[0]).path, "/api/change_hybrid_optimization_depot.php")
        self.assertNotIn('"', urls[0])


if __name__ == "__main__":
    unittest.main()
