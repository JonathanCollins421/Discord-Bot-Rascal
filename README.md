##Discord-Bot-Rascal

A simple Python Discord bot with a couple of party functions and a basic point system.

#Important
You will need to provide your own Discord bot token and server ID (Guild ID) to run the bot.

**Never share your Discord bot token publicly.**

#Commands

- `/flipcoin` - Flips a coin and returns heads or tails.
- `/8ball` - Gives a random Magic 8-Ball response.
- `/fortune` - Gives a random fortune.
- `/addfortune` - Adds a new fortune to the database.
- `/wouldyourather` - Gives a random Would You Rather question.
- `/addwouldyourather` - Adds a new Would You Rather question.
- `/roast` - Roasts a selected server member.
- `/addroast` - Adds a new roast to the database.
- `/leaderboard` - Displays the top 10 users by points.

#Point System

Users earn points through server activity:

- Sending a message: +1 point (1-minute cooldown).
- Joining a voice channel: +10 points (1-hour cooldown).

Points are saved in the database and displayed on the leaderboard.
