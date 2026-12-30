#import modules
import discord
import os
import random
import difflib
import textwrap
import sys
from dotenv import load_dotenv 

load_dotenv()
guessing_games = {}

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    print("Error: DISCORD_TOKEN not found! Check your .env file.")
    sys.exit(1)

#Setting up intents for the bot
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = discord.Client(intents=intents)

#COMMANDS
commands = {
    "!hello" : "Say hello to PyMate",
    "!hi" : "Greet PyMate",
    "!hey" : "Start a conversation",
    "!bye" : "Say goodbye",
    "!goodbye" : "Say goodbye",
    "!see you" : "Say goodbye",
    "!calc" : "Perform basic mathematical calculations",
    "!guess" : "Start a number-guessing game",
    "!quiz" : "Start a python quiz",
    "!answer" : "Answer quiz questions",
    "!exit" : "Exit the quiz",
    "!serverinfo" : "Get server details",
    "!help" : "View all available commands"
}

#QUIZ
quiz_questions = [
    {
        "question" : "Which of the following is a valid and legal variable name in Python?",
        "options" : ["A. 2nd_place", "B. my-name", "C. class", "D. user_age"],
        "answer" : "D"
    },
    {
        "question" : "What is the data type of the result of the expression 10 / 2 in Python?",
        "options" : ["A. float", "B. int", "C. str", "D. bool"],
        "answer" : "A"
    },
    {
        "question" : "What will be the output of print('py' + 'thon')?",
        "options" : ["A. py thon", "B. py+thon", "C. python", "D. TypeError"],
        "answer" : "C"
    },
    {
        "question" : "What does the expression 5 != 5 evaluate to in Python?",
        "options" : ["A. True", "B. None", "C. 5", "D. False"],
        "answer" : "D"
    },
    {
        "question" : "What will type(True) return in Python?",
        "options" : ["A. <class 'int'>", "B. <class 'bool'>", "C. <class 'str'>", "D. <class 'float'>"],
        "answer" : "B"
    },
    {
        "question" : "Which of the following Python data types is immutable?",
        "options" : ["A. list", "B. set", "C. tuple", "D. dict"],
        "answer" : "C"
    },
    {
        "question" : "What is the output of print(`2 ** 3 ** 2`) in Python?",
        "options" : ["A. 64", "B. 18", "C. 512", "D. 723"],
        "answer" : "C"
    },
    {
        "question" : "What is the output of print(`2 * 3 / 2`) in Python?",
        "options" : ["A. 4", "B. 3.0", "C. 3", "D. 2"],
        "answer" : "B"
    },
    {
        "question" : "Which data type is used for integer values?",
        "options" : ["A. int", "B. double", "C. list", "D. float"],
        "answer" : "A"
    },
    {
        "question" : "Which function is used to take input in Python?",
        "options" : ["A. int", "B. scanf()", "C. input()", "D. pow()"],
        "answer" : "C"
    }
]

active_quizzes = {}

@bot.event
async def on_ready():
    print(f"{bot.user} is now online!")

    
@bot.event
async def on_message(message):
    try:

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
            await message.channel.send("Goodbye! Have a nice day!")
        
        elif message.content == "!help":
            help_text = "Here are some commands you can use:\n"
            for command, description in commands.items():
                help_text += f"{command} - {description}\n"
                
            await message.channel.send(help_text)
            
        #Calculator
        elif message.content == "!calc" or message.content.startswith("!calc"):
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
        
        #Quiz
        elif message.content == "!quiz":
            active_quizzes[message.author.id] = {
                "question_index" : 0,
                "score" : 0
            }
            question_index = active_quizzes[message.author.id]["question_index"]
            question = quiz_questions[question_index]
            quiz_text = question["question"] + "\n"

            for option in question["options"]:
                quiz_text += option + "\n"
            await message.channel.send(quiz_text)    

        elif message.content == "!answer" or message.content.startswith("!answer"):
            parts = message.content.split()
            if len(parts) != 2:
                await message.channel.send("Invalid command format :\nUse -- !answer <option>")
                return
            
            if message.author.id not in active_quizzes:
                await message.channel.send("You haven't started a quiz yet! Use !quiz to begin.")
                return
            
            question_index = active_quizzes[message.author.id]["question_index"]
            question = quiz_questions[question_index]
            user_answer = parts[1].upper()
            
            if user_answer not in ['A', 'B', 'C', 'D']:
                await message.channel.send("Invalid answer")
                return
            
            if user_answer == question["answer"]:
                await message.channel.send("Correct answer!")
                active_quizzes[message.author.id]["score"] += 1
            else:
                await message.channel.send("Wrong answer!")
            
            active_quizzes[message.author.id]["question_index"] += 1
            
            if active_quizzes[message.author.id]["question_index"] >= len(quiz_questions):
                final_score = active_quizzes[message.author.id]["score"]
                
                await message.channel.send(f"Quiz finished! Your final score is {final_score}/{len(quiz_questions)}")
                del active_quizzes[message.author.id]
                return
            else:
                question_index = active_quizzes[message.author.id]["question_index"]
                question = quiz_questions[question_index]
                quiz_text = question["question"] + "\n"

                for option in question["options"]:
                    quiz_text += option + "\n"

                await message.channel.send(quiz_text)
        elif message.content.upper() in ["A", "B", "C", "D"]:
            if message.author.id in active_quizzes:
                await message.channel.send("Invalid format! Please use !answer followed by your option. Example: !answer B")
                return
        
        elif message.content == "!exit":
            if message.author.id in active_quizzes:
                del active_quizzes[message.author.id]
                await message.channel.send("You have exited the Quiz.")
                return
            else:
                await message.channel.send("You don't have an active quiz.")
                return
        
        #Server-Information
        elif message.content.startswith("!serverinfo"):
            if message.content != "!serverinfo":
                await message.channel.send("Invalid format! Use !serverinfo")
                return

            if message.guild is None:
                await message.channel.send("This command can only be used in the server.")
                return
            #Server details
            serv_name = message.guild.name
            serv_id = message.guild.id
            serv_mem_count = message.guild.member_count
            serv_create_date = message.guild.created_at.strftime("%d %B, %Y")
            serv_owner = message.guild.owner
            serv_owner_name = serv_owner.name if serv_owner else "Unknown"

            await message.channel.send(
                f"Server details:\n"
                f"Server name -- {serv_name}\n"
                f"Server ID -- {serv_id}\n"
                f"Server Members -- {serv_mem_count}\n"
                f"Server Owner -- {serv_owner_name}\n"
                f"Server Creation Date -- {serv_create_date}"
            )
            return
                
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
    except Exception as e:
        print(f"Unexpected error occurred: {e}")
        await message.channel.send("Oops! Something went wrong while processing your command.")            

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        welcome_message = textwrap.dedent(f"""
                                          Welcome to the server, {member.mention}!
                                          I'm PyMate, your friendly server assistant.
                                            
                                          Here's how you can interact with me:
                                          
                                          !hello - Say hello
                                          !hi - Greeting
                                          !hey - Start a conversation
                                          !bye - Say goodbye
                                          !help - View all available commands
                                            
                                          Feel free to chat with me anytime! 
                                          Enjoy your stay!""")
        await channel.send(welcome_message)
        

bot.run(TOKEN)