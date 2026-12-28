# Send the finished 4K video to the Telegram group as the bot via MTProto (Telethon, in-memory session; up to 2 GB).
# Secrets come from env (TG_API_ID, TG_API_HASH, TG_BOT_TOKEN); nothing is printed or saved.
import os, sys, json, asyncio, subprocess
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.tl.types import DocumentAttributeVideo, InputPeerChat
path = sys.argv[1]; caption = sys.argv[2]; chat = int(os.environ.get('TG_CHAT', '-5125370297'))
res = {'ok': False}
try:
    pr = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height', '-of', 'json', path]))
    dur = int(float(pr['format']['duration'])); st = [s for s in pr['streams'] if s.get('width')][0]
    size = os.path.getsize(path)
    if size > 1_990_000_000: raise SystemExit(f'file too big for Telegram: {size} bytes')
    async def main():
        c = TelegramClient(StringSession(), int(os.environ['TG_API_ID']), os.environ['TG_API_HASH'])
        await c.start(bot_token=os.environ['TG_BOT_TOKEN'])
        peer = InputPeerChat(-chat) if chat < 0 and not str(chat).startswith('-100') else await c.get_input_entity(chat)
        last = [0]
        def prog(a, b):
            p = int(a * 10 / b)
            if p != last[0]: last[0] = p; print(f'upload {p * 10}%', flush=True)
        m = await c.send_file(peer, path, caption=caption, supports_streaming=True, part_size_kb=512, progress_callback=prog,
                              attributes=[DocumentAttributeVideo(duration=dur, w=st['width'], h=st['height'], supports_streaming=True)])
        await c.disconnect()
        return m.id
    mid = asyncio.run(main())
    res = {'ok': True, 'message_id': mid, 'size': size, 'duration': dur}
except BaseException as e:
    res = {'ok': False, 'error': f'{type(e).__name__}: {str(e)[:300]}'}
json.dump(res, open('tg_result.json', 'w')); print('TG_RESULT', json.dumps(res))
