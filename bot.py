import discord
from discord.ext import commands
import os

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
ALLOWED_USER_ID = os.getenv('ALLOWED_USER_ID')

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

    # DEBUG: Log every message so we can verify the bot is "seeing" them
    print(f"DEBUG: I see a message from {message.author.name} (ID: {message.author.id})")
    print(f"DEBUG: Content: {message.content}")

    # Ensure the user is authorized
    if str(message.author.id) != ALLOWED_USER_ID:
        return
    
    await bot.process_commands(message)

@bot.command()
async def status(ctx):
    # Check if memory.md exists before opening
    if os.path.exists('memory.md'):
        with open('memory.md', 'r') as f:
            summary = f.read()[:200]
            await ctx.send(f"Systems online. Memory: {summary}...")
    else:
        await ctx.send("Systems online. (Note: memory.md not found).")
        

@bot.command()
async def todo(ctx):
    if os.path.exists('TODO.md'):
        with open('TODO.md', 'r') as f:
            await ctx.send(f"```\n{f.read()}\n```")
    else:
        await ctx.send("TODO.md not found.")

@bot.command()
async def request(ctx, *, message: str):
    """Saves a request for JARVIS to process later."""
    with open('requests.md', 'a') as f:
        f.write(f"- {message}\n")
    await ctx.send("Request logged, Sir. I will process it when I am back on duty.")

bot.run(TOKEN)
