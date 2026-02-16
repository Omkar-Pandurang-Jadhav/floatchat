class ConversationMemory:
    """
    Stores recent conversation context per session.
    """

    def __init__(self):
        self.memory = {}

    def get(self, session_id: str) -> dict:
        return self.memory.get(session_id, {})

    def update(self, session_id: str, new_data: dict):
        existing = self.memory.get(session_id, {})
        existing.update(new_data)
        self.memory[session_id] = existing

    def clear(self, session_id: str):
        if session_id in self.memory:
            del self.memory[session_id]
