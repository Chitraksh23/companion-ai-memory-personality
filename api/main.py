from fastapi import FastAPI
from backend.memory_extractor import extract_memory
from backend.personality_engine import apply_personality
from backend.schemas import PersonalityRequest

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Companion AI running"}

@app.post("/extract-memory")
def extract(user_messages: list):
    return extract_memory(user_messages)

@app.post("/generate-response")
def generate_response(req: PersonalityRequest):
    return {"response": apply_personality(req.base_response, req.personality, req.memory)}
