import discord
import os
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Bot connecté : {bot.user.name}')

@bot.event
async def on_message(message):
    # 1. Toujours ignorer ses propres messages
    if message.author == bot.user:
        return

    # 2. Afficher le message dans le terminal
    # On affiche l'auteur, le salon et le texte
    print(f"[{message.channel.name}] {message.author}: {message.content}")

    # 3. Ton test sur le salon "stream"
    if message.channel.name == "stream":
        pass
        #await message.channel.send("J'observe ce canal... 👀")

    # 4. Ne pas oublier de traiter les commandes (!ping, etc.)
    await bot.process_commands(message)

@bot.command()
async def ping(ctx):
    await ctx.send('Pong ! 🏓')

bot.run(TOKEN)