# backend/session.py
# Global session state (emotion + language)

class SessionState:
    def __init__(self):
        self.first_interaction = True
        self.emotion = None
        self.language = "hinglish"

session = SessionState()
