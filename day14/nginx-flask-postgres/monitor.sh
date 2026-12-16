#!/usr/bin/env bash

URL="http://localhost:8094/db"

echo "Monitoring started"
echo "-------------------------"

for i in {1..10}
do
    TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

    STATUS=$(curl -s \
        --max-time 5 \
        -o /dev/null \
        -w "%{http_code}" \
        "$URL")

    if [ "$STATUS" = "200" ]; then
        echo "$TIMESTAMP - HEALTHY - HTTP $STATUS"
    else
        echo "$TIMESTAMP - ALERT - HTTP $STATUS"
    fi

    sleep 5
done
