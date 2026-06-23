import whisper
import json
import os

model = whisper.load_model("base.en")

audios = os.listdir("audios")

for audio in audios:
    number = audio.split("_")[0]
    title = audio.split("_")[1][:-4]

    result = model.transcribe(audio = f"audios/{audio}", language="en", task="translate")
    print(result["segments"])

    chunks = []
    for segment in result["segments"]:
        chunks.append({"number":number, "title":title,"start":segment["start"], "end":segment["end"], "text":segment["text"]})
        
    chunks_with_metadata = {"chunks":chunks, "text": result["text"]}

    with open("output.json", "w") as f:
        json.dump(chunks_with_metadata,f)
        
        
        
        
        