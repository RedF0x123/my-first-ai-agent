# Discord Integration Plan

## Steps to Implement
1. Create a Discord Application & Bot in the [Discord Developer Portal](https://discord.com/developers/applications).
2. Save the Bot Token as a sandbox secret.
3. Write `scripts/discord_bot.py` to interact with the API.
4. Add authentication logic to ensure the bot only processes commands from your specific Discord User ID.
5. Create a systemd service or background process to keep the bot running.

## Security Warning
- NEVER share your Bot Token.
- The bot will be configured to ignore all messages except those sent by your User ID.
