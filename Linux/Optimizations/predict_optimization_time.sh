#!/bin/bash
set -euo pipefail

url=https://api.route4me.com/api.v4/predict-optimization-time.php
apikey=11111111111111111111111111111111
script_path=${BASH_SOURCE[0]}
[[ $script_path == /* ]] || script_path=./$script_path
script_dir=$(cd -- "${script_path%/*}/" && pwd)

curl -o predict_optimization_time_RESPONSE.json -g -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "@$script_dir/predict_optimization_time_data.json" "$url?api_key=$apikey"
