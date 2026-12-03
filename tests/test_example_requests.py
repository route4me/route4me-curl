"""Offline request-argument checks for the public shell examples.

Run with python tests/test_example_requests.py on Linux and Windows.
Windows uses the .NET Framework 4 C# compiler to build a temporary curl.exe
so cmd.exe expands arguments and returns from each call as it does with curl.
"""

import base64
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
WINDOWS = os.name == "nt"


def install_stubs(directory):
    if WINDOWS:
        source = directory / "Capture.cs"
        source.write_text("""
using System;
using System.IO;
using System.Text;

class Capture {
    static void Main(string[] args) {
        var name = Path.GetFileNameWithoutExtension(Environment.GetCommandLineArgs()[0]);
        if (!String.Equals(name, "curl", StringComparison.OrdinalIgnoreCase)) return;
        var encoded = Array.ConvertAll(args, arg => Convert.ToBase64String(Encoding.UTF8.GetBytes(arg)));
        File.AppendAllLines(Environment.GetEnvironmentVariable("CURL_ARGV_RECORD"),
                            new[] { String.Join("\\t", encoded) });
    }
}
""", encoding="utf-8")
        framework = Path(os.environ["SystemRoot"]) / "Microsoft.NET"
        compiler = next((p for arch in ("Framework64", "Framework")
                         if (p := framework / arch / "v4.0.30319/csc.exe").is_file()), None)
        if compiler is None:
            raise RuntimeError("Install the .NET Framework 4 C# compiler to run the Windows checks")
        binary = directory / "curl.exe"
        subprocess.run([str(compiler), "/nologo", "/target:exe", "/out:" + str(binary),
                        str(source)], check=True)
        shutil.copyfile(binary, directory / "timeout.exe")
    else:
        capture = directory / "capture.py"
        capture.write_text(
            "import json, os, sys\n"
            "with open(os.environ['CURL_ARGV_RECORD'], 'a', encoding='utf-8') as f:\n"
            "    print(json.dumps(sys.argv[1:]), file=f)\n", encoding="utf-8")
        curl = directory / "curl"
        curl.write_text("#!/bin/sh\nexec " + shlex.quote(sys.executable) + " -I " +
                        shlex.quote(str(capture)) + ' "$@"\n', encoding="utf-8")
        curl.chmod(0o755)
        sleep = directory / "sleep"
        sleep.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        sleep.chmod(0o755)


class ExampleRequests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        install_stubs(cls.stubs)

    def capture(self, name, *arguments, by_basename=False):
        script = ROOT / name
        with tempfile.TemporaryDirectory() as tmp:
            record = Path(tmp) / "arguments"
            env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(self.stubs)}
            workdir = script.parent if by_basename else tmp
            entry = script.name if by_basename else str(script)
            if WINDOWS:
                cmd = f'"{os.environ["COMSPEC"]}" /d /c call "{entry}"'
                if arguments:
                    cmd += " " + subprocess.list2cmdline(arguments)
            else:
                cmd = [shutil.which("bash"), "-eu", entry, *arguments]
            subprocess.run(cmd, cwd=workdir, env=env, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=15, check=True)
            lines = record.read_text(encoding="utf-8-sig").splitlines()
            if WINDOWS:
                return [[base64.b64decode(arg).decode("utf-8") for arg in line.split("\t")]
                        for line in lines]
            return [json.loads(line) for line in lines]

    def query(self, args):
        urls = [arg for arg in args if arg.startswith(("https://", "http://"))]
        self.assertEqual(len(urls), 1)
        return parse_qs(urlsplit(urls[0]).query, keep_blank_values=True)

    @unittest.skipIf(WINDOWS, "Bash examples")
    def test_linux_examples(self):
        args, = self.capture("Linux/Notes/add_notes_to_route.sh")
        self.assertIn("strNoteContents=Note example for Destination Audit Use Case", args)
        self.assertIn("strUpdateType=dropoff", args)
        args, = self.capture("Linux/Route4Me OA/Activity Feed/Feed_all_activity.sh")
        self.assertEqual(self.query(args)["trim_ts"], ["1533650129"])
        args, = self.capture("Linux/Addresses/mark_address_as_departed.sh")
        self.assertEqual(self.query(args)["is_departed"], ["1"])
        args, = self.capture("Linux/Addresses/mark_address_as_detected_as_visited.sh")
        self.assertFalse(self.query(args)["api_key"][0].endswith("%"))
        args, = self.capture("Linux/Route/get_route_path_points.sh")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        self.assertNotIn("-d", args)
        self.assertEqual(self.query(args)["route_path_output"], ["Points"])

    @unittest.skipUnless(WINDOWS, "cmd.exe examples")
    def test_windows_examples(self):
        args, = self.capture("Windows/Avoidance zones/create_rect_zone.bat")
        self.assertFalse(self.query(args)["api_key"][0].endswith("%"))
        args, = self.capture("Windows/Route/distance_between_addreses.bat")
        self.assertIn("--get", args)
        values = [args[i + 1] for i, flag in enumerate(args) if flag == "--data-urlencode"]
        self.assertEqual(values, ["start={lat:40.285026, lng:-74.333839}",
                                  "end={lat:40.385026, lng:-74.433839}"])
        for folder, count in [("Address_updating issue", 1), ("UpdateAddress API usecase", 2)]:
            with self.subTest(folder=folder):
                calls = self.capture(f"Customer_Related/{folder}/update_route_destination.bat")
                self.assertEqual(len(calls), count)
                for args in calls:
                    self.assertTrue(self.query(args)["route_destination_id"][0].isdigit())
        args, = self.capture("Windows/Blog API/get_limited_ebooks.bat")
        self.assertEqual(self.query(args)["context"], ["embed"])
        args, = self.capture("Windows/Orders/add_order_to_route.bat")
        self.assertRegex(self.query(args)["route_id"][0], r"^[0-9A-Fa-f]+$")
        args, = self.capture("Customer_Related/RouteCustomDataAudit/Addressbook_search_for_text.bat")
        self.assertEqual(self.query(args)["fields"], ["first_name,address_email"])
        self.assertEqual(self.query(args)["query"], ["zapier"])


if __name__ == "__main__":
    unittest.main()
