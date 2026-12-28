# Download a video message from the Telegram group as the bot (Telethon, in-memory session). Secrets from env; nothing printed.
# usage: python tg_fetch.py MSG_ID OUT.mp4
import os, sys, asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.types import InputPeerChat
mid, out = int(sys.argv[1]), sys.argv[2]; chat = int(os.environ.get('TG_CHAT', '-5125370297'))
async def main():
    c = TelegramClient(StringSession(), int(os.environ['TG_API_ID']), os.environ['TG_API_HASH'])
    await c.start(bot_token=os.environ['TG_BOT_TOKEN'])
    peer = InputPeerChat(-chat) if chat < 0 and not str(chat).startswith('-100') else await c.get_input_entity(chat)
    m = await c.get_messages(peer, ids=mid)
    if not m or not m.media: raise SystemExit(f'message {mid} has no media')
    last = [0]
    def prog(a, b):
        p = int(a * 10 / b)
        if p != last[0]: last[0] = p; print(f'download {p * 10}%', flush=True)
    await c.download_media(m, file=out, progress_callback=prog)
    await c.disconnect()
asyncio.run(main()); print('FETCHED', os.path.getsize(out))
