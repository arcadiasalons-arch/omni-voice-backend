from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import base64
from gTTS import gTTS

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SpeechRequest(BaseModel):
    text: str

@app.post("/speak")
async def generate_speech(request: SpeechRequest):
    output_audio = "response.mp3"
    tts = gTTS(text=request.text, lang='en', slow=False)
    tts.save(output_audio)

    with open(output_audio, "rb") as audio_file:
        encoded_string = base64.b64encode(audio_file.read()).decode('utf-8')

    return {"audioBase64": encoded_string}
