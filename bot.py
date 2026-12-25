import discord
from discord.ext import commands, tasks
import os
import time
import shutil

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
    # 1. Stop if it's the bot itself
    if message.author == bot.user:
        return
    
    # 2. Stop if it's not the authorized user
    if str(message.author.id) != ALLOWED_USER_ID:
        return

    # 3. If it's a command, let the bot process it
    if message.content.startswith('!'):
        await bot.process_commands(message)
        return

    # 4. If it's a regular message, send ONLY ONE confirmation
    # We use a simple check to avoid repetitive triggers
    await message.channel.send("Received — processing command, Sir.")

@bot.command()
async def status(ctx):
    pending = [f for f in os.listdir('inbox') if f.endswith('.md')]
    with open('memory.md', 'r') as f:
        summary = f.read()[:200]
    await ctx.send(f"Pending items: {len(pending)}\nMemory Summary: {summary}...")

@bot.command()
async def todo(ctx):
    if os.path.exists('TODO.md'):
        with open('TODO.md', 'r') as f:
            await ctx.send(f"```\n{f.read()}\n```")
    else:
        await ctx.send("TODO.md not found.")

@tasks.loop(seconds=3)
async def outbox_loop():
    for filename in os.listdir('outbox'):
        if filename.endswith(('.md', '.txt')):
            with open(f'outbox/{filename}', 'r') as f:
                content = f.read()
                # Assuming bot has access to a channel object to send
                # This part requires a channel ID context; implementation pending setup
                print(f"Would send to Discord: {content}")
            shutil.move(f'outbox/{filename}', f'outbox/sent/{filename}')

bot.run(TOKEN)
