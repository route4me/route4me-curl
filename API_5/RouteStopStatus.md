# Update stop status

Set ROUTE4ME_API_KEY in the shell and create a JSON file containing the
destination IDs you want to update:

```json
{
  "destination_ids": [12345],
  "status": "Completed"
}
```

Replace 12345 with a destination ID from your account. The supported status
values in the published SDK are Skipped, Completed, Failed and Empty.
Run the Linux script with Bash or the Windows script with cmd.exe and pass the
path to your JSON file as the first argument. The request changes the listed
stops. See the [published Node.js request](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/routes.js#L758).
