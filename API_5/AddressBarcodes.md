# Address barcode examples

The [Linux examples](Linux/AddressBarcodes) and [Windows examples](Windows/AddressBarcodes)
provide GET and POST requests to `/api/v5.0/address-barcodes` using the v5 base
`https://wh.route4me.com/modules`.

- `get_address_barcodes.sh` / `.bat` requests the first page for a route and
  destination, with a limit of 10. To fetch another page, add
  `--data-urlencode "cursor=RETURNED_CURSOR"` to the command, replacing
  `RETURNED_CURSOR` with the response cursor.
- `save_address_barcodes.sh` / `.bat` sends the accompanying JSON file as JSON.
  The payload path is relative to the script, so the command works from another
  working directory too.

Replace the demo API key, all-zero sample route ID, destination ID and barcode
data before using the examples. Timestamps and scan coordinates are sample data.

The methods, query fields, and payload shape follow the
[published address-barcode contract](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/resources/address-barcodes.js)
and its [v5 base URL](https://github.com/route4me/route4me-nodejs-sdk/blob/16eea06670dda25fd48e630a18daf045b59c3d93/src/route4me.js).
Both operations use `/api/v5.0/address-barcodes`; the POST path is not `/api.v5/address-barcodes`.

Hosted Linux and Windows checks capture request arguments and inspect the JSON
payload without provider requests or live credentials. They do not validate
live authentication, server responses or pagination results.
