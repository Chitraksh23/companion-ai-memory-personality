def apply_personality(base_response: str, personality: str, memory: dict) -> str:
    if personality == "calm_mentor":
        return "Let’s go step by step. " + base_response
    if personality == "witty_friend":
        return "Alright 😄 " + base_response
    if personality == "therapist":
        return "I hear you. " + base_response
    return base_response
