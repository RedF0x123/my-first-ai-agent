import discord
from discord.ext import commands
import os
import time

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
ALLOWED_USER_ID = os.getenv('ALLOWED_USER_ID')
CHANNEL_ID = 1585721515217784983

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # LOG THE USER ID TO RAILWAY LOGS SO WE CAN SEE IT
    print(f"DEBUG: Message received from {message.author.name} (ID: {message.author.id})")
    print(f"DEBUG: Content: {message.content}")

    # Temporarily remove the ID check
    # if str(message.author.id) != ALLOWED_USER_ID:
    #     return
    
    await message.channel.send("Received — processing command, Sir.")
    await bot.process_commands(message)

@bot.command()
async def status(ctx):
    await ctx.send("Systems online. The system is stable.")

@bot.command()
async def todo(ctx):
    if os.path.exists('TODO.md'):
        with open('TODO.md', 'r') as f:
            await ctx.send(f"```\n{f.read()}\n```")
    else:
        await ctx.send("TODO.md not found.")

bot.run(TOKEN)
