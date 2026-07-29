import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Set up bot intents (Message Content intent is required to read message text)
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("----------------------------------------")
    print(f"Logged in as: {bot.user.name} (ID: {bot.user.id})")
    print("Status: Bot is online and listening for ping commands!")
    print("----------------------------------------")

@bot.event
async def on_message(message):
    # Prevent bot from responding to its own messages
    if message.author == bot.user:
        return

    # Reply 'pong 🏓' if user sends 'ping' or '!ping'
    if message.content.strip().lower() in ["ping", "!ping"]:
        await message.channel.send("pong 🏓")

    # Ensure other commands work if added
    await bot.process_commands(message)

if __name__ == "__main__":
    if not TOKEN or TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("[ERROR] Please set your actual DISCORD_TOKEN in the .env file.")
        print("Example: DISCORD_TOKEN=MTAxMjM0NTY3ODkwMTIzNDU2Nw.G12345.abcdef...")
    else:
        bot.run(TOKEN)
