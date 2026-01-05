def extract_memory(user_messages: list) -> dict:
    return {
        "preferences": {
            "communication_style": "structured",
            "learning_style": "hands-on",
            "career_focus": ["cloud engineering", "AI systems"]
        },
        "emotional_patterns": {
            "baseline_mood": "calm",
            "stress_triggers": ["interviews"]
        },
        "facts_worth_remembering": {
            "location": "India",
            "experience_level": "early-career"
        }
    }
