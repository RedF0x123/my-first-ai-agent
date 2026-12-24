import discord
from discord.ext import commands
import os

TOKEN = os.getenv('DISCORD_TOKEN')
AUTHORIZED_USER_ID = 1585721515217784983

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

@bot.check
async def globally_block_non_authorized(ctx):
    return ctx.author.id == AUTHORIZED_USER_ID

@bot.command()
async def status(ctx):
    await ctx.send("Systems online, Sir. All modules are functional.")

@bot.command()
async def todo(ctx):
    if os.path.exists('TODO.md'):
        with open('TODO.md', 'r') as f:
            await ctx.send(f"Current Tasks:\n```\n{f.read()}\n```")
    else:
        await ctx.send("TODO.md not found, Sir.")

bot.run(TOKEN)
