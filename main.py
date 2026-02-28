from pyrogram import Client, filters
from pyrogram.enums import ChatAction # SHU QATORNI QO'SHING
import asyncio

api_id = 30437209
api_hash = "7269bc8145c45c1baa01849bfa7af72b"

app = Client("my_bot_session", api_id=api_id, api_hash=api_hash)

@app.on_message(filters.private & ~filters.me)
async def auto_reply(client, message):
    # TO'G'IRLANGAN QATOR:
    await client.send_chat_action(message.chat.id, ChatAction.TYPING)
    await asyncio.sleep(2)
    
    await message.reply_text("assalomu alaykum, Begdulla hozir band edi, keyinroq javob yozadi")

print("Bot ishga tushdi!")
app.run()