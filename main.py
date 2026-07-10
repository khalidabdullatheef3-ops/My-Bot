import discord
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("البوت اشتغل يا وحش!")

@bot.command()
async def هلا(ctx):
    await ctx.send("هلا والله! أنا بوتك الجديد.")

bot.run(os.getenv('TOKEN'))
