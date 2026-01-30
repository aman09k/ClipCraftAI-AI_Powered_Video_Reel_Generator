import os
import time
import subprocess
from text_to_audio import text_to_speech_file

os.makedirs("static/reels", exist_ok=True)
open("done.txt", "a").close()


def text_to_audio(folder):
    with open(f"user_uploads/{folder}/desc.txt") as f:
        text = f.read()

    text_to_speech_file(text, folder)


def create_reel(folder):
    command = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", f"user_uploads/{folder}/input.txt",
        "-i", f"user_uploads/{folder}/audio.mp3",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "-r", "30",
        "-pix_fmt", "yuv420p",
        f"static/reels/{folder}.mp4"
    ]

    subprocess.run(command, check=True)


if __name__ == "__main__":
    while True:
        with open("done.txt", "r") as f:
            done = [x.strip() for x in f.readlines()]

        folders = os.listdir("user_uploads")

        for folder in folders:
            if folder not in done:
                print("Processing:", folder)

                text_to_audio(folder)
                create_reel(folder)

                with open("done.txt", "a") as f:
                    f.write(folder + "\n")

        time.sleep(3)
