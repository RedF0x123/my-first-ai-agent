# Fetch the last message from the channel using the Discord API
# Replace <YOUR_BOT_TOKEN> with your actual token in the header
curl -H "Authorization: Bot $DISCORD_TOKEN" \
     "https://discord.com/api/v10/channels/1585721515217784983/messages?limit=1"
