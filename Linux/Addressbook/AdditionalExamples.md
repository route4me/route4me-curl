# Additional address-book examples

These examples have matching Windows batch files in `Windows/Addressbook`.
Set the API key and edit the sample IDs, filters and JSON payloads before use.

`Addressbook_get_contacts_with_filters.sh` sends all filter fields supported by
the legacy v4 contact request: address IDs, query, fields, offset, limit, start,
end and display. The sample timestamps select 2021; change them to your desired
Unix timestamp range. cURL encodes every query value. The fields follow the public
[Java ContactsRequest](https://github.com/route4me/route4me-java-sdk/blob/d6f1f41615321e592ec421671b29ddf943330351/src/main/java/com/route4me/sdk/services/addressbook/ContactsRequest.java).

`save_geocoded_addresses.sh` saves addresses from an existing temporary geocoding
optimization to the database. Replace the all-zero `optimization_problem_id` in
`save_geocoded_addresses_data.json` with the temporary optimization ID returned by
your upload/geocoding operation. It sends JSON to `/api/address_book/save_geocoded.php`,
following [SaveGeocodedAddressesToDatabase](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs)
and the [string-valued optimization ID response](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/DataTypes/UploadAddressesToTemporaryStorageResponse.cs).

For customer listing, use `API_5/Linux/Customers/list_customers.sh` or its Windows
counterpart. Its JSON body selects page 1 with 10 records per page, following the
official [customer-list contract](https://integrate.route4me.com/reference/list-customers).

Payload paths resolve beside each script, and response files are written to the
current directory. Hosted tests capture the requests offline without contacting
Route4Me, saving addresses or using live credentials.
