# Optimization example coverage

Examples are available under `Linux/Optimizations` (`.sh`, run with Bash) and
`Windows/Optimizations` (`.bat`, run with cmd.exe).

## Prediction and destination updates

`predict_optimization_time` sends `POST /api.v4/predict-optimization-time.php`.
Set `apikey`, edit its adjacent JSON with the addresses and optimization
parameters to predict, and set `route_date` to the intended date in Unix seconds.
This endpoint predicts processing time; it does not create a route.

`update_optimization_destination` sends `PUT /api.v4/optimization_problem.php`.
Set `apikey`, `optimization_id` and `destination_id` for your existing destination.
Edit the adjacent JSON with the destination fields to update. The sample changes
the first and last names. The IDs are query parameters, and the body is the
destination object, not an `addresses` array.

Both scripts locate JSON relative to their own directory and save responses in
the current directory. From the repository root, for example:

```sh
bash Linux/Optimizations/predict_optimization_time.sh
```

```bat
Windows\Optimizations\predict_optimization_time.bat
```

Prediction follows the public
[GetOptimizationPrediction method](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs#L230)
and its `TimePrediction` endpoint in
[Consts.cs](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs),
which matches the public
[Java prediction endpoint](https://github.com/route4me/route4me-java-sdk/blob/40e714958b7eddff351ec92de58939f24fb47974/src/main/java/com/route4me/sdk/services/routing/predict/optimization/time/PredictOptimizationTimeManager.java).
Thus the two prediction entries in issue #46 describe one operation; the
`/optimization_prediction` label is not the path used by the cited methods.
Destination updates follow
[UpdateOptimizationDestination and its request type](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs#L1244).

## Existing examples

The remaining issue #46 operations were already available on both platforms:

| Operation | Existing script relative to `Linux` or `Windows` |
| --- | --- |
| Update/reoptimize (both issue entries) | `Optimizations/reoptimization` |
| Get optimization / get its generated route IDs | `Optimizations/get_optimization_single` |
| List optimizations | `Optimizations/get_optimizations` |
| Add optimization destinations | `Addresses/add_address_to_optimization` |
| Remove/delete optimization (both issue entries) | `Optimizations/delete_optimization` |

The get response contains the optimization and its generated routes; retrieving
a route ID does not require a separate endpoint. Existing example filenames use
`.sh` or `.bat` on the respective platform.

Hosted tests capture the new request arguments and read their JSON payloads
without provider calls. They do not validate live predictions or updates.
