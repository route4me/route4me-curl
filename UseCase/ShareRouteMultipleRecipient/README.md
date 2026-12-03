# Share a route with multiple recipients

Set `apikey`, `routeid`, and the space-separated `recipients` list in
`share_route_with_multiple_recipients.bat`, then run it from Windows Command Prompt.
The sample recipient addresses use `example.com` and must be replaced for actual use.

The script shares an existing route by sending a separate POST request for each
recipient to `/actions/route/share_route.php`. Each request contains the route ID
in its query string and a `recipient_email` form field, following the repository's
single-recipient sharing example. cURL supplies the multipart boundary.

Each response is saved in the current directory as
`share_route_<recipient>_RESPONSE.json`. The script requires no optimization or JSON
payload file. The existing optimization data and response files in this directory
are retained as historical examples and are not inputs to this sharing script.
