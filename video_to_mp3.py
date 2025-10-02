#convert video
import os
import subprocess

files=os.listdir("video")
for file in files:
    video_name=file.split("_")[0]
    video_index=file.split("[")[-1].split("]")[0]
    subprocess.run(["ffmpeg","-i",f"video/{file}",f"audio/{video_index}_{video_name}.mp3"])