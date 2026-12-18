#!/usr/bin/env bash

set -euo pipefail

IMAGE="${1:-day16-flask:1.0}"
CONTAINER="day16-smoke-$$"
URL="http://127.0.0.1:8096/health"

echo "Starting smoke test..."

docker run -d \
  --name "$CONTAINER" \
  -p 127.0.0.1:8096:8000 \
  "$IMAGE"

cleanup() {
    docker rm -f "$CONTAINER" > /dev/null 2>&1 || true
}

trap cleanup EXIT

echo "Waiting for application..."

for attempt in {1..15}
do
    if response=$(curl -fsS --max-time 3 "$URL" 2>/dev/null)
    then
        if python3 -c \
          'import json, sys
assert json.loads(sys.argv[1])["status"] == "healthy"' \
          "$response"
        then
            echo "Smoke test passed."
            echo "$response"
            exit 0
        fi
    fi

    echo "Attempt $attempt failed. Retrying..."
    sleep 2
done

echo "Smoke test failed."

docker logs "$CONTAINER"

exit 1
