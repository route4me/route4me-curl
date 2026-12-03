# Activity feed examples

Replace the demo API key and sample route IDs before using these examples.
The Windows counterparts are in [Windows/Activities](../../Windows/Activities).

| Operation | Example | Request |
| --- | --- | --- |
| Read the activity feed | `get_activity_feed.sh` / `.bat` | GET `/api.v4/activity_feed.php` with offset and limit |
| Read by activity type | `get_activity_feed_by_type.sh` / `.bat` | GET `/api.v4/activity_feed.php` with activity_type |
| Read by route and type | `get_activity_feed_by_route.sh` / `.bat` | GET `/api.v4/activity_feed.php` with route_id and activity_type |
| Log a specific or custom activity message | Existing `send_user_message.sh` / `.bat` and its JSON file | POST `/api.v4/activity_feed.php` |

The older `get_activities_*` examples use `/api/get_activities.php` and remain
available. The feed examples follow the [published Python request contract](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/activity_feed.py).

The existing message example already covers the custom activity operation:
the [published C# method](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs#L2147)
posts the same message fields to `ActivityFeedHost`, which is
[`/api.v4/activity_feed.php`](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
It does not document a separate POST to `/api/get_activities.php`.

Hosted Linux and Windows checks capture the example arguments and inspect the
message JSON without sending provider requests. They validate example request
construction, not credentials or live API responses.
