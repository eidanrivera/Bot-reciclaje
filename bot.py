# This example requires the 'members' and 'message_content' privileged intents to function.
import os 
import discord
from discord.ext import commands
import random

description = """An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here."""

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)


@bot.event
async def on_ready():
    # Tell the type checker that User is filled up at this point
    assert bot.user is not None

    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    # Joined at can be None in very bizarre cases so just handle that as well
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def coin (ctx):
    """el lanzamiento de una moneda."""
    caras = ["cara", "cruz"]
    await ctx.send(random.choice(caras))
@bot.command()
async def eightball(ctx, *, pregunta):
    """Responde preguntas de forma aleatoria."""

    respuestas = [
        "¡Claro que sí!",
        "No lo creo.",
        "Tal vez.",
        "Definitivamente.",
        "Inténtalo nuevamente.",
        "¡Por supuesto!"
    ]

    await ctx.send(random.choice(respuestas))

@bot.command()
async def verdadomentira(ctx):

    preguntas = {
        "pregunta1": "Las botellas de plástico tardan cientos de años en degradarse.",
        "pregunta2": "Tirar basura al suelo puede contaminar los ríos y mares.",
        "pregunta3": "Quemar basura es una buena forma de cuidar el medioambiente.",
        "pregunta4": "Separar los residuos facilita el reciclaje.",
        "pregunta5": "Las pilas usadas deben tirarse junto con cualquier basura.",
        "pregunta6": "Reutilizar las bolsas ayuda a reducir los residuos.",
        "pregunta7": "Los árboles ayudan a mejorar la calidad del aire.",
        "pregunta8": "Dejar las luces encendidas cuando no se necesitan ahorra energía.",
        "pregunta9": "El humo de los vehículos puede contaminar el aire.",
        "pregunta10": "Los residuos plásticos pueden perjudicar a los animales marinos."
    }

    respuestas = {
        "pregunta1": "Verdadero",
        "pregunta2": "Verdadero",
        "pregunta3": "Falso",
        "pregunta4": "Verdadero",
        "pregunta5": "Falso",
        "pregunta6": "Verdadero",
        "pregunta7": "Verdadero",
        "pregunta8": "Falso",
        "pregunta9": "Verdadero",
        "pregunta10": "Verdadero"
    }

    explicaciones = {
        "pregunta1": "Porque algunos plásticos pueden tardar cientos de años en degradarse.",
        "pregunta2": "Porque la basura puede llegar a los ríos y mares y contaminar el agua.",
        "pregunta3": "Porque quemar basura produce humo y sustancias contaminantes.",
        "pregunta4": "Porque separar los residuos permite aprovechar los materiales reciclables.",
        "pregunta5": "Porque las pilas pueden contener sustancias dañinas y necesitan una recolección especial.",
        "pregunta6": "Porque al reutilizar bolsas disminuimos el uso de bolsas desechables.",
        "pregunta7": "Porque los árboles absorben dióxido de carbono y ayudan al equilibrio ambiental.",
        "pregunta8": "Porque dejar luces encendidas sin necesidad desperdicia electricidad.",
        "pregunta9": "Porque los vehículos liberan gases y partículas que contaminan el aire.",
        "pregunta10": "Porque los animales marinos pueden ingerir plástico o quedar atrapados en él."
    }

    clave = random.choice(list(preguntas.keys()))
    await ctx.send(f"Dato ambiental:{preguntas[clave]}")

    await ctx.send("¿Crees que es verdadero o falso?")

    await ctx.send(f" Respuesta: {respuestas[clave]}")

    await ctx.send(f"¿Por qué?{explicaciones[clave]}")

bot.run('token')
