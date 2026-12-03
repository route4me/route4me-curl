# Facilities examples

The Linux and Windows Facilities folders contain one example per operation:

| Example | Request |
| --- | --- |
| get_facilities | GET /facilities with page and per_page |
| get_facility | GET /facilities/{facility_id} |
| delete_facility | DELETE /facilities/{facility_id} |
| update_facility | PUT /facilities/{facility_id} with JSON |
| get_facility_types | GET /facilities/types |
| get_facility_type | GET /facilities/types/{type_id} |

Set ROUTE4ME_API_KEY in your shell environment before running a script.
Set ROUTE4ME_FACILITY_ID for the get, update and delete examples, or
ROUTE4ME_FACILITY_TYPE_ID for the single-type example. IDs must belong to your account.
The scripts stop when required values are absent. Update and delete change the selected facility.

On Linux, invoke a script with bash; on Windows, invoke its .bat counterpart.
Edit update_facility_data.json to choose the new facility alias. Its path resolves
relative to the script, so the examples can be invoked from another directory.

These requests follow the published
[facility manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/FacilityManagerV5.cs)
and
[endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
All operations use https://wh.route4me.com/modules/api/v5.0 as their base URL.
The reference deletes by ID in the path; its update uses the same base as the other operations.

Hosted regression tests capture request arguments without calling Route4Me.
They do not verify account permissions or provider-side responses.

