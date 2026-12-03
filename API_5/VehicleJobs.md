# Get vehicle job status and result

Set ROUTE4ME_API_KEY and ROUTE4ME_VEHICLE_JOB_ID to the job ID returned by a
vehicle bulk operation. Run get_vehicle_job_status to check the job and
get_vehicle_job_result to retrieve its result when the job completes. Use the
scripts in API_5/Linux/Vehicles with Bash or API_5/Windows/Vehicles with cmd.exe.

The two GET requests use the version 5 status and result URLs defined in the
[published vehicle manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/VehicleManagerV5.cs#L692)
and its
[endpoint constants](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
