import discord
from discord.ext import commands
import random
import logging

#Logging 
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

#Intents
intents = discord.Intents.default()
intents.message_content = True

#Bot Setup
bot = commands.Bot(command_prefix='!', intents=intents)

#Token
with open("token.txt", "r") as f:
    token = f.readline().strip()

@bot.event
async def on_ready():
    print(f"We have logged in as {bot.user}")



def to_base_6(num: int) -> str:
    if num == 0:
        return "0"
    ans = ""
    while num > 0:
        ans = str(num%6) + ans
        num //= 6
    return ans

def num_to_die(num):
    dice_rolls = {
    "1": "⚀",
    "2": "⚁",
    "3": "⚂",
    "4": "⚃",
    "5": "⚄",
    "6": "⚅",
    "0": "⟡",
}
    ans = ""
    if num <= 6:
        return dice_rolls[str(num)]
    for char in to_base_6(num):
        ans += dice_rolls[char]
    return ans
@bot.command()
async def roll(ctx, *args):
    if len(args) == 0:
        await ctx.send(f"{num_to_die(random.randint(1,6))}")
    elif len(args) == 1:
        try:
            arg = int(args[0])
        except:
            await ctx.send("womp womp")
            return
        ans = random.randint(1, arg)
        await ctx.send(f"{num_to_die(ans)}{ans}")
    elif len(args) == 2:
        try:
            arg1, arg2 = int(args[0]), int(args[1])
        except:
            await ctx.send("womp womp")
            return
        if arg1 > arg2:
            arg1, arg2 = arg2, arg1
        ans = random.randint(arg1, arg2)
        await ctx.send(f"{num_to_die(ans)}{ans}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith('!d'):
        try:
            dice = int(message.content.lstrip('!d'))
        except ValueError:
            await message.channel.send("Incorrect format, !d[NUMBER]")
            return
        result = random.randint(1, dice)
        if message.author.name.lower() == "stone_stones":
            await message.channel.send(f"{num_to_die(0)} 0")
            return
        await message.channel.send(f"{num_to_die(result)} {result}")
    await bot.process_commands(message)




bot.run(token, log_handler=handler, log_level=logging.DEBUG)