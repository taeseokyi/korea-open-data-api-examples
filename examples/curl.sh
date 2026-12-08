#!/usr/bin/env bash
# Usage: RAPIDAPI_KEY=... ./examples/curl.sh [path]
# Default path: market/earnings.json
set -eu
: "${RAPIDAPI_KEY:?set RAPIDAPI_KEY to your RapidAPI key}"
HOST=korea-open-data-api.p.rapidapi.com
curl -sS "https://$HOST/v1/${1:-market/earnings.json}" \
  -H "x-rapidapi-host: $HOST" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY"
