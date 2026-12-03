"""Capture POD workflow lifecycle requests without changing account workflows."""

import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, ROOT, WINDOWS


class PodWorkflows(ExampleRequests):
    def test_lifecycle_requests(self):
        guid = "00000000-0000-0000-0000-000000000000"
        cases = {
            "create_pod_workflow": ("POST", ""),
            "list_pod_workflows": ("GET", ""),
            "get_pod_workflow": ("GET", "/" + guid),
            "update_pod_workflow": ("PUT", "/" + guid),
            "delete_pod_workflow": ("DELETE", "/" + guid),
        }
        for name, (method, suffix) in cases.items():
            with self.subTest(name=name):
                script = "API_5/" + ("Windows" if WINDOWS else "Linux") + "/PodWorkflows/" + name + (
                    ".bat" if WINDOWS else ".sh")
                args, = self.capture(script)
                self.assertEqual(args[args.index("-X") + 1], method)
                self.assertIn("Accept: application/json", args)
                self.assertNotIn("-k", args)
                urls = [arg for arg in args if arg.startswith("https://")]
                self.assertEqual(len(urls), 1)
                self.assertEqual(urlsplit(urls[0]).netloc, "wh.route4me.com")
                self.assertEqual(urlsplit(urls[0]).path, "/modules/api/v5.0/workflows" + suffix)
                self.assertEqual(args[args.index("-o") + 1], name + "_RESPONSE.json")
                if name == "list_pod_workflows":
                    self.assertIn("--get", args)
                    values = [args[i + 1] for i, flag in enumerate(args) if flag == "--data-urlencode"]
                    self.assertEqual(values, ["api_key=11111111111111111111111111111111",
                                              "per_page=10", "search_query=Example delivery"])
                else:
                    self.assertEqual(self.query(args), {"api_key": ["11111111111111111111111111111111"]})
                if method in ("POST", "PUT"):
                    self.assertIn("Content-Type: application/json", args)
                    body = args[args.index("--data-binary") + 1]
                    self.assertTrue(body.startswith("@"))
                    payload_path = Path(body[1:])
                    self.assertEqual(payload_path.resolve(),
                                     ((ROOT / script).parent / (name + "_data.json")).resolve())
                    payload = json.loads(payload_path.read_text(encoding="utf-8"))
                    self.assertEqual(payload["workflow_id"], "example_delivery_workflow")
                    self.assertIs(payload["is_enabled"], False)
                    self.assertIs(payload["is_default"], False)
                    title = "Example delivery workflow" if method == "POST" else "Updated example delivery workflow"
                    self.assertEqual(payload["title"], title)
                    self.assertEqual(payload["done_actions"], [
                        {"title": "Recipient name", "type": "signeeName", "required": True}])
                    self.assertEqual(payload["failed_actions"], [
                        {"title": "Delivery recipient", "type": "signeeName", "required": False}])
                else:
                    self.assertNotIn("--data-binary", args)
                    self.assertNotIn("-d", args)


if __name__ == "__main__":
    unittest.main(defaultTest="PodWorkflows.test_lifecycle_requests")
