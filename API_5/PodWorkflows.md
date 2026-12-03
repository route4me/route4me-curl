# Proof-of-delivery workflows

The matching Bash and Windows examples in `Linux/PodWorkflows` and
`Windows/PodWorkflows` cover the workflow lifecycle at
`https://wh.route4me.com/modules/api/v5.0/workflows`.

| Operation | Script name | Method and suffix |
| --- | --- | --- |
| Create a workflow | `create_pod_workflow` | POST to the collection |
| List and search workflows | `list_pod_workflows` | GET to the collection |
| Retrieve a workflow | `get_pod_workflow` | GET `/{workflow_guid}` |
| Update a workflow | `update_pod_workflow` | PUT `/{workflow_guid}` |
| Delete a workflow | `delete_pod_workflow` | DELETE `/{workflow_guid}` |

Set the API key before use. Creation and update read their corresponding
`_data.json` files beside the script. The sample defines a disabled, non-default
workflow with a recipient-name action. Edit the title, workflow ID and actions as
needed. The `workflow_id` string in the payload is distinct from the
`workflow_guid` returned by the API. Use that returned GUID in the get, update
and delete scripts, replacing the all-zero placeholder.

Listing demonstrates pagination and text search with URL-encoded query values.
Each script writes `<script-name>_RESPONSE.json` to the current directory.
Scripts run separately; creating a workflow does not automatically update or
delete it.

The methods, fields and GUID paths follow the public
[Node.js workflow requests](https://github.com/route4me/route4me-nodejs-sdk/blob/c36b7e77a67168ad5d75a146567631833bcef875/src/resources/proof-of-delivery-workflow.js),
[PHP workflow implementation](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/PodWorkflows/PodWorkflows.php),
[PHP endpoint constant](https://github.com/route4me/route4me-php-sdk/blob/0c49a0a3d9e7a2e4dafb8b2607bfcc97fa61656c/src/Route4Me/V5/Enum/Endpoint.php)
and [.NET workflow manager](https://github.com/route4me/route4me-net-core/blob/8e08f8eb8253a8473cc7f340e1ea148041ed237a/route4me-csharp-sdk/Route4MeSDKLibrary/Managers/PodWorkflowManagerV5.cs).
Those implementations share the `/workflows` endpoint; the alternate
`/pod-workflows` spellings in older gap descriptions refer to the same five
operations.

The hosted offline test captures all five requests on Linux and Windows and
verifies the methods, paths, query fields, JSON actions and payload-file
resolution without contacting Route4Me or using live credentials.
