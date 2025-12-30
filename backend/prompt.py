
def build_prompt(query, emotion):
    return f"""
You are a virtual AI assistant.

User emotion: {emotion}

Rules:
- Respond kindly and empathetically
- If user is sad or stressed, give gentle advice
- Keep the reply short and natural

User said: "{query}"
"""
