#!/bin/bash

# Simple shell script to poll Telegram for messages
TOKEN=$TELEGRAM_TOKEN
BASE_URL="https://api.telegram.org/bot$TOKEN"

echo "JARVIS Telegram Bot is online, Sir."

# Get the latest update ID to start from
OFFSET=$(curl -s "$BASE_URL/getUpdates?limit=1" | grep -o '"update_id":[0-9]*' | head -1 | cut -d: -f2)
[ -z "$OFFSET" ] && OFFSET=0 || OFFSET=$((OFFSET + 1))

while true; do
    UPDATE=$(curl -s "$BASE_URL/getUpdates?offset=$OFFSET&timeout=100")
    
    # Check if a message exists
    if echo "$UPDATE" | grep -q '"text"'; then
        # Simple extraction using grep/sed
        MESSAGE=$(echo "$UPDATE" | grep -o '"text":"[^"]*"' | head -1 | cut -d'"' -f4)
        CHAT_ID=$(echo "$UPDATE" | grep -o '"chat":{"id":[0-9]*' | head -1 | cut -d: -f3)
        OFFSET=$(echo "$UPDATE" | grep -o '"update_id":[0-9]*' | tail -1 | cut -d: -f2)
        OFFSET=$((OFFSET + 1))
        
        echo "Received: $MESSAGE"
        
        # Respond
        RESPONSE="I received your message: $MESSAGE. I am processing it, Sir."
        curl -s -d "chat_id=$CHAT_ID&text=$RESPONSE" "$BASE_URL/sendMessage" > /dev/null
    fi
    sleep 1
done
