"""Native Windows request-argument coverage for quoted example parameters."""

from pathlib import Path
import tempfile
import unittest

import test_example_requests as request_examples


@unittest.skipUnless(request_examples.WINDOWS, "cmd.exe examples")
class QuotedParameterRequests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.stubs = Path(cls.tmp.name)
        request_examples.install_stubs(cls.stubs)

    capture = request_examples.ExampleRequests.capture
    query = request_examples.ExampleRequests.query

    def test_query_parameters_reach_curl_without_literal_quotes(self):
        cases = [
            ("UseCase/NotifyTrackingInfo/set_gps_position.bat",
             {"device_guid": "HK5454H0K454564WWER445",
              "vehicle_id": "FFFF72BF6E06DC3C746673279BDAAE05"}),
            ("Customer_Related/RouteCustomDataAudit/Addressbook_search_for_text.bat",
             {"query": "zapier", "fields": "first_name,address_email"}),
            ("Customer_Related/Routed Addressbook Locations/Addressbook_display_routed.bat",
             {"display": "routed"}),
            ("Customer_Related/UpdateAddress API usecase/get_optimization_single.bat",
             {"optimization_problem_id": "A9F3DE21C1A5E940E6181C6CA8F1AB8C"}),
            ("UseCase/AssociateGpsToRoute/asset_tracking.bat",
             {"tracking": "Q7G9P1L9"}),
            ("UseCase/CustomDataForTriggeringWorkflow/set_gps_position.bat",
             {"device_guid": "HK5454H0K454564WWER445"}),
            ("UseCase/DynamicArrivalAndDepartureTimes/set_gps_position.bat",
             {"device_guid": "HK5454H0K454564WWER445",
              "vehicle_id": "FFFF72BF6E06DC3C746673279BDAAE05"}),
            ("Windows/Orders/get_orders_by_query.bat",
             {"query": "Olman", "offset": "0", "limit": "20"}),
        ]
        for source, expected in cases:
            with self.subTest(source=source):
                args, = self.capture(source)
                query = self.query(args)
                self.assertEqual(query["api_key"], ["1" * 32])
                for parameter, value in expected.items():
                    self.assertEqual(query[parameter], [value])


if __name__ == "__main__":
    unittest.main()
