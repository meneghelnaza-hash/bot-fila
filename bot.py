import discord
from discord.ext import commands
from discord import app_commands
from flask import Flask
from threading import Thread
import os

# --- KEEP ALIVE PRA RENDER NÃO DERRUBAR ---
app = Flask('')
@app.route('/')
def home():
    return "TENSAI TA ON PRA SEMPRE"
def run():
    app.run(host='0.0.0.0', port=8080)
Thread(target=run).start()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

fila = []

class FilaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="✅ ENTRAR NA FILA", style=discord.ButtonStyle.green)
    async def entrar(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id not in fila:
            fila.append(interaction.user.id)
            await interaction.response.send_message(f"✅ {interaction.user.mention} entrou! Você é o #{len(fila)}", ephemeral=True)
        else:
            await interaction.response.send_message("Você já está na fila!", ephemeral=True)

    @discord.ui.button(label="❌ SAIR", style=discord.ButtonStyle.red)
    async def sair(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id in fila:
            fila.remove(interaction.user.id)
            await interaction.response.send_message("❌ Você saiu da fila!", ephemeral=True)
        else:
            await interaction.response.send_message("Você nem tá na fila!", ephemeral=True)

    @discord.ui.button(label="🔒 FECHAR FILA", style=discord.ButtonStyle.grey)
    async def fechar(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("🔒 **FILA TENSAI FECHADA!**")

@bot.event
async def on_ready():
    print(f"✅ TENSAI BOT ON! {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ {len(synced)} comandos sincronizados!")
    except Exception as e:
        print(e)

@bot.tree.command(name="criar-fila", description="TENSAI - Criar fila")
async def criar_fila(interaction: discord.Interaction):
    fila.clear()
    await interaction.response.send_message("🎮 **FILA TENSAI ABERTA!**\nClique pra entrar!", view=FilaView())

@bot.tree.command(name="stock", description="Ver estoque TENSAI")
async def stock(interaction: discord.Interaction):
    await interaction.response.send_message(f"📦 **STOCK TENSAI**\nPessoas na fila: {len(fila)}")

bot.run(os.getenv("DISCORD_TOKEN"))
