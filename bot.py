import discord 
import asyncio
import random
from google import genai
from google.genai import types 
from dotenv import load_dotenv
import os
from discord.ext import commands 

load_dotenv()

DISCORD_TOKEN = os.getenv("discord_token")
GEMINI_API_KEY = os.getenv("gemini_api")


intents = discord.Intents.default()

intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def inicio(ctx):
    await ctx.send(f"Hola soy un bot de discord y me llamo {bot.user}")

@bot.command()
async def suma(ctx, num1:int, num2:int):
    resultado = num1 + num2 
    await ctx.send(f"El resultado es: {resultado}")

@bot.command()
async def ppt(ctx):
    opciones = ["piedra","papel","tijera"]
    gana = {"piedra":"tijera", "papel":"piedra", "tijera":"papel"}

    victorias = 0
    derrotas = 0
    empates = 0

    await ctx.send("Piedra. papel o tijera, escribe tu jugada o salir para terminar:")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel 

    while True:
        try:
            msg = await bot.wait_for("message", check=check, timeout=120)
        except asyncio.TimeoutError:
            await ctx.send("Pasaron 2 minutos sin jugar, juego terminado!")
            break 
        jugada = msg.content.lower()
        if jugada == "salir":
            await ctx.send("Gracias por jugar")
            break 
        bot_jugada = random.choice(opciones)

        if jugada == bot_jugada:
            resultado = "Empate"
            empates += 1 
        elif gana[jugada] == bot_jugada:
            resultado = "Ganaste"
            victorias += 1
        else:
            resultado = "Perdiste"
            derrotas += 1

        await ctx.send(f"El bot a elegido: {bot_jugada}")
        await ctx.send(f"El resultado es: {resultado}")

        await ctx.send("Los marcadores son:")
        await ctx.send(f"Ganadas: {victorias}")
        await ctx.send(f"Perdidas: {derrotas}")
        await ctx.send(f"Empates: {empates}")

@bot.command()
async def ia(ctx,*, pregunta):
    await ctx.send("Estoy pensando...")
    client = genai.Client(api_key = GEMINI_API_KEY)

    contenido = [pregunta]

    for imagen in ctx.message.attachments:
        if imagen.content_type and imagen.content_type.startswith("image/"):
            datos = await imagen.read()
            contenido.append(
                types.Part.from_bytes(data=datos, mime_type=imagen.content_type)
            )

    interaction = client.models.generate_content(
        model = "gemini-3.5-flash-lite", 
        contents = contenido
    )
    respuesta = interaction.text

    for i in range(0, len(respuesta), 2000):
        await ctx.send(respuesta[i:i + 2000])
bot.run(DISCORD_TOKEN)
