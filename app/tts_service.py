# import uuid
# import os
# import edge_tts

# AUDIO_FOLDER = "audio"
# os.makedirs(AUDIO_FOLDER, exist_ok=True)

# async def text_to_speech(script: str, voice: str) -> str:
#     file_name = f"{uuid.uuid4()}.mp3"
#     file_path = os.path.join(AUDIO_FOLDER, file_name)

#     communicate = edge_tts.Communicate(script, voice)
#     await communicate.save(file_path)

#     return file_name

import uuid
import os
import edge_tts

AUDIO_FOLDER = "audio"
os.makedirs(AUDIO_FOLDER, exist_ok=True)


async def text_to_speech(script: str, voice: str) -> str:

    file_name = f"{uuid.uuid4()}.mp3"
    file_path = os.path.join(AUDIO_FOLDER, file_name)

    communicate = edge_tts.Communicate(script, voice)
    await communicate.save(file_path)

    return file_name