import whisper
import json
import os

#define model
model=whisper.load_model("large-v2")

# open file
files=os.listdir("audio")

#all file in insert to chunking process
for file in files:
    result=model.transcribe(audio=f"audio/2_file.mp3",language="en",task="translate",word_timestamps=False)
    
    #created the chunks
    chunks=[]
    for segment in result["segments"]:
        chunks.append({"start":segment["start"],"end":segment["end"],"text":segment["text"]})
    # created the chunk (text +time+all text)
    chunk_all={"chunks":chunks,"metadata":result["text"]}
    os.makedirs("json", exist_ok=True)
    with open(f"json/{file}.json","w") as f:
        json.dump(chunk_all,f)

