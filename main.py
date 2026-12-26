
import os
import random
import asyncio
import subprocess
import edge_tts

OUTPUT = "output"
VOICE = "en-US-GuyNeural"

STORIES = [
    {
        "title": "The Secret Door",
        "text": "I was playing Roblox when I found a secret door. Nobody knew what was behind it. I opened it slowly. Suddenly, a strange player appeared. He said, you were not supposed to find this place. Then the screen went black."
    },
    {
        "title": "The Last Player",
        "text": "Everyone left the Roblox server except me. I thought I was alone. Then I saw someone standing behind a tree. I checked the player list. There was nobody else online. When I turned around, he was right behind me."
    },
    {
        "title": "The Hidden Room",
        "text": "I found a hidden room inside a Roblox house. There was a strange computer on the table. I clicked the screen and a secret message appeared. It said, leave this server now. But it was already too late."
    }
]

async def create_voice(text):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(f"{OUTPUT}/voice.mp3")

def create_video():
    if not os.path.exists("gameplay.mp4"):
        print("ERROR: Put your Roblox gameplay video in this folder!")
        return

    story = random.choice(STORIES)
    print("Creating:", story["title"])

    os.makedirs(OUTPUT, exist_ok=True)

    with open(f"{OUTPUT}/story.txt", "w", encoding="utf-8") as f:
        f.write(story["text"])

    asyncio.run(create_voice(story["text"]))

    command = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", "gameplay.mp4",
        "-i", f"{OUTPUT}/voice.mp3",
        "-vf",
        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-t", "45",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-shortest",
        f"{OUTPUT}/roblox_shorts.mp4"
    ]

    subprocess.run(command, check=True)
    print("VIDEO READY:", f"{OUTPUT}/roblox_shorts.mp4")

if __name__ == "__main__":
    create_video()

