import discord
import random
import asyncio
from discord.ext import commands
from discord import app_commands
from database import Session, Fortune, Roast, WouldYouRather, User
from datetime import datetime, timedelta

class Client(commands.Bot):

    async def on_ready(self):
        print(f"Logged on as {self.user}!")

        try:
            synced = await self.tree.sync(guild=GUILD_ID)
            print(f"Synced {len(synced)} commands to guild")
        except Exception as e:
            print(f"Error syncing commands: {e}")


    async def on_message(self, message):
        if message.author.bot:
            return

        session = Session()

        user = session.query(User).filter_by(
            user_id=message.author.id
        ).first()

        if user is None:
            user = User(
                user_id=message.author.id,
                username=message.author.name,
                streak=0
            )
            session.add(user)
            session.commit()

        currentTime = datetime.utcnow()

        if (user.last_message_point is None or
            currentTime - user.last_message_point >= timedelta(minutes=1)):

            user.streak += 1
            user.last_message_point = currentTime
            user.username = message.author.name

            session.commit()

        session.close()

        # Your existing greeting feature
        if any(word in message.content.lower() for word in ['hi', 'hello', 'hey']):
            try:
                response = await self.wait_for(
                    'message',
                    check=lambda m: (
                        m.channel == message.channel
                        and m.author != message.author
                        and m.author != self.user
                    ),
                    timeout=120
                )

            except asyncio.TimeoutError:
                await message.channel.send(
                    f'{message.author} got left hanging 💀'
                )

        await self.process_commands(message)


    async def on_voice_state_update(self, member, before, after):

        # Only award points when someone joins a voice channel
        if before.channel is None and after.channel is not None:

            if member.bot:
                return

            session = Session()

            user = session.query(User).filter_by(
                user_id=member.id
            ).first()

            if user is None:
                user = User(
                    user_id=member.id,
                    username=member.name,
                    streak=0
                )
                session.add(user)
                session.commit()

            currentTime = datetime.utcnow()

            if (user.last_voice_point is None or
                currentTime - user.last_voice_point >= timedelta(hours=1)):

                user.streak += 10
                user.last_voice_point = currentTime
                user.username = member.name

                session.commit()

            session.close()

intents = discord.Intents.default()
intents.message_content = True
client = Client(command_prefix="!", intents=intents)

#insert your server id here
GUILD_ID = discord.Object(id=YOUR_SERVER_ID)

@client.tree.command(name="flipcoin", description="Flips a coin", guild=GUILD_ID)
async def flipCoin(interaction: discord.Interaction):
    flipNum = random.randint(1,2)
    if(flipNum == 1):
        await interaction.response.send_message("Tails, sucks for you head people!")
    else:
        await interaction.response.send_message("Heads, sucks for you tail people!")

@client.tree.command(name="8ball", description="Gives you a radnom 8-ball response", guild=GUILD_ID)
async def eightBall(interaction: discord.Interaction):
    responses = [
    "It is certain",
    "It is decidedly so",
    "Without a doubt",
    "Yes definitely",
    "You may rely on it",
    "As I see it, yes",
    "Most likely",
    "Outlook good",
    "Yes",
    "Signs point to yes",
    "Reply hazy, try again",
    "Ask again later",
    "Better not tell you now",
    "Cannot predict now",
    "Concentrate and ask again",
    "Don't count on it",
    "My reply is no",
    "My sources say no",
    "Outlook not so good",
    "Very doubtful"
    ]   

    response = random.randint(0, len(responses)-1)
    
    await interaction.response.send_message(responses[response])

@client.tree.command(name="fortune", description="Gives you a fortune cookie fortune", guild=GUILD_ID)
async def fortune(interaction: discord.Interaction):
    session = Session()

    fortunes = session.query(Fortune).all()

    response = random.randint(0, len(fortunes)-1)

    await interaction.response.send_message(fortunes[response].content)

    session.close()

@client.tree.command(name="addfortune", description="Add a new fortune", guild=GUILD_ID)
async def addFortune(interaction: discord.Interaction, fortune: str):

    session = Session()

    newFortune = Fortune(content=fortune)

    session.add(newFortune)
    session.commit()
    session.close()

    await interaction.response.send_message("Your fortune has been added!")

@client.tree.command(name="wouldyourather", description="Gives you a would you rather question", guild=GUILD_ID)
async def fortune(interaction: discord.Interaction):
    session = Session()

    questions = session.query(WouldYouRather).all()

    question = random.randint(0, len(questions)-1)

    await interaction.response.send_message(questions[question].content)

    session.close()

@client.tree.command(name="addwouldyourather", description="Add a new would you rather", guild=GUILD_ID)
async def addWouldYouRather(interaction: discord.Interaction, would_you_rather: str):

    session = Session()

    newQuestion = WouldYouRather(content=would_you_rather)

    session.add(newQuestion)
    session.commit()
    session.close()

    await interaction.response.send_message("Your question has been added!")

@client.tree.command(name="roast", description="Roast someone", guild=GUILD_ID)
async def roast(interaction: discord.Interaction, user: discord.Member):

    session = Session()
    
    roasts = session.query(Roast).all()
    
    roast = random.randint(0, len(roasts)-1)
    
    response = roasts[roast].content

    session.close()

    await interaction.response.send_message(
        f"{user.mention} {response}"
    )

@client.tree.command(name="addroast", description="Add a new roast", guild=GUILD_ID)
async def addRoast(interaction: discord.Interaction, new_roast: str):

    session = Session()

    newRoast = Roast(content=new_roast)

    session.add(newRoast)
    session.commit()
    session.close()

    await interaction.response.send_message("Your roast has been added!")

@client.tree.command(name="leaderboard", description="Show the top 10 users", guild=GUILD_ID)
async def leaderboard(interaction: discord.Interaction):

    session = Session()

    users = session.query(User).order_by(
        User.streak.desc()
    ).limit(10).all()

    session.close()

    response = "**!! Leaderboard !!**\n\n"

    position = 1

    for user in users:
        response += f"**{position}.** {user.username} - {user.streak} points\n"
        position += 1

    await interaction.response.send_message(response)


#inset your token here for testing
client.run("Your Token")