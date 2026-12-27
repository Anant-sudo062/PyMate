#import modules
import discord
import os
import random
import difflib
from dotenv import load_dotenv 

load_dotenv()
guessing_games = {}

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
    "!guess" : "Start a number-guessing game",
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
                await message.channel.send("Invalid command format :\nUse -- !calc <number> operator <number>")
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
            
    #Number-guess game
    elif message.content == "!guess":
        guessing_games[message.author.id] = {
            "number": random.randint(1, 100),
            "attempts": 10
        }
        await message.channel.send("I've picked a number between 1 and 100."
                                   "Try guessing it using !guess <number>!"
                                   )
    elif message.content.startswith("!guess "):
        try:
            parts = message.content.split()
            if len(parts) != 2:
                await message.channel.send("Inavlid command format :\nUse -- !guess <number> ")
                return
            
            guess = int(parts[1])
            #Validate range(1-100)
            if guess < 1 or guess > 100:
                            await message.channel.send("Please enter number between 1 and 100.")
                            return
            #Check if user has an active game
            if message.author.id not in guessing_games:
                await message.channel.send("Start a game first using !guess!")
                return
            #retrieving the secret number
            sec_num = guessing_games[message.author.id]["number"]
            
            #game logic
            guessing_games[message.author.id]["attempts"] -= 1
            remaining = guessing_games[message.author.id]["attempts"]
            
            if guess == sec_num:
                await message.channel.send(
                    f"Congratulations! You guessed the number in {10 - remaining} attempts."
                )
                del guessing_games[message.author.id]
                return
            elif remaining == 0:
                await message.channel.send(
                    f"Game Over! The number was {sec_num}."
                )
                del guessing_games[message.author.id]
                return
            elif guess < sec_num:
                await message.channel.send(
                    f"Too low! Try going higher.\n Attempts remaining : {remaining}"
                )    
            else:
                await message.channel.send(
                    f"Too high! Try going lower.\n Attempts remaining : {remaining}"
                    )
        
        except ValueError:
            await message.channel.send("Please enter a valid integer.")
            
    else:
        parts = message.content.strip().split()
        
        if parts and parts[0].startswith("!"):
            typed_command = parts[0].lower()
            
            matches = difflib.get_close_matches(
                typed_command,
                list(commands.keys()),
                n=1,
                cutoff=0.6
            )
            if matches:
                await message.channel.send(
                    f"Unknown command! Did you mean {matches[0]}?"
                )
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