"""Offline regression checks for initialized request variables."""

import unittest
from urllib.parse import urlsplit

from test_example_requests import ExampleRequests, WINDOWS


class ExampleVariables(ExampleRequests):
    @unittest.skipIf(WINDOWS, "Bash examples")
    def test_linux_variables(self):
        args, = self.capture("Linux/Addresses/remove_destination_from_route.sh")
        self.assertEqual(args[args.index("-X") + 1], "DELETE")
        query = self.query(args)
        self.assertEqual(query["route_id"], ["5C15E83A4BE005BCD1537955D28D51D7"])
        self.assertEqual(query["route_destination_id"], ["160955262"])

        args, = self.capture("Linux/Optimizations/get_optimizations_from_date_range.sh")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        query = self.query(args)
        self.assertEqual(query["start_date"], ["2019-10-15"])
        self.assertEqual(query["end_date"], ["2019-10-20"])
        self.assertNotIn("state", query)

        args, = self.capture("Linux/Vehicles/create_new_vehicle.sh")
        self.assertEqual(args[args.index("-X") + 1], "POST")
        self.assertEqual(args[args.index("-d") + 1], "@create_new_vehicle_data.json")
        urls = [arg for arg in args if arg.startswith("https://")]
        self.assertEqual(len(urls), 1)
        url = urlsplit(urls[0])
        self.assertEqual(url.netloc, "wh.route4me.com")
        self.assertEqual(url.path, "/modules/api/vehicles")

    @unittest.skipUnless(WINDOWS, "cmd.exe examples")
    def test_windows_variables(self):
        args, = self.capture("Customer_Related/AddressValidation/address_validation.bat")
        self.assertEqual(args[args.index("-X") + 1], "GET")
        query = self.query(args)
        self.assertEqual(query["detailed"], ["true"])
        self.assertEqual(query["format"], ["xml"])
        self.assertEqual(query["address"], ["448 MAIN ST LYNFIELD MA 01940"])
        self.assertEqual(query["quality"], ["2"])

        args, = self.capture("UseCase/AuditDataLinkedToRouteDestination/add_notes_to_route.bat")
        self.assertEqual(args[args.index("-X") + 1], "POST")
        forms = [args[i + 1] for i, flag in enumerate(args) if flag == "-F"]
        self.assertEqual(forms, ["strNoteContents=Note example for Destination Audit Use Case",
                                 "strUpdateType=dropoff"])
        self.assertEqual(self.query(args)["route_id"], ["DD376C7148E7FEE36CFABE2BD9978BDD"])

        args, = self.capture("UseCase/RouteCustomIdRemoveDestination/remove_destination_from_route.bat")
        self.assertEqual(args[args.index("-X") + 1], "DELETE")
        query = self.query(args)
        self.assertEqual(query["route_id"], ["9F019B4481C6566F7E338136DAC0B89E"])
        self.assertEqual(query["route_destination_id"], ["184536231"])


if __name__ == "__main__":
    unittest.main(defaultTest=["ExampleVariables.test_linux_variables",
                              "ExampleVariables.test_windows_variables"])
