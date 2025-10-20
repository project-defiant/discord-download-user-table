import discord
import csv
import asyncio
import os

# --- Configuration ---
GUILD_NAME = os.getenv("DISCORD_SERVER_NAME")
OUTPUT_FILE = "discord_users.csv"
BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

print(f"guild name: {GUILD_NAME}")

# --- Setup ---
intents = discord.Intents.default()
intents.members = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user}")

    guild = discord.utils.get(client.guilds, name=GUILD_NAME)
    if guild is None:
        print(f"❌ Guild '{GUILD_NAME}' not found.")
        await client.close()
        return

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Username", "User ID", "Roles"])

        async for member in guild.fetch_members(limit=None):
            roles = [role.name for role in member.roles if role.name != "@everyone"]
            writer.writerow([member.name, member.id, ", ".join(roles)])

    print(f"📁 Export complete: {OUTPUT_FILE}")
    await client.close()


client.run(BOT_TOKEN)
