# Update the display order of route destination columns

Set ROUTE4ME_API_KEY and run edit_destination_columns in
API_5/Linux/RouteDestinations with Bash or
API_5/Windows/RouteDestinations with cmd.exe. Pass a JSON file such as:

```json
{
  "columns_configurator_key": "your-column-set",
  "order": ["destination_alias", "route_destination_id"]
}
```

Use the configuration key and column IDs from your account. The array lists
the columns in their desired order. The request follows the published
[destination manager](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/RouteDestinationsManagerV5.cs#L126).
