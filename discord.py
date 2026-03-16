import discord
import requests

# Your bot token
TOKEN = "MTQ4MzIxOTA2NTM5NTc0NDg0OQ.GcfpF5.umOk612C0UTsMtgcwiWULRc6o-8Qm5EGk0hdbw"

# Channel IDs for each language
CHANNELS = {
    "english": 1481048720249323833,
    "spanish": 1481048720404385932,
    "french": 1481065880652746953,
    "japanese": 1481258547026202654,
    "turkey": 1482015874469724384,
    "german": 1482015956254458089
}

# Target languages for LibreTranslate
LANG_CODES = {
    1481048720249323833: "en",
    1481048720404385932: "es",
    1481065880652746953: "fr",
    1481258547026202654: "ja",
    1482015874469724384: "tr",
    1482015956254458089: "de"
}

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def translate(text, target_lang):
    url = "https://libretranslate.de/translate"
    data = {"q": text, "source": "auto", "target": target_lang, "format": "text"}
    r = requests.post(url, data=data)
    return r.json()["translatedText"]

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id in LANG_CODES:
        for channel_id, lang in LANG_CODES.items():
            if channel_id != message.channel.id:
                translated = translate(message.content, lang)
                channel = client.get_channel(channel_id)
                await channel.send(f"**{message.author.name}:** {translated}")

client.run(TOKEN)