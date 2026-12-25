import discord
from discord.ext import commands, tasks
import os
import time
import shutil

# Ensure required directories exist
for folder in ['inbox', 'inbox/done', 'outbox', 'outbox/sent']:
    if not os.path.exists(folder):
        os.makedirs(folder)

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
ALLOWED_USER_ID = os.getenv('ALLOWED_USER_ID')

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    outbox_loop.start()

@bot.event
async def on_message(message):
    if str(message.author.id) != ALLOWED_USER_ID:
        return
    
    timestamp = int(time.time())
    with open(f'inbox/msg_{timestamp}.md', 'w') as f:
        f.write(f"From: {message.author.name}\nTime: {timestamp}\n\n{message.content}")
    
    await message.channel.send("Received — queued for JARVIS.")
    await bot.process_commands(message)

@bot.command()
async def status(ctx):
    pending = [f for f in os.listdir('inbox') if f.endswith('.md')]
    await ctx.send(f"Systems online. Pending items in inbox: {len(pending)}")

@tasks.loop(seconds=3)
async def outbox_loop():
    if not os.path.exists('outbox'): return
    for filename in os.listdir('outbox'):
        if filename.endswith(('.md', '.txt')):
            with open(f'outbox/{filename}', 'r') as f:
                content = f.read()
            # Note: This requires a channel ID context to send back to Discord
            print(f"Would send: {content}")
            shutil.move(f'outbox/{filename}', f'outbox/sent/{filename}')

bot.run(TOKEN)
