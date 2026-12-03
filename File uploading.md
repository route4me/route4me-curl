# File upload and geocoding examples

The [Linux](Linux/File%20uploading) and [Windows](Windows/File%20uploading) folders contain equivalent examples. Run .sh files with Bash and .bat files with cmd.exe.

| Operation | Example | Request |
| --- | --- | --- |
| Preview an uploaded file | preview_file | GET /actions/upload/csv-xls-preview.php |
| Upload a CSV or spreadsheet | upload_file, upload_file_xlsx | POST /actions/upload/upload.php |
| Geocode an uploaded file | upload_file_geocoding | POST /actions/upload/csv-xls-geocode.php by upload ID |
| Send a file with the geocoding request | upload_file_for_geocoding | POST /actions/upload/csv-xls-geocode.php with strUploadID and multipart strFilename |
| Upload address rows for bulk geocoding | upload_geocoding_addresses | POST /actions/upload/json-geocode.php with JSON rows |

Set ROUTE4ME_API_KEY in the shell environment for the two new scripts. For
upload_file_for_geocoding, also set ROUTE4ME_UPLOAD_ID to your upload's ID and
ROUTE4ME_UPLOAD_FILE to the path of the CSV or spreadsheet. For
upload_geocoding_addresses, pass a JSON file as the first argument or use the
included example. The JSON body contains a rows array and is sent unchanged.

The [public Python file upload example](https://github.com/route4me/route4me-python-sdk/blob/ba72e2f1bc3a0e63f921b3ab6212cccac027b6fc/examples/file_uploading/upload_file_geocode.py)
shows the multipart field and upload ID. The
[public C++ preview implementation](https://github.com/route4me/route4me-cpp-sdk/blob/42c64e70860e7f5795752f9b84015372e6a0f219/src/route4me.cpp)
uses GET for preview. The
[C# bulk geocoder](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/FastProcessing/FastBulkGeocoding.cs)
uses the FastGeocoder endpoint from the
[published constants](https://github.com/route4me/route4me-csharp-sdk/blob/8fa64f432f07460c29192592ade4db827cd558f2/route4me-csharp-sdk/Route4MeSDKLibrary/Consts.cs).
The examples follow these implementations.
