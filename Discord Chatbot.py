from operator import truediv
import discord

intents = discord.Intents.default()
intents.message_content = True
intents.members = True  


class MyClient(discord.Client):
  async def on_ready(self):
    print("Bot is online!")

  async def on_member_join(self, member):
    channel = member.guild.system_channel
    if channel is not None:
     await channel.send(f"Welcome to Discord! It's a pleasure to meet you {member.mention}!")

client = MyClient(intents=intents)
client.run("MTUwMzA2MDkxMDE2Njc2OTkwNQ.Gro1Ix.J3DhKtN3CuthuR2gQ67_OZsil33GLPP4-BB61g")
