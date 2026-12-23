import discord
from discord import app_commands
from discord.ext import commands
from flask import Flask
from threading import Thread
import os

app = Flask('')
@app.route('/')
def home():
    return "TENSAI TA ON PRA SEMPRE"
Thread(target=lambda: app.run(host='0.0.0.0', port=8080)).start()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

PRECO_MEDIO = {
    "Excalibur": "R$ 8,00", "Firebrand": "R$ 9,00", "Holy Sword": "R$ 8,00",
    "Void Sword": "R$ 9,00", "Windforce": "R$ 8,00", "Cyber Blade": "R$ 7,00",
    "Aurorum": "R$ 9,00", "Musara": "R$ 9,00", "Zoru": "R$ 9,00",
    "Solarus": "R$ 8,00", "Trident": "R$ 9,00", "Soul Scythe": "R$ 11,00",
    "Dune Cleaver": "R$ 10,00", "Dark Blade": "R$ 2,00", "Dragonslayer Blade": "R$ 2,00",
    "Red Saber": "R$ 2,00", "Spark Sword": "R$ 3,00", "Neo-Neko Katana": "R$ 25,00",
    "Yin Yang Greatsword": "R$ 30,00", "Void Blade": "R$ 35,00", "Infinity": "R$ 50,00",
    "Serpent Katana": "R$ 20,00", "Crescendo": "R$ 15,00", "Kurogin Katana": "R$ 18,00",
    "Dual Fire Katana": "R$ 22,00",
}
ESPADAS = list(PRECO_MEDIO.keys())
ESTOQUE = {}

async def espadas_autocomplete(interaction: discord.Interaction, current: str):
    return [app_commands.Choice(name=e, value=e) for e in ESPADAS if current.lower() in e.lower()][:25]

@bot.event
async def on_ready():
    print(f"✅ TENSAI ON! {bot.user}")
    bot.tree.clear_commands(guild=None)
    await bot.tree.sync()
    synced = await bot.tree.sync()
    print(f"✅ {len(synced)} comandos!")

@bot.tree.command(name="espadas-preco", description="Ver preço médio de todas as espadas Blade Ball")
async def espadas_preco(interaction: discord.Interaction):
    embed = discord.Embed(title="🗡️ TABELA DE PREÇOS - BLADE BALL TENSAI", description="Preço médio que a gente cobra! Tu pode mudar no /criar-stock", color=0xFFD700)
    texto = ""
    for nome, preco in PRECO_MEDIO.items():
        texto += f"🗡️ {nome} — **{preco}**\n"
    embed.add_field(name="Espadas", value=texto, inline=False)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="criar-stock", description="Criar stock Blade Ball TENSAI")
@app_commands.autocomplete(espada=espadas_autocomplete)
async def criar_stock(interaction: discord.Interaction, espada: str, quantidade: int, preco: str = None, descricao: str = None, foto: str = None):
    preco_final = preco if preco else PRECO_MEDIO.get(espada, "R$ 10,00")
    descricao_final = descricao if descricao else f"Espada {espada} - Blade Ball TENSAI"
    ESTOQUE[espada] = {"qtd": quantidade, "preco": preco_final, "descricao": descricao_final, "foto": foto}
    embed = discord.Embed(title=f"🗡️ {espada}", description=descricao_final, color=0x00ff00)
    embed.add_field(name="💰 Preço", value=preco_final, inline=True)
    embed.add_field(name="📦 Estoque", value=str(quantidade), inline=True)
    if foto:
        embed.set_image(url=foto)
    await interaction.response.send_message(f"✅ Stock criado!", embed=embed)

@bot.tree.command(name="stock", description="Ver estoque Blade Ball")
async def stock(interaction: discord.Interaction):
    if not ESTOQUE:
        await interaction.response.send_message("📦 Stock vazio! Usa `/criar-stock`")
        return
    texto = "📦 **STOCK TENSAI - BLADE BALL**\n\n"
    for nome, info in ESTOQUE.items():
        texto += f"🗡️ {nome} | {info['preco']} | Estoque: {info['qtd']}\n"
    await interaction.response.send_message(texto)

bot.run(os.getenv("DISCORD_TOKEN"))
