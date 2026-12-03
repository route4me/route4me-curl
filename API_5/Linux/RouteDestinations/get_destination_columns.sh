#!/bin/bash
set -euo pipefail

url=https://wh.route4me.com/modules/api/v5.0
apikey=11111111111111111111111111111111
columns_configurator_key="route_columns_config_key"

curl -o get_destination_columns_RESPONSE.json -g -X GET -H "Accept: application/json" --get --data-urlencode "columns_configurator_key=$columns_configurator_key" "$url/route-destinations/columns?api_key=$apikey"
