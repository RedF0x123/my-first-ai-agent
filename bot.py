import discord
from discord.ext import commands
import os
from google import genai

# Setup Gemini
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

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
    if message.author == bot.user or str(message.author.id) != ALLOWED_USER_ID:
        return
    
    # Process commands first
    if message.content.startswith('!'):
        await bot.process_commands(message)
        return

    # Auto-reply with Gemini
    try:
        response = client.models.generate_content(
            model='gemini-2.0-flash', 
            contents=message.content,
        )
        await message.channel.send(response.text)
    except Exception as e:
        await message.channel.send("I'm having trouble connecting to my brain, Sir.")
        print(f"Gemini error: {e}")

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

bot.run(TOKEN)