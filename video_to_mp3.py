#converting videos to mp3
import os 
import subprocess

files = os.listdir("videos")

for file in files:
    tut_number = file.split("_")[0]
    file_name = file.split("_")[1]
    print(tut_number,file_name)
    subprocess.run(["ffmpeg","-i",f"videos/{file}", f"audios/{tut_number}_{file_name}.mp3"])