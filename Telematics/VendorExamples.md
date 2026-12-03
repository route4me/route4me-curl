# Telematics vendor examples

The Linux and Windows Telematics folders have search_vendors examples that
show both the s (keyword) and size filters. Their get_vendor_connections
examples show the token-based vendor request.

Set ROUTE4ME_TELEMATICS_TOKEN in your shell and invoke get_vendor_connections
with Bash on Linux or cmd.exe on Windows. The request uses the vendor URL and
the api_token query parameter from the
[published .NET method](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Route4MeManager.cs#L4159)
and its [parameter type](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/QueryTypes/TelematicsVendorParameters.cs).
