# Team and account examples

Set ROUTE4ME_API_KEY in your shell. Use the Bash examples in
API_5/Linux/TeamManagement or the batch examples in API_5/Windows/TeamManagement.

| Example | Request |
| --- | --- |
| list_team_users | GET /team/users |
| get_team_user | GET /team/users/{id} |
| create_team_user | POST /team/users |
| update_team_user | PATCH /team/users/{id} |
| delete_team_user | DELETE /team/users/{id} |
| bulk_create_team_users | POST /team/users/bulk-insert |
| get_account_profile | GET /profile-api |

For get, update and delete, set ROUTE4ME_TEAM_USER_ID. For create, update and
bulk create, pass a JSON file as the first argument. For example, an update
can set {"preferred_units":"km"}. Use the request fields in the official
[Create User](https://integrate.route4me.com/reference/create-user),
[Update User](https://integrate.route4me.com/reference/update-user), and
[Create Users](https://integrate.route4me.com/reference/create-users) references
when preparing the files. Existing Windows examples remain available at their
original paths.

To read the account owner's preferred units, get the account profile, then use
its root_member_id as the member_id in the existing v4 member_get_single_subuser
example and read preferred_units. The
[published .NET method](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/AccountProfileManagerV5.cs#L53)
uses those two requests.

The Linux/Members and Windows/Members directories also provide
list_member_users for the legacy view_users.php endpoint and
validate_member_session for the datafeed session validation endpoint.
To validate a session, set ROUTE4ME_SESSION_GUID and ROUTE4ME_MEMBER_ID.
Both the [C implementation](https://github.com/route4me/route4me-c-sdk/blob/21e3ba0d7b98a5d7c65fe40cc8313fc1b5607222/src/route4me.c)
and .NET use the datafeed path with session_guid, member_id and format.
Legacy member authentication, registration, v4 member listing and update,
and license purchase examples already exist in the Members directories.

The C++ compatibility examples edit_legacy_member and delete_legacy_member
use PUT and DELETE with a JSON body at the legacy www.route4me.com member
endpoint. To edit, pass a file with member_id and the fields to update, such
as member_phone. To delete, pass a file with the member_id. Both actions
change members in your account. See the pinned [edit](https://github.com/route4me/route4me-cpp-sdk/blob/42c64e70860e7f5795752f9b84015372e6a0f219/test/EditMember.cpp)
and [delete](https://github.com/route4me/route4me-cpp-sdk/blob/42c64e70860e7f5795752f9b84015372e6a0f219/test/DeleteMember.cpp) examples.
