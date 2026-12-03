# Address-book v5 updates and exports

The paired examples in `Linux/AddressBook` and `Windows/AddressBook` send JSON to
`https://wh.route4me.com/modules/api/v5.0/address-book/addresses`.
Set the API key and edit the corresponding `_data.json` file for your addresses,
IDs, areas and export filename before running an example. The update and delete
examples change the contacts selected by their IDs or area filters.

Run Linux scripts with Bash and Windows scripts with Command Prompt. Each script
finds its JSON beside the script and writes its response to the current directory.

| Operation | Script name | Method and suffix |
| --- | --- | --- |
| Create contacts in a batch | `create_addresses` | POST `batch-create` |
| Update a contact by ID | `update_address` | PUT `{address_id}` |
| Update contacts by IDs | `update_addresses` | PUT `batch-update` |
| Update contacts in an area | `update_addresses_by_areas` | PUT `update-by-areas` |
| Delete contacts by IDs | `delete_addresses` | DELETE `delete` |
| Delete contacts in an area | `delete_addresses_by_areas` | DELETE `delete-by-areas` |
| Export selected contact IDs | `export_addresses_by_ids` | POST `export` |
| Export contacts in an area | `export_addresses_by_areas` | POST `export-by-areas` |
| Export contacts by territory IDs | `export_addresses_by_area_ids` | POST `export-by-area-ids` |

Export examples request an export and save the API response; they do not download
the resulting export file. For asynchronous operations, use the job ID or
location returned by the API to check the operation's status.

Contracts follow the official [batch-create](https://integrate.route4me.com/reference/create-addresses),
[batch-update](https://integrate.route4me.com/reference/update-addresses),
[area-update](https://integrate.route4me.com/reference/update-addresses-selected-areas)
and [area-deletion](https://integrate.route4me.com/reference/delete-addresses-selected-areas)
documentation and the public [Node.js address-book request definitions](https://github.com/route4me/route4me-nodejs-sdk/blob/c36b7e77a67168ad5d75a146567631833bcef875/src/resources/address-book-v5.js).

Hosted Linux and Windows tests capture all nine example requests with a temporary
cURL substitute. They verify methods, endpoint paths, JSON structures, selection
IDs, area filters, export names and payload-file resolution without API calls.
