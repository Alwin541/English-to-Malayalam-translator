# English-to-Malayalam-translator
A bilingual text translation web application built using FastAPI (backend), React (frontend), and a Helsinki NLP transformer model for machine translation. Supports custom trained model deployment, API translation endpoints, and an interactive UI for users.

# English → Malayalam Machine Translation App

This project provides an English to Malayalam translation system using:

- **Helsinki-NLP OPUS-MT Model** (HuggingFace)
- **FastAPI Backend API**
- **React Frontend UI (Web)**
- **Android App (Mobile UI)**

---

## 1. Model Information

The translation model used is a pretrained **Helsinki-NLP** model:



## Features
- Custom trained Helsinki NLP model
- FastAPI backend for translation API
- React frontend user interface
- Real-time translation
- Easy deployment

## Project Structure
root/
├── backend/        # FastAPI server
│   ├── main.py     # API endpoints
│   ├── model/      # Trained Helsinki model files
│   └── requirements.txt
└── frontend/       # React UI
    ├── src/
    └── package.json



The model is loaded in the backend using Transformers:
```python
from transformers import MarianTokenizer, MarianMTModel

tokenizer = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-ml")
model = MarianMTModel.from_pretrained("Helsinki-NLP/opus-mt-en-ml")

cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

cd frontend
npm install
npm start

Android App
Steps:

Open android-app in Android Studio.

Edit backend URL in MainActivity.kt:

private val API_URL = "http://YOUR_IP:8000/translate"


Allow cleartext HTTP if using local Wi-Fi:
Edit AndroidManifest.xml:

<application
    android:usesCleartextTraffic="true">


Build APK:

Build → Build APK(s)
