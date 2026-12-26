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

commands = {
    "!hello" : "Say hello to PyMate",
    "!hi" : "Greet PyMate",
    "!hey" : "Start a conversation",
    "!bye" : "Say goodbye",
    "!goodbye" : "Say goodbye",
    "!see you" : "Say goodbye",
    "!calc" : "Perform basic mathematical calculations",
    "!help" : "View all available commands"
}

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
        help_text = "Here are some commands you can use:\n"
        for command, description in commands.items():
            help_text += f"{command} - {description}\n"
            
        await message.channel.send(help_text)
        
    #Calculator
    elif message.content.startswith("!calc"):
        try:
            parts = message.content.split()
            if len(parts) != 4:
                await message.channel.send("Invalid command format :\n Use : !calc number operator number")
                return
            num1 = float(parts[1])
            operator = parts[2]
            num2 = float(parts[3])
            
            match operator:
                case "+":
                    result = num1 + num2    
                case "-":
                    result = num1 - num2
                case "*":
                    result = num1 * num2
                case "/":
                    result = num1 / num2
                case _:
                    await message.channel.send("Invalid operator. Please provide valid operator.")
                    return
            await message.channel.send(f"Result : {result}")
        except ValueError:
            await message.channel.send("Please give valid numbers and an operator")
        
        except ZeroDivisionError:
            await message.channel.send("Cannot divide by zero")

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