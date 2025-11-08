from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
from fastapi.middleware.cors import CORSMiddleware
import torch
import os

# Initialize FastAPI app
app = FastAPI()

# Allow React (localhost:3000) to access FastAPI (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"] for stricter security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define input model
class TextInput(BaseModel):
    text: str

# Load local model
app_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(app_dir,"my_translation_model")

device = 0 if torch.cuda.is_available() else -1
translator = pipeline("translation", model=model_path, device=device)

@app.get("/")
def home():
    return {"message": "Translation API is running 🚀"}

@app.post("/translate")
def translate_text(data: TextInput):
    text = data.text.strip()
    if not text:
        return {"error": "No text provided"}
    result = translator(text)[0]['translation_text']
    return {"translation": result}
