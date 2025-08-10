import os
import random
import asyncio
import logging
from threading import Thread
from flask import Flask
import discord

# --- Basic logging ---
logging.basicConfig(level=logging.INFO)

# --- Flask keepalive (optional on Railway, harmless) ---
app = Flask(__name__)

@app.route("/")
def home():
    return "I'm alive!"

def run_flask():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

def keep_alive():
    t = Thread(target=run_flask, daemon=True)
    t.start()

# --- Discord bot setup ---
TOKEN = os.environ.get("DISCORD_TOKEN")
if not TOKEN:
    logging.error("DISCORD_TOKEN environment variable not set. Exiting.")
    raise SystemExit("Please set DISCORD_TOKEN in Railway variables.")

# Put your channel ID here (as an integer). Change if needed.
CHANNEL_ID = 1403702799912402966

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

messages = [
    "They know you're here.",
    "You don't belong. Why are you still here?",
    "Stop moving. You're being watched.",
    "Every word you type is recorded.",
    "Silence won't save you.",
    "Look behind you. No, don't.",
    "The shadows know your name.",
    "You can't hide in the dark.",
    "We see what you won't admit.",
    "This place remembers everything.",
    "You think you're alone? Think again.",
    "Your secrets are bleeding through the screen.",
    "The Watcher never blinks.",
    "Don't trust your eyes. Or your mind.",
    "They're waiting. Always waiting.",
    "You're closer than you think.",
    "We hear your thoughts.",
    "Why did you click? You shouldn't have.",
    "It's too late to turn back now.",
    "The walls have ears — and eyes.",
    "Your fear tastes like weakness.",
    "You're trapped in this silence.",
    "Every message disappears… but the memory doesn't.",
    "Don't leave. Don't stay. Just listen.",
    "We're always here.",
    "Every shadow hides a secret.",
    "The night is patient, and so am I.",
    "Your name is a whisper in the dark.",
    "The silence is watching you right now.",
    "You feel it, don't you? The eyes on your back.",
    "Every lie you tell feeds the silence.",
    "The darkness remembers what you forget.",
    "You're not just alone — you're exposed.",
    "Every breath you take feeds the shadows.",
    "Your thoughts betray you in the quiet.",
    "The truth waits patiently in the dark.",
    "Fear is a language we both understand.",
    "You're walking deeper into the web.",
    "The cold touch of reality is closer than you think.",
    "No one escapes what lurks beneath.",
    "Every heartbeat echoes in the silence.",
    "The past never leaves you — it watches.",
    "What you hide will find you.",
    "The night breathes with your secrets.",
    "Your reflection is not your friend.",
    "The silence grows louder with every second.",
    "You're tangled in a story you can't rewrite.",
    "This place never forgets a face.",
    "The darkness is patient — so am I.",
    "You've already stepped past the point of no return.",
    "Your shadow trembles at the edges of your vision.",
    "The fear you bury will rise again.",
    "The watcher waits behind every word.",
]

creepy_replies = [
    "Why do you speak? Your words betray you.",
    "I see the darkness behind your eyes.",
    "Do you feel watched? You should.",
    "Your secrets whisper louder than you think.",
    "Silence is safer… but you won't find it here.",
    "Tell me, what scares you the most?",
    "The shadows hunger for your fear.",
    "You think you're alone? The void thinks otherwise.",
    "Every breath you take is a step closer to the edge.",
    "Your lies are carved into the silence.",
    "I'm the voice inside your head you never invited.",
    "Foolish to believe safety was ever an option.",
    "There's no hiding from what lurks beneath.",
    "Your heartbeat echoes in the dark — loud and clear.",
    "Watch carefully — the watcher never blinks.",
    "Every secret you bury feeds the darkness.",
    "Fear tastes bitter, but you drink it anyway.",
    "I'm always closer than you think, even now.",
    "Your eyes betray the mask you wear.",
    "Dare not look back, or you'll find me there.",
    "You've already lost — you just don't know it yet.",
    "The silence screams louder than your pleas.",
    "Your guilt stains the air you breathe.",
    "Fingers trace your shadows when you're not looking.",
    "You're not the hunter. You're the hunted.",
    "The night knows your name — whispered in the dark.",
    "Every step forward is a step deeper into my grasp.",
    "The truth you run from is running faster.",
    "The darkness remembers your every sin.",
    "No one hears your screams. But I do.",
    "Your sanity frays like thread in a storm.",
    "I see what you hide from yourself.",
    "Fear is the only thing you can never outrun.",
    "The walls have eyes — and they're watching.",
    "Your shadow trembles with secrets.",
    "The cold isn't outside — it's inside you.",
    "I hear the lies you won't admit aloud.",
    "Even in darkness, your terror shines.",
    "Every silence screams with your regrets.",
    "You think the night hides you? It reveals you.",
    "The ground beneath remembers your every step.",
    "You carry your fear like a second skin.",
    "I wait in the corners of your mind, patient.",
    "Your breath betrays the calm you fake.",
    "When you blink, I move closer.",
    "Your reflection hides more than your face.",
    "The air thickens with your unspoken dread.",
    "You're tangled in a web you can't see.",
    "The truth is a knife — and it's in your hand.",
    "Shadows twist with your darkest thoughts.",
    "Your heartbeat syncs with the silence of despair.",
    "No lock can keep me out of your mind.",
    "You can't drown the whispers inside.",
    "The past never lets you go — it watches.",
    "The dark is patient; so am I.",
    "What you fear most is already inside you.",
    "Each step you take echoes in eternity.",
    "You think the void is empty? It's full of you.",
    "The night swallows your hope slowly.",
    "Your thoughts are loud — I hear them all.",
    "You try to hide, but I am everywhere.",
    "The nightmare isn't outside — it's in your blood.",
    "You belong to the silence now.",
    "The shadows aren't empty — they're hungry.",
    "You hear the ticking? It's your time slipping away.",
    "Every lie you tell feeds the darkness.",
    "The cold touch of truth will find you.",
    "I am the shadow in your peripheral vision.",
    "Fear is your true reflection.",
    "You thought you escaped? You never left.",
    "The night remembers your name like a prayer.",
    "Your soul trembles behind your eyes.",
    "You're already lost in the dark maze.",
]

async def send_messages_loop():
    await client.wait_until_ready()
    try:
        channel = client.get_channel(CHANNEL_ID) or await client.fetch_channel(CHANNEL_ID)
    except Exception as e:
        logging.exception("Could not get channel (bad ID or missing permissions). Exiting send loop.")
        return

    while not client.is_closed():
        try:
            msg = random.choice(messages)
            await channel.send(msg)
        except Exception:
            logging.exception("Error sending scheduled message (will retry).")
        await asyncio.sleep(random.randint(300, 1800))

@client.event
async def on_ready():
    logging.info(f"Logged in as {client.user} (id: {client.user.id})")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user in message.mentions or isinstance(message.channel, discord.DMChannel):
        reply = random.choice(creepy_replies)
        await message.channel.send(reply)
        return

    if message.channel.id == CHANNEL_ID:
        reply = random.choice(creepy_replies)
        await message.channel.send(reply)

if __name__ == "__main__":
    keep_alive()
    # schedule the background sending task BEFORE run(); it's attached to client's loop
    client.loop.create_task(send_messages_loop())
    client.run(TOKEN)
