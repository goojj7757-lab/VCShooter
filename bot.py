from pyrogram import Client, filters
from pytgcalls import PyTgCalls, idle
from pytgcalls.types import MediaStream, AudioQuality

# Yahan apni details daalna:
API_ID = 36663778
API_HASH = "cbc89726b63a9f0642dbebb5882c3f59"
SESSION = "BQIvceIAxRhMsj0BsSGc-QlnV656JkIq_x9EculUUve73mA1HmRfzInOrEI6z_Rz4uK9rANTFdTsp0-8s8xC36OicBTqVFxD-K_OLQeT_Cv_77-I0AtiDIZbinBan9d2siQVUCfkL8WmkS4N-nMD8K8knyA7BdiKIprF0OPuFM2ZSHmpnhPAI7dTcf1397kE91-ZJpxbyIafTPMDtl8A6-ABci4MuRcXPxpXQslHs6ewJKoIKziE4wHl-Y0Hoymv9V-P52Ojx84XvY1K1wZw8ug04junItUkNnFSIi59tUBMzhExcDF4-dAVN8xJfN92UKclYJX-qk5Ot8_AW2TViESsxgVViwAAAAHr9oI0AA"

app = Client("shooter", api_id=API_ID, api_hash=API_HASH, session_string=SESSION)
call_py = PyTgCalls(app)

@app.on_message(filters.command("play", prefixes="!") & filters.me)
async def play_boosted_audio(client, message):
    if len(message.command) < 2:
        return await message.edit("Abe link toh de! (Jaise: !play http://...)")
    
    stream_url = message.command[1]
    await message.edit("🔥 BHAUKAAL SHURU... Aawaz faadne ke liye ready!")
    
    await call_py.join_group_call(
        message.chat.id,
        MediaStream(
            stream_url,
            audio_parameters=AudioQuality.STUDIO,
            ffmpeg_parameters="-af volume=20.0" 
        )
    )

call_py.start()
print("Shooter Bot Chalu Ho Gaya Hai!")
idle()
