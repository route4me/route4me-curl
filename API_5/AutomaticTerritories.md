# Automatic territories

Set ROUTE4ME_API_KEY in your shell. Run create_automatic_territories_job
with a JSON file as its first argument. Use the Bash example in
API_5/Linux/Territories or the batch example in API_5/Windows/Territories.

```json
{
  "addresses": [
    {"id": "1", "lat": 39.96, "lng": -83.01},
    {"id": "2", "lat": 39.97, "lng": -83.03}
  ],
  "mode": 0,
  "params": []
}
```

Replace the example addresses with the IDs and coordinates for your job.
Set ROUTE4ME_TERRITORY_JOB_ID to the returned job ID. Run
get_automatic_territories_job_status to check progress, then run
get_automatic_territories_job_result when the job completes.

The request shapes follow the
[published Node.js resource](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/automatic-territories.js).
