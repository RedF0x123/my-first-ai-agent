import discord
from discord.ext import commands, tasks
import os
import time
import shutil

# Ensure required directories exist at startup
for folder in ['inbox', 'inbox/done', 'outbox', 'outbox/sent']:
    if not os.path.exists(folder):
        os.makedirs(folder)

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
ALLOWED_USER_ID = os.getenv('ALLOWED_USER_ID')
CHANNEL_ID = 1585721515217784983

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    if not outbox_loop.is_running():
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

@tasks.loop(seconds=5)
async def outbox_loop():
    # Define absolute paths
    base_path = os.getcwd()
    outbox_path = os.path.join(base_path, 'outbox')
    sent_path = os.path.join(outbox_path, 'sent')

    # Ensure directories exist with absolute paths
    if not os.path.exists(outbox_path):
        try:
            os.makedirs(outbox_path, exist_ok=True)
            os.makedirs(sent_path, exist_ok=True)
            # If we just created it, there's nothing to process yet
            return
        except Exception as e:
            print(f"Error creating directories: {e}")
            return

    # Verify it is actually a directory before listing
    if not os.path.isdir(outbox_path):
        print(f"DEBUG: {outbox_path} exists but is not a directory.")
        return

    # Now safely list and process files
    try:
        files = os.listdir(outbox_path)
        for filename in files:
            # Skip the 'sent' directory and other subdirectories
            if filename == 'sent':
                continue
                
            if filename.endswith(('.md', '.txt')):
                file_path = os.path.join(outbox_path, filename)
                
                with open(file_path, 'r') as f:
                    content = f.read()
                
                channel = bot.get_channel(CHANNEL_ID)
                if channel:
                    await channel.send(f"Outbox update:\n{content}")
                
                shutil.move(file_path, os.path.join(sent_path, filename))
    except Exception as e:
        print(f"Error in outbox loop: {e}")

bot.run(TOKEN)
