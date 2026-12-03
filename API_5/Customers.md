# Customer examples

The Linux and Windows customer folders contain one example for each operation:

| Operation | Script | Method and path |
| --- | --- | --- |
| Create | `create_customer` | `POST /customers` |
| Get by ID | `get_customer` | `GET /customers/{customer_id}` |
| Update | `update_customer` | `PUT /customers/{customer_id}` |
| Delete | `delete_customer` | `DELETE /customers/{customer_id}` |

Use the `.sh` files in `Linux/Customers` with Bash or the `.bat` files in
`Windows/Customers` with cmd.exe. Set `apikey` in the selected script and replace
`customer_id` with your customer ID for get, update and delete. Edit the adjacent
JSON file for create or update. The scripts find payloads relative to their own
location and write the response in the current directory.

For example, from the repository root:

```sh
bash API_5/Linux/Customers/get_customer.sh
```

```bat
API_5\Windows\Customers\get_customer.bat
```

The create payload uses `name`, `external_id` and `status`, matching the public
[customer example](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKTest/Examples/API5/Customers/CreateCustomerV5.cs).
The HTTP methods and ID paths follow the public
[CustomerManagerV5](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/CustomerManagerV5.cs),
using the API base URL in
[Consts.cs](https://github.com/route4me/route4me-net-core/blob/084c583ffa66cc7d9266db81384e578a73caaf8a/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).

Hosted tests capture request arguments and read the JSON payloads without
contacting Route4Me. They do not validate live service responses.
