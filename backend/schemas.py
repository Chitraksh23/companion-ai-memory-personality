from pydantic import BaseModel
from typing import Dict

class MemorySchema(BaseModel):
    preferences: Dict
    emotional_patterns: Dict
    facts_worth_remembering: Dict

class PersonalityRequest(BaseModel):
    base_response: str
    personality: str
    memory: Dict
