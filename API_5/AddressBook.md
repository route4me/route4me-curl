# Address-book v5 read examples

The matching scripts in `Linux/AddressBook` and `Windows/AddressBook` use
`https://wh.route4me.com/modules/api/v5.0/address-book/addresses`.
Set the API key and example address or job IDs before making a request. Run a
Linux example with Bash or a Windows example with Command Prompt. JSON payload
files are resolved relative to the script; responses are written to the current
directory as `<script-name>_RESPONSE.json`.

| Operation | Script name | Method and suffix |
| --- | --- | --- |
| List with offset/limit | `list_addresses` | GET `index/all` |
| List with page/per-page | `list_addresses_paginated` | GET `index/pagination` |
| Search using a JSON filter | `search_addresses` | POST `index/all` |
| Search a page using a JSON filter | `search_addresses_paginated` | POST `index/pagination` |
| Get clusters with query filters | `get_address_clusters` | GET `index/clustering` |
| Get clusters with a JSON filter | `search_address_clusters` | POST `index/clustering` |
| Find one address | `find_address` | GET `show` |
| Find multiple addresses | `find_addresses` | POST `show` |
| Read custom-field definitions | `get_address_custom_fields` | GET `custom-fields` |
| Read depots | `get_depot_addresses` | GET `depots` |
| Read an existing job's status | `get_address_job_status` | GET `job-tracker/status/{job_id}` |
| Read an existing job's result | `get_address_job_result` | GET `job-tracker/result/{job_id}` |

The job examples require an ID returned by an earlier asynchronous operation;
the all-zero ID is a placeholder. These scripts do not start jobs or poll in a loop.

Request contracts follow the official [listing documentation](https://integrate.route4me.com/reference/list-addresses),
[multiple-address lookup](https://integrate.route4me.com/reference/get-addresses),
[custom fields](https://integrate.route4me.com/reference/get-address-custom-fields)
and [depot lookup](https://integrate.route4me.com/reference/get-depots-addresses),
with the corresponding [Node.js request definitions](https://github.com/route4me/route4me-nodejs-sdk/blob/c36b7e77a67168ad5d75a146567631833bcef875/src/resources/address-book-v5.js)
and [PHP endpoint definitions](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/Enum/Endpoint.php).

The hosted Linux and Windows regression workflow captures all requests with a
temporary cURL substitute. It checks request arguments and JSON file resolution
without contacting the API or using live credentials.
