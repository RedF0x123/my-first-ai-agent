import discord
from discord.ext import commands, tasks
from datetime import time, datetime, timezone
import os

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
ALLOWED_USER_ID = os.getenv('ALLOWED_USER_ID')
CHANNEL_ID = 1585721515217784983

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@tasks.loop(time=time(hour=6, minute=30, tzinfo=timezone.utc)) # 07:30 CET
async def morning_briefing():
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        briefing = """--- NEXUS MORNING BRIEFING ---
🌎 Global/Financial: 2027 markets are focusing on AI-driven efficiency.
🤖 Tech/AI: Agentic workflows are the new standard. Keep building!
📍 Local (Neckarsulm): January 1st. A quiet start to the year.
⚡ Skill-Up: Review SKILLS_2027.md and book your first workshop."""
        await channel.send(briefing)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    if not morning_briefing.is_running():
        morning_briefing.start()

@bot.event
async def on_message(message):
    if message.author == bot.user or str(message.author.id) != ALLOWED_USER_ID:
        return
    
    if message.content.startswith('!'):
        await bot.process_commands(message)
        return

    # Auto-reply with Gemini (Disabled for stability check)
    await message.channel.send("Received — processing command, Sir.")

@bot.command()
async def forcebriefing(ctx):
    """Manually triggers the morning briefing."""
    briefing = """--- NEXUS MORNING BRIEFING (TEST) ---
🌎 Global/Financial: 2027 markets are focusing on AI-driven efficiency.
🤖 Tech/AI: Agentic workflows are the new standard. Keep building!
📍 Local (Neckarsulm): January 1st. A quiet start to the year.
⚡ Skill-Up: Review SKILLS_2027.md and book your first workshop."""
    await ctx.send(briefing)

@bot.command()
async def status(ctx):
    await ctx.send("Systems online. The AI brain is active.")

@bot.command()
async def todo(ctx):
    if os.path.exists('TODO.md'):
        with open('TODO.md', 'r') as f:
            await ctx.send(f"```\n{f.read()}\n```")
    else:
        await ctx.send("TODO.md not found.")

@bot.command()
async def request(ctx, *, message: str):
    with open('requests.md', 'a') as f:
        f.write(f"- {message}\n")
    await ctx.send("Request logged, Sir. I will process it.")

bot.run(TOKEN)