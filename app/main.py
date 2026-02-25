# from fastapi import FastAPI
# from fastapi.responses import FileResponse
# from fastapi.staticfiles import StaticFiles
# from sse_starlette.sse import EventSourceResponse
# import asyncio

# from .script_generator import generate_script
# from .tts_service import text_to_speech

# app = FastAPI()

# app.mount("/static", StaticFiles(directory="static"), name="static")


# @app.get("/")
# def serve_frontend():
#     return FileResponse("static/index.html")


# @app.get("/generate-podcast")
# async def generate_podcast(topic: str):

#     async def event_generator():

#         # Stage 1 — Research
#         yield {
#             "event": "progress",
#             "data": "15|Researching topic..."
#         }

#         await asyncio.sleep(0.3)

#         # Stage 2 — Script
#         yield {
#             "event": "progress",
#             "data": "35|Writing podcast script..."
#         }

#         script = generate_script(topic)

#         # Send script to frontend (VERY IMPORTANT)
#         yield {
#             "event": "script",
#             "data": script
#         }

#         yield {
#             "event": "progress",
#             "data": "65|Generating voice narration..."
#         }

#         await asyncio.sleep(0.3)

#         # Stage 3 — Voice
#         file_name = text_to_speech(script)

#         yield {
#             "event": "progress",
#             "data": "85|Mixing & mastering..."
#         }

#         await asyncio.sleep(0.3)

#         # Stage 4 — Complete
#         yield {
#             "event": "progress",
#             "data": f"100|Export complete!|{file_name}"
#         }

#     return EventSourceResponse(event_generator())


# @app.get("/download/{file_name}")
# def download_audio(file_name: str):
#     return FileResponse(f"audio/{file_name}", media_type="audio/mpeg")

# from fastapi import FastAPI
# from fastapi.responses import FileResponse
# from fastapi.staticfiles import StaticFiles
# from sse_starlette.sse import EventSourceResponse
# import asyncio
# import json
# import os
# import numpy as np
# import librosa

# from .script_generator import generate_script
# from .tts_service import text_to_speech

# app = FastAPI()

# # Serve frontend
# app.mount("/static", StaticFiles(directory="static"), name="static")


# @app.get("/")
# def serve_frontend():
#     return FileResponse("static/index.html")


# # 🎙 MAIN GENERATION ENDPOINT
# @app.get("/generate-podcast")
# async def generate_podcast(
#     topic: str,
#     voice: str = "en-US-AriaNeural"
# ):

#     async def event_generator():
#         try:
#             # ───────── Stage 1: Research ─────────
#             yield {"event": "progress", "data": "15|Researching topic..."}
#             await asyncio.sleep(0.3)

#             # ───────── Stage 2: Script ─────────
#             yield {"event": "progress", "data": "35|Writing podcast script..."}
#             script = generate_script(topic)

#             # Send script immediately (typing animation)
#             yield {"event": "script", "data": script}
#             await asyncio.sleep(0.3)

#             # ───────── Stage 3: Voice ─────────
#             yield {"event": "progress", "data": "65|Generating voice narration..."}
#             file_name = await text_to_speech(
#                 script=script,
#                 voice=voice
#             )

#             file_path = os.path.join("audio", file_name)

#             # ───────── Stage 4: Waveform Data ─────────
#             try:
#                 y, sr = librosa.load(file_path, sr=None)
#                 samples = np.abs(y[::500])
#                 waveform_data = samples.tolist()

#                 yield {
#                     "event": "waveform",
#                     "data": json.dumps(waveform_data)
#                 }
#             except Exception:
#                 pass  # If waveform fails, frontend fallback works

#             await asyncio.sleep(0.3)

#             # ───────── Stage 5: Complete ─────────
#             yield {
#                 "event": "progress",
#                 "data": f"100|Export complete!|{file_name}"
#             }

#         except Exception as e:
#             yield {"event": "progress", "data": f"0|Error: {str(e)}"}

#     return EventSourceResponse(event_generator())


# @app.get("/download/{file_name}")
# def download_audio(file_name: str):
#     return FileResponse(
#         f"audio/{file_name}",
#         media_type="audio/mpeg",
#         filename=file_name
#     )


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