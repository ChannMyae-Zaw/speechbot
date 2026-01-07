from collections import deque

class ChatMemory:
    def __init__(self, max_turns: int = 6):
        self.history = deque(maxlen=max_turns)

    def add(self, user: str, assistant: str):
        self.history.append(f"User: {user}")
        self.history.append(f"Assistant: {assistant}")

    def get(self) -> str:
        return "\n".join(self.history)

    def clear(self):
        self.history.clear()
