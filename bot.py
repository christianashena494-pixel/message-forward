# ==============================
# TELEGRAM FORWARDING USERBOT
# ==============================

# Import the needed tools
from telethon import TelegramClient, events
from telethon.errors import FloodWaitError
import time
from datetime import datetime

# ==============================
# LOGIN INFORMATION
# ==============================

# Put your own values here
API_ID = 35290802
API_HASH = "c370f5a0ebdac69c685091d4156d9924"
PHONE_NUMBER = "+251944025852"

# ==============================
# CHANNEL CONFIGURATION
# ==============================

# Channels to monitor
SOURCE_CHANNELS = [
    "@aaupharmadepartement",
    "@ClinicalPharmacist21",
    "@pediatricuptodate"
]

# Destination channel
DESTINATION_CHANNEL = "@toponepharmacy"


# ==============================
# CREATE TELEGRAM CLIENT
# ==============================

client = TelegramClient("session", API_ID, API_HASH)

# ==============================
# ==============================
# MESSAGE LISTENER
# ==============================

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):

    try:
        message = event.message

        # Forward every message (text + files + media)
        await client.forward_messages(
            DESTINATION_CHANNEL,
            message
        )

        # Get channel name
        source = await event.get_chat()

        # Print log
        print(f"Forwarded from {source.title} at {datetime.now()}")

    except FloodWaitError as e:
        print(f"Flood wait for {e.seconds} seconds")
        time.sleep(e.seconds)

    except Exception as error:
        print("Error:", error)

    # Handle Telegram rate limit
    except FloodWaitError as e:

        print(f"Flood wait for {e.seconds} seconds")
        time.sleep(e.seconds)

    # Handle session file error
    except FileNotFoundError:

        print("Session file not found. Login again.")

    except Exception as error:

        print("Error:", error)

# ==============================
# START THE BOT
# ==============================

print("Bot is running...")

client.start(phone=PHONE_NUMBER)

client.run_until_disconnected()