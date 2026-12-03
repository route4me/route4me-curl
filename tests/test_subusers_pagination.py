"""Capture the Windows fleet example's request without making an API call."""

import base64
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(os.name == "nt", "Requires native cmd.exe")
class SubusersPagination(unittest.TestCase):
    def test_first_page_request(self):
        with tempfile.TemporaryDirectory(prefix="fleet pagination ") as tmp:
            directory = Path(tmp)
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
            self.assertIsNotNone(compiler, "Requires the .NET Framework 4 C# compiler")
            binary = directory / "curl.exe"
            subprocess.run([str(compiler), "/nologo", "/target:exe", "/out:" + str(binary),
                            str(source)], check=True, timeout=30)
            shutil.copyfile(binary, directory / "timeout.exe")
            record = directory / "arguments"
            # An empty working directory and restricted PATH make the capture executable
            # the only curl available to the example; timeout is also a harmless stub.
            working = directory / "work"
            working.mkdir()
            env = {**os.environ, "CURL_ARGV_RECORD": str(record), "PATH": str(directory)}
            script = ROOT / "UseCase/CreateDriversFleet/member_get_subusers.bat"
            command = f'"{os.environ["COMSPEC"]}" /d /c call "{script}"'
            subprocess.run(command, cwd=working, env=env, check=True, timeout=15,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            calls = record.read_text(encoding="utf-8-sig").splitlines()
            self.assertEqual(len(calls), 1)
            args = [base64.b64decode(arg).decode("utf-8") for arg in calls[0].split("\t")]
            self.assertEqual(args[args.index("-X") + 1], "GET")
            self.assertEqual(args[args.index("-o") + 1], "member_get_subusers_RESPONSE.json")
            urls = [arg for arg in args if arg.startswith("https://")]
            self.assertEqual(len(urls), 1)
            url = urlsplit(urls[0])
            self.assertEqual(url.netloc, "api.route4me.com")
            self.assertEqual(url.path, "/api.v4/user.php")
            query = parse_qs(url.query, keep_blank_values=True)
            self.assertEqual(query["offset"], ["0"])
            self.assertEqual(query["limit"], ["10"])
            self.assertNotIn("ofset", query)
            self.assertEqual(query["api_key"], ["11111111111111111111111111111111"])


if __name__ == "__main__":
    unittest.main()
