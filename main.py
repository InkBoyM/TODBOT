import os
import random
import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

truths = [
    "If ICE came, who would be the first victem?",
    "What’s the most embarrassing song you like?",
    "If you had to date one person in this server that is the OPPOSITE gender, who would it be?",
    "Who is/was your least favorite teacher/proffesor?",
    "What’s the last thing you searched on Google?"
]

dares = [
    "Send the most EMBARRASING image of someone in this server that you have!",
    "Sing a line from the song Crazy Story by King Von",
    "PASS",
    "Get a glass of water with the most ice you can handle!",
    "Who is the non-straightest person here and why?",
    "Who is the straightest person here?"
]

class TruthDareView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Truth", style=discord.ButtonStyle.success)
    async def truth(self, interaction: discord.Interaction, button: discord.ui.Button):
        question = random.choice(truths)
        await interaction.response.send_message(
            f"🟢 **Truth:** {question}",
            view=TruthDareView()
        )

    @discord.ui.button(label="Dare", style=discord.ButtonStyle.danger)
    async def dare(self, interaction: discord.Interaction, button: discord.ui.Button):
        challenge = random.choice(dares)
        await interaction.response.send_message(
            f"🔴 **Dare:** {challenge}",
            view=TruthDareView()
        )

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

@bot.tree.command(name="start", description="Start a game of Truth or Dare")
async def start(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🎉 **Truth or Dare!** Choose one:",
        view=TruthDareView()
    )

bot.run(os.getenv("DISCORD_TOKEN"))
