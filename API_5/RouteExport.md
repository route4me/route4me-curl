# Export a route as CSV

Set ROUTE4ME_API_KEY and ROUTE4ME_ROUTE_ID in the shell for a route you can access.
Run API_5/Linux/Routes/export_route.sh with Bash or
API_5/Windows/Routes/export_route.bat with cmd.exe. The response is written to
exported_route.csv in the current directory, replacing an existing file of that name.

The form requests CSV and includes custom fields using the defaults in the
[published Python request](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/route4me/route.py#L414).
To send a specific export column, set ROUTE4ME_EXPORT_COLUMN to a column your
export supports. Leave it unset to use the endpoint defaults.
