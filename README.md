# 🎙️ PODCASTAI — AI Powered Podcast Generator

Generate fully narrated podcasts from just a topic using AI.

PODCASTAI automatically:

- 🧠 Researches your topic  
- ✍️ Writes a natural podcast script  
- 🎧 Converts it into realistic AI voice  
- 📊 Generates waveform data  
- 📥 Provides downloadable MP3 output  

All in real-time using Server-Sent Events (SSE).

---

# 🚀 Features

- ⚡ Real-time generation progress (SSE streaming)  
- 🌍 Multi-language support (English, Hindi, Spanish, French)  
- 🎙️ Multiple neural voices (Edge TTS)  
- 📊 Audio waveform visualization support  
- 📥 Downloadable MP3 output  
- 🖥️ Built with FastAPI backend  

---

# 🏗️ Architecture Overview

```
User Input (Topic)
        ↓
FastAPI Backend (SSE Streaming)
        ↓
Gemini API (Script Generation)
        ↓
Edge TTS (Voice Synthesis)
        ↓
Audio File + Waveform Data
        ↓
Frontend Playback & Download
```

---

# 📂 Project Structure

```
podcastai/
│
├── main.py               # FastAPI app & SSE endpoint
├── script_generator.py   # AI script generation (Gemini API)
├── tts_service.py        # Edge TTS voice generation
├── static/               # Frontend files
├── audio/                # Generated MP3 files
└── README.md
```

---

# 🧠 How It Works

## 1️⃣ Script Generation

The app uses Google Gemini API to generate a natural 3–4 minute podcast script.

- Natural spoken tone  
- No markdown  
- No bullet points  
- Human-like narration  
- Supports multiple languages  

---

## 2️⃣ Voice Generation

The script is converted into speech using Microsoft Edge TTS.

- Neural AI voices  
- MP3 output  
- Async generation  

---

## 3️⃣ Real-Time Progress Streaming

The `/generate-podcast` endpoint streams progress updates:

- Researching topic  
- Writing script  
- Generating voice  
- Waveform data  
- Export complete  

This makes the UI feel interactive and alive.

---

# ⚙️ Installation

## 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/podcastai.git
cd podcastai
```

---

## 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
```

---

## 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not created yet, install manually:

```bash
pip install fastapi uvicorn sse-starlette edge-tts google-generativeai numpy librosa
```

---

## 4️⃣ Add your Gemini API Key

Create a file:

```
secret_config.py
```

Add:

```python
key_api = "YOUR_GEMINI_API_KEY"
```

---

# ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000
```

---

# 📡 API Endpoints

## 🎙 Generate Podcast

```
GET /generate-podcast
```

### Query Parameters

| Parameter | Type   | Default           | Description      |
|------------|--------|------------------|------------------|
| topic      | string | required         | Podcast topic    |
| voice      | string | en-US-AriaNeural | Edge TTS voice   |
| language   | string | en               | Script language  |

### Example

```
/generate-podcast?topic=Artificial Intelligence&language=en&voice=en-US-AriaNeural
```

---

## 📥 Download Audio

```
GET /download/{file_name}
```

Returns generated MP3 file.

---

# 🌍 Supported Languages

- English (en)  
- Hindi (hi)  
- Spanish (es)  
- French (fr)  

---

# 🎙 Example Voices

- en-US-AriaNeural  
- en-US-GuyNeural  
- hi-IN-SwaraNeural  
- es-ES-AlvaroNeural  

(Edge TTS supports many more)

---

# 🔥 Tech Stack

- FastAPI  
- Google Gemini API  
- Edge TTS  
- SSE (Server-Sent Events)  
- NumPy  
- Librosa  

---

# 🛡️ Error Handling

- Graceful exception handling  
- Frontend fallback if waveform fails  
- SSE error streaming  

---

# 💡 Future Improvements

- Background music mixing  
- Episode length selection  
- User accounts  
- Podcast RSS generation  
- Cloud deployment (AWS / GCP)  
- Docker support  

---

# 🧑‍💻 Author

**Yanil Kumawat**  
Generative AI Engineer  

---

# ⭐ If You Like This Project

Give it a ⭐ on GitHub and share your feedback!