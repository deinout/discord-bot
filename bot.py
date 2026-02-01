import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")

@bot.command()
async def rules(ctx):
    embed = discord.Embed(
        title="Правила сервера",
        description=(
            "Общение в чате строится на взаимоуважении. Запрещены: буллинг, преследование, "
            "оскорбления, унижение чести и достоинства, а также любые призывы к насилию.\n\n"
            "Спам запрещен и карается баном. Систематический флуд в темах, в которых он запрещен, карается мутом.\n\n"
            "Запрещен 18/21+ и любой другой шок контент. Контент эротического характера позволителен "
            "к рассылке только с совершеннолетними персонажами с обязательной цензурой.\n\n"
            "Никаких конфликтов, только дебаты! Помним про взаимоуважение."
        ),
        color=0xFF0000
    )
    await ctx.send(embed=embed)

bot.run(os.getenv("DISCORD_TOKEN"))

