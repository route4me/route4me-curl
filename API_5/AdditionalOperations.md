# Additional API examples

The scripts use the v5 base at https://wh.route4me.com/modules/api/v5.0.
Set ROUTE4ME_API_KEY in the shell. Use the Bash scripts under API_5/Linux
or the batch files under API_5/Windows. Pass a JSON request file as the first
argument. For add_driver_skills, set ROUTE4ME_TEAM_USER_ID as well.

| Folder | Example | Request | Main body fields |
| --- | --- | --- | --- |
| Orders | batch_create_orders | POST /orders-platform/batch-create | data (array of orders) |
| Orders | batch_delete_orders | POST /orders-platform/batch-delete | order_ids |
| Orders | batch_update_orders | POST /orders-platform/batch-update | order_ids and data |
| Orders | batch_update_orders_by_filter | PUT /orders-platform/batch-update/filter | data and a filter or search |
| Orders | create_order_custom_field | POST /orders-platform/order-custom-user-fields | order_custom_field_name, order_custom_field_label, order_custom_field_type |
| Orders | assign_optimization_profile | POST /orders/aggregation/assign-optimization-profile | group_id and optimization_profile_id |
| TeamManagement | add_driver_skills | PATCH /team/users/{id} | custom_data.driver_skills (comma-separated names) |
| Facilities | create_facility | POST /facilities | facility_alias, address, coordinates, facility_types, and status |
| LocationTypes | create_location_type | POST /address-book/locations/types | location type details |
| OptimizationProfiles | create_optimization_profile | POST /optimization-profiles | profile_name and applicable settings |

Use the IDs and fields from your account. For an order update by filter, use
a filter that selects the orders you intend to change. For driver skills,
the request sends a comma-separated value in custom_data.driver_skills.

Request definitions are in the published
[order model and manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/OrderManagerV5.cs),
[team manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/TeamManagementManagerV5.cs),
[facility manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/FacilityManagerV5.cs),
[location manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/LocationManagerV5.cs),
[optimization profile manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/OptimizationProfileManagerV5.cs)
and [orders group example](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/orders_group.py#L48).
