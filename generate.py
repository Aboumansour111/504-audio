import asyncio, edge_tts, os
words = open("../content/wordlist.txt").read().split()
VOICES = {"us": "en-US-AriaNeural", "uk": "en-GB-SoniaNeural"}
sem = asyncio.Semaphore(6)
async def one(acc, w):
    out = f"{acc}/{w}.mp3"
    if os.path.exists(out) and os.path.getsize(out) > 2000: return
    async with sem:
        for attempt in range(5):
            try:
                await edge_tts.Communicate(w, VOICES[acc], rate="-10%").save(out)
                if os.path.getsize(out) > 2000: return
            except Exception as e:
                await asyncio.sleep(2 + attempt * 3)
        print("FAILED", acc, w)
async def main():
    await asyncio.gather(*[one(a, w) for a in VOICES for w in words])
    print("done", len(os.listdir("us")), len(os.listdir("uk")))
asyncio.run(main())
