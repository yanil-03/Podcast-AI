from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse
import asyncio
import json
import os
import numpy as np
import librosa

from .script_generator import generate_script
from .tts_service import text_to_speech

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")


@app.get("/generate-podcast")
async def generate_podcast(
    topic: str,
    voice: str = "en-US-AriaNeural",
    language: str = "en"
):

    async def event_generator():
        try:
            # ─── Stage 1 ───
            yield {"event": "progress", "data": "20|Researching topic..."}
            await asyncio.sleep(0.3)

            # ─── Stage 2 ───
            yield {"event": "progress", "data": "45|Writing script..."}
            script = generate_script(topic, language)

            yield {"event": "script", "data": script}
            await asyncio.sleep(0.3)

            # ─── Stage 3 ───
            yield {"event": "progress", "data": "70|Generating voice..."}
            file_name = await text_to_speech(script, voice)

            file_path = os.path.join("audio", file_name)

            # ─── Waveform Data ───
            try:
                y, sr = librosa.load(file_path, sr=None)
                samples = np.abs(y[::500])
                waveform_data = samples.tolist()

                yield {
                    "event": "waveform",
                    "data": json.dumps(waveform_data)
                }
            except:
                pass

            await asyncio.sleep(0.3)

            # ─── Final Stage ───
            yield {
                "event": "progress",
                "data": f"100|Export complete!|{file_name}"
            }

        except Exception as e:
            yield {"event": "progress", "data": f"0|Error: {str(e)}"}

    return EventSourceResponse(event_generator())


@app.get("/download/{file_name}")
def download_audio(file_name: str):
    return FileResponse(
        f"audio/{file_name}",
        media_type="audio/mpeg",
        filename=file_name
    )