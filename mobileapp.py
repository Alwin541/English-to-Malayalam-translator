from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

tokenizer = AutoTokenizer.from_pretrained("my_translation_model")
model = AutoModelForSeq2SeqLM.from_pretrained("my_translation_model")

app = FastAPI()

class InputText(BaseModel):
    text: str

@app.post("/translate")
async def translate_text(data: InputText):
    inputs = tokenizer(data.text, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=256)
    result = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return {"translated": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
