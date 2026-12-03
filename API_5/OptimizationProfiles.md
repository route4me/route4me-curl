# Optimization-profile examples

Run the matching `.sh` script in `Linux/OptimizationProfiles` using Bash, or
`.bat` script in `Windows/OptimizationProfiles` using cmd.exe. Set `apikey` and
replace `profile_id` where present. Edit the adjacent JSON before writes,
including the entity IDs and parts for the selected profile. The sample GUID
labels `eaa` and `pav` follow the cited SDK example; use the entities appropriate
to your profile. Response files are written in the current directory, while
JSON inputs are resolved relative to each script.

| Operation | Script | Method and path |
| --- | --- | --- |
| List | `get_optimization_profiles` | `GET /optimization-profiles/data-list` |
| Get by ID | `get_optimization_profile` | `GET /optimization-profiles/{profile_id}` |
| Delete | `delete_optimization_profile` | `DELETE /optimization-profiles/{profile_id}` |
| Update | `update_optimization_profile` | `PUT /optimization-profiles/{profile_id}` |
| Save entities | `save_optimization_profile_entities` | `POST /optimization-profiles/save-entities` |
| Delete entities | `delete_optimization_profile_entities` | `POST /optimization-profiles/delete-entities` |

From the repository root, for example:

```sh
bash API_5/Linux/OptimizationProfiles/get_optimization_profiles.sh
```

```bat
API_5\Windows\OptimizationProfiles\get_optimization_profiles.bat
```

The paths follow the concrete methods in
[OptimizationProfileManagerV5](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/OptimizationProfileManagerV5.cs)
and endpoint definitions in
[Consts.cs](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
These correct the shortened path labels in issue #45: list uses `/data-list`,
entity operations use `/save-entities` and `/delete-entities`, and deletion
includes the profile ID. Entity payloads follow the public
[OptimizationProfileEntities example](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKTest/Examples/OptimizationProfiles/OptimizationProfileEntities.cs).

Hosted tests capture requests and read payload files without provider calls.
They do not validate live profile changes or service responses.
