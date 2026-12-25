import discord
import os
from dotenv import load_dotenv 

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

#Setting up intents for the bot
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} is now online!")

    
@bot.event
async def on_message(message):

#Preventing bot from responding to itself
    if message.author == bot.user:
        return

#Responding to user's message
    if message.content == "!hello":
        await message.channel.send( "Hello! Welcome to the server! How can i help you? (Use !help to see all commands)")
    elif message.content == "!hi":
        await message.channel.send("Hello there! How are you doing today?")
    elif message.content == "!hey":
        await message.channel.send("Hey! What's up")
    elif message.content == "!bye" or message.content == "!goodbye" or message.content == "!see you":
        await message.channel.send("Goodbye! Have a great day!")
    elif message.content == "!help":
        await message.channel.send("Here are some commands you can use:\n!hello, !hi, !hey -- Greet the bot\n!bye, !goodbye, !see you -- Leaving greetings.")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        welcome_message = f"""Welcome to the server, {member.mention}!
                           I'm PyMate, your friendly server assistant.
                           
                           Here's how you can interact with me:
                           * !hello - Say hello
                           * !hi - Greeting
                           * !hey - Start a conversation
                           * !bye - Say goodbye
                           * !help - View all available commands
                           
                           Feel free to chat with me anytime! 
                           Enjoy your stay!"""
        await channel.send(welcome_message)
bot.run(TOKEN)